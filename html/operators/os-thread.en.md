# Threads and synchronization

Threads and synchronization — the Apache APR, Apache APR-util, cute_sync, gb, SDL 3 and TinyCThread libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os\thread`.

A thread runs work concurrently; a mutex protects shared data, a condition variable waits for changes, and a semaphore counts available permits. Atomic operations update individual values with defined guarantees; coordinate thread completion with its data lifetime.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sync | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L10660) | Native atomic, mutex, semaphore and thread-pool primitives for low-level integration. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L11163) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L8257) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L10295) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L11911) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |
| TinyCThread | [Help](../../docs/core_catalog/bindings/systems_tinycthread.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L13001) | System threads, mutexes, condition variables and thread-local storage. |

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

- [`os\thread\CleanupTLS`](../../docs/core_catalog/bindings/os.lm2#L12537)

  Cleanup all TLS data for this thread.

  **Call shape [`SDL_CleanupTLS`](../../docs/core_catalog/bindings/os.lm2#L12537):**

  ```lm2
  os\thread\sdl\CleanupTLS()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_thread.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-124)

  Source: [SDL_thread.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L583) · [SDL_thread.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L594)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f533ee7e0d057c80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CleanupTLS](https://wiki.libsdl.org/SDL3/SDL_CleanupTLS) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\GetTLS`](../../docs/core_catalog/bindings/os.lm2#L12822)

  Get the current thread's value associated with a thread local storage ID.

  **Result:** the value associated with the ID for the current thread or NULL if
  no value has been set; call SDL_GetError() for more information.

  **Call shape [`SDL_GetTLS`](../../docs/core_catalog/bindings/os.lm2#L12822):**

  ```lm2
  os\thread\sdl\GetTLS(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-39)

  Source: [SDL_thread.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L527) · [SDL_thread.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ca4ec998132bc55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTLS](https://wiki.libsdl.org/SDL3/SDL_GetTLS) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\SetTLS`](../../docs/core_catalog/bindings/os.lm2#L12438)

  Set the current thread's value associated with a thread local storage ID.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTLS`](../../docs/core_catalog/bindings/os.lm2#L12438):**

  ```lm2
  os\thread\sdl\SetTLS(input_id input_value input_destructor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-57)

  Source: [SDL_thread.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L555) · [SDL_thread.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L581)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d510bf263fdd4f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTLS](https://wiki.libsdl.org/SDL3/SDL_SetTLS) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\threadkey_data_get`](../../docs/core_catalog/bindings/os.lm2#L9259)

  Return the pool associated with the current threadkey.

  **Call shape [`apr_threadkey_data_get`](../../docs/core_catalog/bindings/os.lm2#L9259):**

  ```lm2
  os\thread\apr\threadkey_data_get(input_data input_key input_threadkey)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/threadpriv.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=en#line-149) · [netware/threadpriv.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=en#line-70) · [os2/threadpriv.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=en#line-56) · [unix/threadpriv.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=en#line-80) · [win32/threadpriv.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=en#line-67)

  Source: [apr_thread_proc.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L372) · [apr_thread_proc.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_59f79af9b9425f6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\threadkey_data_set`](../../docs/core_catalog/bindings/os.lm2#L8727)

  Return the pool associated with the current threadkey.

  **Call shape [`apr_threadkey_data_set`](../../docs/core_catalog/bindings/os.lm2#L8727):**

  ```lm2
  os\thread\apr\threadkey_data_set(input_data input_key input_cleanup input_threadkey)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/threadpriv.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=en#line-155) · [netware/threadpriv.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=en#line-75) · [os2/threadpriv.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=en#line-62) · [unix/threadpriv.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=en#line-86) · [win32/threadpriv.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=en#line-73)

  Source: [apr_thread_proc.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L381) · [apr_thread_proc.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f85de2d81b2fafaf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\threadkey_private_create`](../../docs/core_catalog/bindings/os.lm2#L9466)

  Create and initialize a new thread private address space

  **Call shape [`apr_threadkey_private_create`](../../docs/core_catalog/bindings/os.lm2#L9466):**

  ```lm2
  os\thread\apr\threadkey_private_create(input_key input_dest input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/threadpriv.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=en#line-23) · [netware/threadpriv.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=en#line-20) · [os2/threadpriv.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=en#line-25) · [unix/threadpriv.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=en#line-24) · [win32/threadpriv.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=en#line-24)

  Source: [apr_thread_proc.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L340) · [apr_thread_proc.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L346)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7b179646dba6cb5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\threadkey_private_delete`](../../docs/core_catalog/bindings/os.lm2#L9991)

  Free the thread private memory

  **Call shape [`apr_threadkey_private_delete`](../../docs/core_catalog/bindings/os.lm2#L9991):**

  ```lm2
  os\thread\apr\threadkey_private_delete(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/threadpriv.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=en#line-134) · [netware/threadpriv.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=en#line-61) · [os2/threadpriv.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=en#line-51) · [unix/threadpriv.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=en#line-65) · [win32/threadpriv.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=en#line-59)

  Source: [apr_thread_proc.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L366) · [apr_thread_proc.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7d1f8af118e375d1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\threadkey_private_get`](../../docs/core_catalog/bindings/os.lm2#L9272)

  Get a pointer to the thread private memory

  **Call shape [`apr_threadkey_private_get`](../../docs/core_catalog/bindings/os.lm2#L9272):**

  ```lm2
  os\thread\apr\threadkey_private_get(input_new_mem input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/threadpriv.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=en#line-47) · [netware/threadpriv.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=en#line-38) · [os2/threadpriv.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=en#line-39) · [unix/threadpriv.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=en#line-40) · [win32/threadpriv.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=en#line-41)

  Source: [apr_thread_proc.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L350) · [apr_thread_proc.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_970c41216e7f1c24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\threadkey_private_set`](../../docs/core_catalog/bindings/os.lm2#L8740)

  Set the data to be stored in thread private memory

  **Call shape [`apr_threadkey_private_set`](../../docs/core_catalog/bindings/os.lm2#L8740):**

  ```lm2
  os\thread\apr\threadkey_private_set(input_priv input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/threadpriv.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=en#line-79) · [netware/threadpriv.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=en#line-50) · [os2/threadpriv.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=en#line-45) · [unix/threadpriv.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=en#line-52) · [win32/threadpriv.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=en#line-50)

  Source: [apr_thread_proc.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L358) · [apr_thread_proc.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1c58d2c71405ed84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\tss_create`](../../docs/core_catalog/bindings/os.lm2#L13140)

  Create a thread-specific storage.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`tss_create`](../../docs/core_catalog/bindings/os.lm2#L13140):**

  ```lm2
  os\thread\tinycthread\tss_create(input_key input_dtor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-515)

  Source: [tinycthread.h:400](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L400) · [tinycthread.h:410](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_f5f067a9a75ec3c2).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: tss_create](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L410)

- [`os\thread\tss_delete`](../../docs/core_catalog/bindings/os.lm2#L13362)

  Delete a thread-specific storage. The function releases any resources used by the given thread-specific storage.

  **Call shape [`tss_delete`](../../docs/core_catalog/bindings/os.lm2#L13362):**

  ```lm2
  os\thread\tinycthread\tss_delete(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-537)

  Source: [tinycthread.h:412](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L412) · [tinycthread.h:417](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_3dc0631076aa5509).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: tss_delete](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L417)

- [`os\thread\tss_get`](../../docs/core_catalog/bindings/os.lm2#L13353)

  Get the value for a thread-specific storage.

  **Result:** The value for the current thread held in the given thread-specific
  storage.

  **Call shape [`tss_get`](../../docs/core_catalog/bindings/os.lm2#L13353):**

  ```lm2
  os\thread\tinycthread\tss_get(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-546)

  Source: [tinycthread.h:419](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L419) · [tinycthread.h:424](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L424)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_93e89d85a219885b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: tss_get](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L424)

- [`os\thread\tss_set`](../../docs/core_catalog/bindings/os.lm2#L13170)

  Set the value for a thread-specific storage.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`tss_set`](../../docs/core_catalog/bindings/os.lm2#L13170):**

  ```lm2
  os\thread\tinycthread\tss_set(input_key input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-555)

  Source: [tinycthread.h:426](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L426) · [tinycthread.h:433](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_1647d13164c4813b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: tss_set](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L433)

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

- [`os\thread\CreateThread`](../../docs/core_catalog/bindings/os.lm2#L12201)

  Create a new thread with a default stack size.

  **Result:** an opaque pointer to the new thread object on success, NULL if the
  new thread could not be created; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateThread`](../../docs/core_catalog/bindings/os.lm2#L12201):**

  ```lm2
  os\thread\sdl\CreateThread(input_fn input_name input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_thread.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L185) · [SDL_thread.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d0d9a6c826722703).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateThread](https://wiki.libsdl.org/SDL3/SDL_CreateThread) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\CreateThreadRuntime`](../../docs/core_catalog/bindings/os.lm2#L12222)

  The actual entry point for SDL_CreateThread.

  **Result:** an opaque pointer to the new thread object on success, NULL if the
  new thread could not be created; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateThreadRuntime`](../../docs/core_catalog/bindings/os.lm2#L12222):**

  ```lm2
  os\thread\sdl\CreateThreadRuntime(input_fn input_name input_data input_pfnBeginThread input_pfnEndThread)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-413)

  Source: [SDL_thread.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L324) · [SDL_thread.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L340)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5674eb5b53a84fb7).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\CreateThreadWithProperties`](../../docs/core_catalog/bindings/os.lm2#L12023)

  Create a new thread with with the specified properties.

  **Result:** an opaque pointer to the new thread object on success, NULL if the
  new thread could not be created; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateThreadWithProperties`](../../docs/core_catalog/bindings/os.lm2#L12023):**

  ```lm2
  os\thread\sdl\CreateThreadWithProperties(input_props)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_thread.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L220) · [SDL_thread.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_584b9a7e923f5630).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateThreadWithProperties](https://wiki.libsdl.org/SDL3/SDL_CreateThreadWithProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\CreateThreadWithPropertiesRuntime`](../../docs/core_catalog/bindings/os.lm2#L12184)

  The actual entry point for SDL_CreateThreadWithProperties.

  **Result:** an opaque pointer to the new thread object on success, NULL if the
  new thread could not be created; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateThreadWithPropertiesRuntime`](../../docs/core_catalog/bindings/os.lm2#L12184):**

  ```lm2
  os\thread\sdl\CreateThreadWithPropertiesRuntime(input_props input_pfnBeginThread input_pfnEndThread)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-354)

  Source: [SDL_thread.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L342) · [SDL_thread.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc9386a2505a8c52).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\DetachThread`](../../docs/core_catalog/bindings/os.lm2#L12866)

  Let a thread clean up on exit without intervention.

  **Call shape [`SDL_DetachThread`](../../docs/core_catalog/bindings/os.lm2#L12866):**

  ```lm2
  os\thread\sdl\DetachThread(input_thread)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-495)

  Source: [SDL_thread.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L489) · [SDL_thread.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a5651f0de1b898d).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DetachThread](https://wiki.libsdl.org/SDL3/SDL_DetachThread) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\GetCurrentThreadID`](../../docs/core_catalog/bindings/os.lm2#L12493)

  Get the thread identifier for the current thread.

  **Result:** the ID of the current thread.

  **Call shape [`SDL_GetCurrentThreadID`](../../docs/core_catalog/bindings/os.lm2#L12493):**

  ```lm2
  os\thread\sdl\GetCurrentThreadID()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [generic/SDL_systhread.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_systhread.c&lang=en#line-39) · [n3ds/SDL_systhread.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_systhread.c&lang=en#line-96) · [ps2/SDL_systhread.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_systhread.c&lang=en#line-109) · [psp/SDL_systhread.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_systhread.c&lang=en#line-80) · [pthread/SDL_systhread.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_systhread.c&lang=en#line-183) · [vita/SDL_systhread.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_systhread.c&lang=en#line-100) · [windows/SDL_systhread.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_systhread.c&lang=en#line-165)

  Source: [SDL_thread.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L380) · [SDL_thread.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5610a5532ff0f9a7).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCurrentThreadID](https://wiki.libsdl.org/SDL3/SDL_GetCurrentThreadID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\GetThreadID`](../../docs/core_catalog/bindings/os.lm2#L12834)

  Get the thread identifier for the specified thread.

  **Result:** the ID of the specified thread, or the ID of the current thread if
  `thread` is NULL.

  **Call shape [`SDL_GetThreadID`](../../docs/core_catalog/bindings/os.lm2#L12834):**

  ```lm2
  os\thread\sdl\GetThreadID(input_thread)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-440)

  Source: [SDL_thread.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L400) · [SDL_thread.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7da802f46de56536).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetThreadID](https://wiki.libsdl.org/SDL3/SDL_GetThreadID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\GetThreadName`](../../docs/core_catalog/bindings/os.lm2#L12856)

  Get the thread name as it was specified in SDL_CreateThread().

  **Result:** a pointer to a UTF-8 string that names the specified thread, or
  NULL if it doesn't have a name.

  **Call shape [`SDL_GetThreadName`](../../docs/core_catalog/bindings/os.lm2#L12856):**

  ```lm2
  os\thread\sdl\GetThreadName(input_thread)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-454)

  Source: [SDL_thread.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L367) · [SDL_thread.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a39918e85130b1a).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetThreadName](https://wiki.libsdl.org/SDL3/SDL_GetThreadName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\GetThreadState`](../../docs/core_catalog/bindings/os.lm2#L12845)

  Get the current state of a thread.

  **Result:** the current state of a thread, or SDL_THREAD_UNKNOWN if the thread
  isn't valid.

  **Call shape [`SDL_GetThreadState`](../../docs/core_catalog/bindings/os.lm2#L12845):**

  ```lm2
  os\thread\sdl\GetThreadState(input_thread)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-486)

  Source: [SDL_thread.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L474) · [SDL_thread.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L487)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c87920c246930bb).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetThreadState](https://wiki.libsdl.org/SDL3/SDL_GetThreadState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\SetCurrentThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L12125)

  Set the priority for the current thread.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetCurrentThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L12125):**

  ```lm2
  os\thread\sdl\SetCurrentThreadPriority(input_priority)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-463)

  Source: [SDL_thread.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L419) · [SDL_thread.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2d2b66f39be5f7a).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetCurrentThreadPriority](https://wiki.libsdl.org/SDL3/SDL_SetCurrentThreadPriority) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\WaitThread`](../../docs/core_catalog/bindings/os.lm2#L12452)

  Wait for a thread to finish.

  **Call shape [`SDL_WaitThread`](../../docs/core_catalog/bindings/os.lm2#L12452):**

  ```lm2
  os\thread\sdl\WaitThread(input_thread input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-468)

  Source: [SDL_thread.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L436) · [SDL_thread.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L472)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e59bc1e1d5f7f384).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WaitThread](https://wiki.libsdl.org/SDL3/SDL_WaitThread) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\thread_create`](../../docs/core_catalog/bindings/os.lm2#L9438)

  Create a new thread of execution

  **Call shape [`apr_thread_create`](../../docs/core_catalog/bindings/os.lm2#L9438):**

  ```lm2
  os\thread\apr\thread_create(input_new_thread input_attr input_func input_data input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-71) · [netware/thread.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-73) · [os2/thread.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-77) · [unix/thread.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-145) · [win32/thread.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-82)

  Source: [apr_thread_proc.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L259) · [apr_thread_proc.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6b17f758e8e883ed).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_data_get`](../../docs/core_catalog/bindings/os.lm2#L9244)

  Return user data associated with the current thread.

  **Call shape [`apr_thread_data_get`](../../docs/core_catalog/bindings/os.lm2#L9244):**

  ```lm2
  os\thread\apr\thread_data_get(input_data input_key input_thread)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-165) · [netware/thread.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-186) · [os2/thread.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-203) · [unix/thread.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-266) · [win32/thread.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-196)

  Source: [apr_thread_proc.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L320) · [apr_thread_proc.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5a67951d8b140ad3).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_data_set`](../../docs/core_catalog/bindings/os.lm2#L8710)

  Set user data associated with the current thread.

  **Call shape [`apr_thread_data_set`](../../docs/core_catalog/bindings/os.lm2#L8710):**

  ```lm2
  os\thread\apr\thread_data_set(input_data input_key input_cleanup input_thread)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-170) · [netware/thread.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-198) · [os2/thread.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-210) · [unix/thread.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-272) · [win32/thread.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-202)

  Source: [apr_thread_proc.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L329) · [apr_thread_proc.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5c70efbbafb566f7).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_detach`](../../docs/core_catalog/bindings/os.lm2#L9968)

  detach a thread

  **Call shape [`apr_thread_detach`](../../docs/core_catalog/bindings/os.lm2#L9968):**

  ```lm2
  os\thread\apr\thread_detach(input_thd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-151) · [netware/thread.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-181) · [os2/thread.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-160) · [unix/thread.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-230) · [win32/thread.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-171)

  Source: [apr_thread_proc.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L314) · [apr_thread_proc.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_203b7ce3ab50e361).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_exit`](../../docs/core_catalog/bindings/os.lm2#L9191)

  stop the current thread

  **Call shape [`apr_thread_exit`](../../docs/core_catalog/bindings/os.lm2#L9191):**

  ```lm2
  os\thread\apr\thread_exit(input_thd input_retval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-122) · [netware/thread.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-157) · [os2/thread.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-132) · [unix/thread.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-202) · [win32/thread.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-132)

  Source: [apr_thread_proc.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L272) · [apr_thread_proc.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_24d080d7da64b67d).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_join`](../../docs/core_catalog/bindings/os.lm2#L9112)

  block until the desired thread stops executing.

  **Call shape [`apr_thread_join`](../../docs/core_catalog/bindings/os.lm2#L9112):**

  ```lm2
  os\thread\apr\thread_join(input_retval input_thd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-131) · [netware/thread.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-166) · [os2/thread.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-141) · [unix/thread.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-211) · [win32/thread.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-146)

  Source: [apr_thread_proc.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L280) · [apr_thread_proc.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d7b205692d049219).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_yield`](../../docs/core_catalog/bindings/os.lm2#L9687)

  force the current thread to yield the processor

  **Call shape [`apr_thread_yield`](../../docs/core_catalog/bindings/os.lm2#L9687):**

  ```lm2
  os\thread\apr\thread_yield()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [beos/thread.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-161) · [netware/thread.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-152) · [os2/thread.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-168) · [unix/thread.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-251) · [win32/thread.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-182)

  Source: [apr_thread_proc.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L288) · [apr_thread_proc.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_762411f74a110ec3).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\threadattr_create`](../../docs/core_catalog/bindings/os.lm2#L9451)

  Create and initialize a new threadattr variable

  **Call shape [`apr_threadattr_create`](../../docs/core_catalog/bindings/os.lm2#L9451):**

  ```lm2
  os\thread\apr\threadattr_create(input_new_attr input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-20) · [netware/thread.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-24) · [os2/thread.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-27) · [unix/thread.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-40) · [win32/thread.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-31)

  Source: [apr_thread_proc.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L214) · [apr_thread_proc.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0360965bfc86e0de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\threadattr_detach_get`](../../docs/core_catalog/bindings/os.lm2#L9980)

  Get the detach state for this threadattr.

  **Result:** APR_DETACH if threads are to be detached, or APR_NOTDETACH
  if threads are to be joinable.

  **Call shape [`apr_threadattr_detach_get`](../../docs/core_catalog/bindings/os.lm2#L9980):**

  ```lm2
  os\thread\apr\threadattr_detach_get(input_attr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-45) · [netware/thread.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-47) · [os2/thread.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-51) · [unix/thread.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-90) · [win32/thread.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-55)

  Source: [apr_thread_proc.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L230) · [apr_thread_proc.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4f581a6bcc874e5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\threadattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L9204)

  Set if newly created threads should be created in detached state.

  **Call shape [`apr_threadattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L9204):**

  ```lm2
  os\thread\apr\threadattr_detach_set(input_attr input_on)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-35) · [netware/thread.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-41) · [os2/thread.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-43) · [unix/thread.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-67) · [win32/thread.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-48)

  Source: [apr_thread_proc.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L222) · [apr_thread_proc.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_920e659408179403).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\cute_thread_create`](../../docs/core_catalog/bindings/os.lm2#L10783)

  **Call shape [`cute_thread_create`](../../docs/core_catalog/bindings/os.lm2#L10783):**

  ```lm2
  os\thread\cute_sync\cute_thread_create(input_func input_name input_udata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-638) · [cute_sync.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-792) · [cute_sync.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1074)

  Source: [cute_sync.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_b69fbdd447c214db).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_thread_detach`](../../docs/core_catalog/bindings/os.lm2#L11068)

  An optimization, meaning the thread will never have `cute_thread_wait` called on it. Useful for certain long-lived threads. It is invalid to call `cute_thread_wait` on a detached thread. It is invalid to call `cute_thread_wait` on a thread more than once. Please see this link for a longer description: https://wiki.libsdl.org/SDL3/SDL_DetachThread

  **Call shape [`cute_thread_detach`](../../docs/core_catalog/bindings/os.lm2#L11068):**

  ```lm2
  os\thread\cute_sync\cute_thread_detach(input_thread)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-643) · [cute_sync.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-800) · [cute_sync.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1093)

  Source: [cute_sync.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L152) · [cute_sync.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_d6b36eff8e33b8ad).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_thread_get_id`](../../docs/core_catalog/bindings/os.lm2#L11045)

  **Call shape [`cute_thread_get_id`](../../docs/core_catalog/bindings/os.lm2#L11045):**

  ```lm2
  os\thread\cute_sync\cute_thread_get_id(input_thread)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-648) · [cute_sync.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-805) · [cute_sync.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1098)

  Source: [cute_sync.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_600144cc7da8077f).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_thread_id`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_9c76f3f12ee1686d)

  **Call form `cute_thread_id`:** C99 f() does not establish the argument contract

  **Implementation in header — source variants:** [cute_sync.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-653) · [cute_sync.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-810) · [cute_sync.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1103)

  Source: [cute_sync.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_9c76f3f12ee1686d).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_thread_wait`](../../docs/core_catalog/bindings/os.lm2#L11057)

  Waits until the thread exits (unless it has already exited), and returns the thread's return code. Unless the thread was detached, this function must be used, otherwise it is considered a leak to leave an thread hanging around (even if it finished execution and returned).

  **Call shape [`cute_thread_wait`](../../docs/core_catalog/bindings/os.lm2#L11057):**

  ```lm2
  os\thread\cute_sync\cute_thread_wait(input_thread)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-658) · [cute_sync.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-815) · [cute_sync.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1108)

  Source: [cute_sync.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L163) · [cute_sync.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_def9e8b0c15c1ce1).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\thread_current_id`](../../docs/core_catalog/bindings/os.lm2#L11604)

  **Call shape [`gb_thread_current_id`](../../docs/core_catalog/bindings/os.lm2#L11604):**

  ```lm2
  os\thread\gb\thread_current_id()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [gb.h:4742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4742)

  Source: [gb.h:994](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L994)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c4106ad4f180cac5).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_current_id](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L994)

- [`os\thread\thread_destroy`](../../docs/core_catalog/bindings/os.lm2#L11787)

  **Call shape [`gb_thread_destroy`](../../docs/core_catalog/bindings/os.lm2#L11787):**

  ```lm2
  os\thread\gb\thread_destroy(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4670)

  Source: [gb.h:989](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L989)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c451c028a1dffd84).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L989)

- [`os\thread\thread_init`](../../docs/core_catalog/bindings/os.lm2#L11792)

  **Call shape [`gb_thread_init`](../../docs/core_catalog/bindings/os.lm2#L11792):**

  ```lm2
  os\thread\gb\thread_init(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4660)

  Source: [gb.h:988](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L988)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e129f5d1501a8684).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L988)

- [`os\thread\thread_is_running`](../../docs/core_catalog/bindings/os.lm2#L11807)

  **Call shape [`gb_thread_is_running`](../../docs/core_catalog/bindings/os.lm2#L11807):**

  ```lm2
  os\thread\gb\thread_is_running(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4740)

  Source: [gb.h:993](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L993)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_56245a4511cc5950).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_is_running](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L993)

- [`os\thread\gb\thread_join`](../../docs/core_catalog/bindings/os.lm2#L11797)

  **Call shape [`gb_thread_join`](../../docs/core_catalog/bindings/os.lm2#L11797):**

  ```lm2
  os\thread\gb\thread_join(input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4726)

  Source: [gb.h:992](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L992)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9d3e630736e28ebd).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_join](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L992)

- [`os\thread\thread_set_name`](../../docs/core_catalog/bindings/os.lm2#L11567)

  **Call shape [`gb_thread_set_name`](../../docs/core_catalog/bindings/os.lm2#L11567):**

  ```lm2
  os\thread\gb\thread_set_name(input_t input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4768)

  Source: [gb.h:995](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3382350793807fd4).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_set_name](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L995)

- [`os\thread\thread_start`](../../docs/core_catalog/bindings/os.lm2#L11580)

  **Call shape [`gb_thread_start`](../../docs/core_catalog/bindings/os.lm2#L11580):**

  ```lm2
  os\thread\gb\thread_start(input_t input_proc input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4697)

  Source: [gb.h:990](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L990)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_00f653f7179684a1).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_start](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L990)

- [`os\thread\thread_start_with_stack`](../../docs/core_catalog/bindings/os.lm2#L11595)

  **Call shape [`gb_thread_start_with_stack`](../../docs/core_catalog/bindings/os.lm2#L11595):**

  ```lm2
  os\thread\gb\thread_start_with_stack(input_t input_proc input_data input_stack_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4699)

  Source: [gb.h:991](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L991)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f0d66d3c25dc4cd0).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_start_with_stack](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L991)

- [`os\thread\thrd_create`](../../docs/core_catalog/bindings/os.lm2#L13126)

  Create a new thread.

  **Result:** `thrd_success` on success, or `thrd_nomem` if no memory could
  be allocated for the thread requested, or `thrd_error` if the request
  could not be honored.

  **Upstream usage excerpt:**

  ```c
  /* This is the main program (i.e. the main thread) */
  int main()
  {
    /* Start the child thread */
    thrd_t t;
    if (thrd_create(&t, HelloThread, (void*)0) == thrd_success)
    {
      /* Wait for the thread to finish */
      thrd_join(t, NULL);
    }

    return 0;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN.

  **Call shape [`thrd_create`](../../docs/core_catalog/bindings/os.lm2#L13126):**

  ```lm2
  os\thread\tinycthread\thrd_create(input_thr input_func input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-355)

  Source: [tinycthread.h:324](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L324) · [tinycthread.h:336](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_2c3107e411f68857).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_create](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L336)

- [`os\thread\thrd_current`](../../docs/core_catalog/bindings/os.lm2#L13191)

  Identify the calling thread.

  **Result:** The identifier of the calling thread.

  **Call shape [`thrd_current`](../../docs/core_catalog/bindings/os.lm2#L13191):**

  ```lm2
  os\thread\tinycthread\thrd_current()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [tinycthread.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-387)

  Source: [tinycthread.h:338](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L338) · [tinycthread.h:341](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_0fb1f069aa7ff255).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_current](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L341)

- [`os\thread\thrd_detach`](../../docs/core_catalog/bindings/os.lm2#L13321)

  NOT YET IMPLEMENTED.

  **Call shape [`thrd_detach`](../../docs/core_catalog/bindings/os.lm2#L13321):**

  ```lm2
  os\thread\tinycthread\thrd_detach(input_thr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-396)

  Source: [tinycthread.h:343](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L343) · [tinycthread.h:345](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_55d276627c6d821b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_detach](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L345)

- [`os\thread\thrd_equal`](../../docs/core_catalog/bindings/os.lm2#L13311)

  Compare two thread identifiers. The function determines if two thread identifiers refer to the same thread.

  **Result:** Zero if the two thread identifiers refer to different threads.
  Otherwise a nonzero value is returned.

  **Call shape [`thrd_equal`](../../docs/core_catalog/bindings/os.lm2#L13311):**

  ```lm2
  os\thread\tinycthread\thrd_equal(input_thr0 input_thr1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-403)

  Source: [tinycthread.h:347](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L347) · [tinycthread.h:352](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_dd46ba538bf8ad27).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_equal](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L352)

- [`os\thread\thrd_exit`](../../docs/core_catalog/bindings/os.lm2#L13029)

  Terminate execution of the calling thread.

  **Call shape [`thrd_exit`](../../docs/core_catalog/bindings/os.lm2#L13029):**

  ```lm2
  os\thread\tinycthread\thrd_exit(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-412)

  Source: [tinycthread.h:354](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L354) · [tinycthread.h:357](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_04aa9365a56af247).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_exit](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L357)

- [`os\thread\thrd_join`](../../docs/core_catalog/bindings/os.lm2#L13156)

  Wait for a thread to terminate. The function joins the given thread with the current thread by blocking until the other thread has terminated.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Upstream usage excerpt:**

  ```c
    /* Start the child thread */
    thrd_t t;
    if (thrd_create(&t, HelloThread, (void*)0) == thrd_success)
    {
      /* Wait for the thread to finish */
      thrd_join(t, NULL);
    }

    return 0;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN.

  **Call shape [`thrd_join`](../../docs/core_catalog/bindings/os.lm2#L13156):**

  ```lm2
  os\thread\tinycthread\thrd_join(input_thr input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-426)

  Source: [tinycthread.h:359](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L359) · [tinycthread.h:368](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_2f84f25e3140cbce).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_join](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L368)

<a id="example-capi_dd46ba538bf8ad27"></a>
#### Call template: `os\thread\thrd_equal`

Compare the identities of two distinct live or still-joinable native threads.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        os\thread\tinycthread\thrd_t: thr0
        os\thread\tinycthread\thrd_t: thr1
        return: int
        run:
            return: os\thread\thrd_equal(thr0 thr1)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `thr0` | The native thrd_t of a fixture owner thread that remains alive. |
| `thr1` | The thrd_t of a successfully created different worker that has not yet been joined or detached. |

Conditions of this example:

- The native worker can immediately return a fixed integer; its identifier remains valid until the fixture joins it.
- The fixture checks creation, keeps the identifiers valid, and joins the worker after the comparison. No LMX handler waits for a Message reply inside a C callback.
- The fixture owns and joins the worker; thrd_equal merely compares identifiers.

The check expects the native result: `0`.

[LMX example](../../docs/core_catalog/bindings/systems_tinycthread.help.lm2#L53) · [LMX test](../../docs/core_catalog/bindings/systems_tinycthread.help.lm2#L67)

Test execution status: `NOT_RUN`.

### Signals and handlers

A signal can be routed to a handler or have its blocking changed in the current context.

`signal_handler` is the callback to which APR passes a received signal number for handling in a dedicated signal thread.

- [`os\thread\setup_signal_thread`](../../docs/core_catalog/bindings/os.lm2#L9670)

  Setup the process for a single thread to be used for all signal handling.

  **Call shape [`apr_setup_signal_thread`](../../docs/core_catalog/bindings/os.lm2#L9670):**

  ```lm2
  os\thread\apr\setup_signal_thread()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [netware/signals.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=en#line-67) · [unix/signals.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-393)

  Source: [apr_thread_proc.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L807) · [apr_thread_proc.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L811)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b3b9b225b1d9f692).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\signal_thread`](../../docs/core_catalog/bindings/os.lm2#L8459)

  Make the current thread listen for signals. This thread will loop forever, calling a provided function whenever it receives a signal. That functions should return 1 if the signal has been handled, 0 otherwise. In APR version 1.6 and ealier, SIGUSR2 was part of these ignored signals and thus was never passed in to the signal_handler. From APR 1.7 this is no more the case so SIGUSR2 can be handled in signal_handler and acted upon like the other asynchronous signals.

  **Call shape [`apr_signal_thread`](../../docs/core_catalog/bindings/os.lm2#L8459):**

  ```lm2
  os\thread\apr\signal_thread(input_signal_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [signals.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-313)

  Source: [apr_thread_proc.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L813) · [apr_thread_proc.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L827)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1d4abd801065e6ef).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

### One-time initialization

These operations coordinate shared initialization among participants.

`control` is the once control shared by calling threads; `func` executes once. `apr_thread_once_init` creates the control in pool `p`.

- [`os\thread\thread_once`](../../docs/core_catalog/bindings/os.lm2#L9178)

  Run the specified function one time, regardless of how many threads call it.

  **Call shape [`apr_thread_once`](../../docs/core_catalog/bindings/os.lm2#L9178):**

  ```lm2
  os\thread\apr\thread_once(input_control input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-225) · [netware/thread.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-243) · [os2/thread.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-246) · [unix/thread.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-313) · [win32/thread.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-262)

  Source: [apr_thread_proc.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L302) · [apr_thread_proc.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_553093cfd65cd4d7).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_once_init`](../../docs/core_catalog/bindings/os.lm2#L9406)

  Initialize the control variable for apr_thread_once. If this isn't called, apr_initialize won't work.

  **Call shape [`apr_thread_once_init`](../../docs/core_catalog/bindings/os.lm2#L9406):**

  ```lm2
  os\thread\apr\thread_once_init(input_control input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-209) · [netware/thread.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-236) · [os2/thread.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-234) · [unix/thread.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-303) · [win32/thread.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-255)

  Source: [apr_thread_proc.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L293) · [apr_thread_proc.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3c7cbb51d4bdf87a).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`attr` is the thread-attributes object; `guardsize` sets the guard area and `stacksize` the stack size. Both sizes are bytes.

- [`os\thread\threadattr_guardsize_set`](../../docs/core_catalog/bindings/os.lm2#L9217)

  Set the stack guard area size of newly created threads.

  **Call shape [`apr_threadattr_guardsize_set`](../../docs/core_catalog/bindings/os.lm2#L9217):**

  ```lm2
  os\thread\apr\threadattr_guardsize_set(input_attr input_guardsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-59) · [netware/thread.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-61) · [os2/thread.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-63) · [unix/thread.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-120) · [win32/thread.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-69)

  Source: [apr_thread_proc.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L246) · [apr_thread_proc.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7abd52b8140a5e6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\threadattr_stacksize_set`](../../docs/core_catalog/bindings/os.lm2#L9229)

  Set the stack size of newly created threads.

  **Call shape [`apr_threadattr_stacksize_set`](../../docs/core_catalog/bindings/os.lm2#L9229):**

  ```lm2
  os\thread\apr\threadattr_stacksize_set(input_attr input_stacksize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-53) · [netware/thread.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-54) · [os2/thread.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-56) · [unix/thread.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-104) · [win32/thread.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-62)

  Source: [apr_thread_proc.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L238) · [apr_thread_proc.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6a03d3c14887632a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

### Timers and time

A timer schedules handling after an interval; time queries help determine the next step.

`time_point` specifies a sleep duration as a timespec: seconds and nanoseconds; `remaining` receives the unused duration on interruption. Thrd_yield takes no arguments.

- [`os\thread\thrd_sleep`](../../docs/core_catalog/bindings/os.lm2#L13080)

  Put the calling thread to sleep. Suspend execution of the calling thread.

  **Result:** 0 (zero) on successful sleep, or -1 if an interrupt occurred.

  **Call shape [`thrd_sleep`](../../docs/core_catalog/bindings/os.lm2#L13080):**

  ```lm2
  os\thread\tinycthread\thrd_sleep(input_time_point input_remaining)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-459)

  Source: [tinycthread.h:370](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L370) · [tinycthread.h:380](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_eda223a0470adaa0).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_sleep](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L380)

- [`os\thread\thrd_yield`](../../docs/core_catalog/bindings/os.lm2#L13200)

  Yield execution to another thread. Permit other threads to run, even if the current thread would ordinarily continue to run.

  **Call shape [`thrd_yield`](../../docs/core_catalog/bindings/os.lm2#L13200):**

  ```lm2
  os\thread\tinycthread\thrd_yield()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [tinycthread.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-506)

  Source: [tinycthread.h:382](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L382) · [tinycthread.h:386](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_79b424762d76bcdc).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_yield](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L386)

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

- [`os\thread\CreateMutex`](../../docs/core_catalog/bindings/os.lm2#L12513)

  Create a new mutex.

  **Result:** the initialized and unlocked mutex or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateMutex`](../../docs/core_catalog/bindings/os.lm2#L12513):**

  ```lm2
  os\thread\sdl\CreateMutex()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [generic/SDL_sysmutex.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=en#line-34) · [n3ds/SDL_sysmutex.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=en#line-29) · [psp/SDL_sysmutex.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=en#line-39) · [pthread/SDL_sysmutex.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=en#line-28) · [vita/SDL_sysmutex.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=en#line-35) · [windows/SDL_sysmutex.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=en#line-182)

  Source: [SDL_mutex.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L298) · [SDL_mutex.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55d357ceb1608b70).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateMutex](https://wiki.libsdl.org/SDL3/SDL_CreateMutex) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\CreateRWLock`](../../docs/core_catalog/bindings/os.lm2#L12524)

  Create a new read/write lock.

  **Result:** the initialized and unlocked read/write lock or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_CreateRWLock`](../../docs/core_catalog/bindings/os.lm2#L12524):**

  ```lm2
  os\thread\sdl\CreateRWLock()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [SDL_sysrwlock.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=en#line-32) · [SDL_sysrwlock_srw.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=en#line-157)

  Source: [SDL_mutex.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L440) · [SDL_mutex.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6363dd894102b85d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateRWLock](https://wiki.libsdl.org/SDL3/SDL_CreateRWLock) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\global_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L9312)

  Re-open a mutex in a child process. This function must be called to maintain portability, even if the underlying lock mechanism does not require it.

  **Call shape [`apr_global_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L9312):**

  ```lm2
  os\thread\apr\global_mutex_child_init(input_mutex input_fname input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [global_mutex.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-82)

  Source: [apr_global_mutex.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L81) · [apr_global_mutex.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f694402fb04517e4).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\global_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9294)

  Create and initialize a mutex that can be used to synchronize both processes and threads. Note: There is considerable overhead in using this API if only cross-process or cross-thread mutual exclusion is required. See apr_proc_mutex.h and apr_thread_mutex.h for more specialized lock routines.

  **Call shape [`apr_global_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9294):**

  ```lm2
  os\thread\apr\global_mutex_create(input_mutex input_fname input_mech input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [global_mutex.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-46)

  Source: [apr_global_mutex.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L51) · [apr_global_mutex.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_24327330ee56849b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\cute_mutex_create`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_976e1f48c0ed3e12)

  Creates an unlocked mutex.

  **Call form `cute_mutex_create`:** C99 f() does not establish the argument contract

  **Implementation in header — source variants:** [cute_sync.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-535) · [cute_sync.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-682) · [cute_sync.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-866)

  Source: [cute_sync.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L77) · [cute_sync.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_976e1f48c0ed3e12).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\mutex_init`](../../docs/core_catalog/bindings/os.lm2#L11711)

  **Call shape [`gb_mutex_init`](../../docs/core_catalog/bindings/os.lm2#L11711):**

  ```lm2
  os\thread\gb\mutex_init(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4612)

  Source: [gb.h:947](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L947)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_5991e23377880324).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_mutex_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L947)

- [`os\thread\thread_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9393)

  Create and initialize a mutex that can be used to synchronize threads.

  **Call shape [`apr_thread_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9393):**

  ```lm2
  os\thread\apr\thread_mutex_create(input_mutex input_flags input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_mutex.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=en#line-42) · [netware/thread_mutex.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=en#line-33) · [os2/thread_mutex.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=en#line-37) · [unix/thread_mutex.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=en#line-37) · [win32/thread_mutex.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=en#line-42)

  Source: [apr_thread_mutex.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L52) · [apr_thread_mutex.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dfc91ed87e6c0e90).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_rwlock_create`](../../docs/core_catalog/bindings/os.lm2#L9419)

  Create and initialize a read-write lock that can be used to synchronize threads.

  **Call shape [`apr_thread_rwlock_create`](../../docs/core_catalog/bindings/os.lm2#L9419):**

  ```lm2
  os\thread\apr\thread_rwlock_create(input_rwlock input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_rwlock.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=en#line-53) · [netware/thread_rwlock.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=en#line-32) · [os2/thread_rwlock.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=en#line-33) · [unix/thread_rwlock.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-40) · [unix/thread_rwlock.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-142) · [win32/thread_rwlock.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=en#line-37)

  Source: [apr_thread_rwlock.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L53) · [apr_thread_rwlock.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_437ba53d5061ce11).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\mtx_init`](../../docs/core_catalog/bindings/os.lm2#L13096)

  Create a mutex object. `mtx_plain` for a simple non-recursive mutex `mtx_timed` for a non-recursive mutex that supports timeout `mtx_try` for a non-recursive mutex that supports test and return `mtx_plain` | `mtx_recursive` (same as `mtx_plain`, but recursive) `mtx_timed` | `mtx_recursive` (same as `mtx_timed`, but recursive) `mtx_try` | `mtx_recursive` (same as `mtx_try`, but recursive)

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`mtx_init`](../../docs/core_catalog/bindings/os.lm2#L13096):**

  ```lm2
  os\thread\tinycthread\mtx_init(input_mtx input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-50)

  Source: [tinycthread.c:39](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.c#L39) · [tinycthread.h:188](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_c9ec46b33ddf0e4d).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: mtx_init](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L200)

- [`os\thread\cute_rw_lock_create`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_5c534ed27f6792c0)

  Constructs an unlocked mutual exclusion read/write lock. The `rw` lock can safely sit on the stack.

  **Call form `cute_rw_lock_create`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sync.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1144)

  Source: [cute_sync.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L233) · [cute_sync.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_5c534ed27f6792c0).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

#### Completion and release

`mutex`, `rwlock`, `m`, `mtx` or `rw` selects a synchronization object to destroy. Use the destroy operation from the same API as create/init.

- [`os\thread\DestroyMutex`](../../docs/core_catalog/bindings/os.lm2#L12641)

  Destroy a mutex created with SDL_CreateMutex().

  **Call shape [`SDL_DestroyMutex`](../../docs/core_catalog/bindings/os.lm2#L12641):**

  ```lm2
  os\thread\sdl\DestroyMutex(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [generic/SDL_sysmutex.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=en#line-54) · [n3ds/SDL_sysmutex.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=en#line-38) · [psp/SDL_sysmutex.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=en#line-59) · [pthread/SDL_sysmutex.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=en#line-54) · [vita/SDL_sysmutex.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=en#line-55) · [windows/SDL_sysmutex.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=en#line-207)

  Source: [SDL_mutex.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L393) · [SDL_mutex.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a22f05bb899edc9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyMutex](https://wiki.libsdl.org/SDL3/SDL_DestroyMutex) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\DestroyRWLock`](../../docs/core_catalog/bindings/os.lm2#L12720)

  Destroy a read/write lock created with SDL_CreateRWLock().

  **Call shape [`SDL_DestroyRWLock`](../../docs/core_catalog/bindings/os.lm2#L12720):**

  ```lm2
  os\thread\sdl\DestroyRWLock(input_rwlock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [SDL_sysrwlock.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=en#line-48) · [SDL_sysrwlock_srw.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=en#line-186)

  Source: [SDL_mutex.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L643) · [SDL_mutex.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L660)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e57fed687223c70f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyRWLock](https://wiki.libsdl.org/SDL3/SDL_DestroyRWLock) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\global_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9728)

  Destroy the mutex and free the memory associated with the lock.

  **Call shape [`apr_global_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9728):**

  ```lm2
  os\thread\apr\global_mutex_destroy(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [global_mutex.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-215)

  Source: [apr_global_mutex.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L130) · [apr_global_mutex.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_adc78b75b2e28bfe).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\cute_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L10963)

  **Call shape [`cute_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L10963):**

  ```lm2
  os\thread\cute_sync\cute_mutex_destroy(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-562) · [cute_sync.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-708) · [cute_sync.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-891)

  Source: [cute_sync.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_8d9fbf7bab4062b0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L11706)

  **Call shape [`gb_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L11706):**

  ```lm2
  os\thread\gb\mutex_destroy(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4622)

  Source: [gb.h:948](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L948)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3ebfe1d1ef728b9c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_mutex_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L948)

- [`os\thread\thread_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9885)

  Destroy the mutex and free the memory associated with the lock.

  **Call shape [`apr_thread_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9885):**

  ```lm2
  os\thread\apr\thread_mutex_destroy(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_mutex.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=en#line-191) · [netware/thread_mutex.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=en#line-166) · [os2/thread_mutex.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=en#line-100) · [unix/thread_mutex.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=en#line-323) · [win32/thread_mutex.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=en#line-169)

  Source: [apr_thread_mutex.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L103) · [apr_thread_mutex.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b1f44a2b523467e6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_rwlock_destroy`](../../docs/core_catalog/bindings/os.lm2#L9917)

  Destroy the read-write lock and free the associated memory.

  **Call shape [`apr_thread_rwlock_destroy`](../../docs/core_catalog/bindings/os.lm2#L9917):**

  ```lm2
  os\thread\apr\thread_rwlock_destroy(input_rwlock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_rwlock.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=en#line-179) · [netware/thread_rwlock.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=en#line-91) · [os2/thread_rwlock.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=en#line-179) · [unix/thread_rwlock.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-135) · [unix/thread_rwlock.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-173) · [win32/thread_rwlock.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=en#line-160)

  Source: [apr_thread_rwlock.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L109) · [apr_thread_rwlock.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3169cadf575645d8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\mtx_destroy`](../../docs/core_catalog/bindings/os.lm2#L13277)

  Release any resources used by the given mutex.

  **Call shape [`mtx_destroy`](../../docs/core_catalog/bindings/os.lm2#L13277):**

  ```lm2
  os\thread\tinycthread\mtx_destroy(input_mtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-71)

  Source: [tinycthread.h:202](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L202) · [tinycthread.h:205](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_119d50abe17cb7d6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: mtx_destroy](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L205)

- [`os\thread\cute_rw_lock_destroy`](../../docs/core_catalog/bindings/os.lm2#L10985)

  Destroys the internal semaphores, and mutex.

  **Call shape [`cute_rw_lock_destroy`](../../docs/core_catalog/bindings/os.lm2#L10985):**

  ```lm2
  os\thread\cute_sync\cute_rw_lock_destroy(input_rw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_sync.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1203)

  Source: [cute_sync.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L262) · [cute_sync.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_47bd4ab7f5be3f30).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

#### Operations on working state

| Arguments | Purpose and use |
| --- | --- |
| `mutex`, `rwlock`, `lock`, `m`, `mtx`, `rw` | A mutex/rwlock/spinlock object selects the synchronized resource; lock/trylock/unlock selects the action, and read/write selects the rwlock mode. |
| `timeout`, `ts` | APR timedlock takes a relative timeout in microseconds; mtx_timedlock takes an absolute UTC deadline as a timespec. |
| `a`, `time_out` | A GB atomic spin lock uses atomic a; time_out limits attempts, and a negative value leaves the wait without that limit. |

- [`os\thread\LockMutex`](../../docs/core_catalog/bindings/os.lm2#L12647)

  Lock the mutex.

  **Call shape [`SDL_LockMutex`](../../docs/core_catalog/bindings/os.lm2#L12647):**

  ```lm2
  os\thread\sdl\LockMutex(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [generic/SDL_sysmutex.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=en#line-64) · [n3ds/SDL_sysmutex.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=en#line-43) · [psp/SDL_sysmutex.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=en#line-67) · [pthread/SDL_sysmutex.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=en#line-62) · [vita/SDL_sysmutex.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=en#line-63) · [windows/SDL_sysmutex.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=en#line-214)

  Source: [SDL_mutex.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L322) · [SDL_mutex.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L346)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6232e39dd8ae4d1b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LockMutex](https://wiki.libsdl.org/SDL3/SDL_LockMutex) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\LockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L12726)

  Lock the read/write lock for _read only_ operations.

  **Call shape [`SDL_LockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L12726):**

  ```lm2
  os\thread\sdl\LockRWLockForReading(input_rwlock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [SDL_sysrwlock.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=en#line-56) · [SDL_sysrwlock_srw.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=en#line-193)

  Source: [SDL_mutex.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L484) · [SDL_mutex.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5805e9c5933e5516).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LockRWLockForReading](https://wiki.libsdl.org/SDL3/SDL_LockRWLockForReading) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\LockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L12732)

  Lock the read/write lock for _write_ operations.

  **Call shape [`SDL_LockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L12732):**

  ```lm2
  os\thread\sdl\LockRWLockForWriting(input_rwlock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [SDL_sysrwlock.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=en#line-64) · [SDL_sysrwlock_srw.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=en#line-200)

  Source: [SDL_mutex.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L523) · [SDL_mutex.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_999320833591e84c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LockRWLockForWriting](https://wiki.libsdl.org/SDL3/SDL_LockRWLockForWriting) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\LockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12803)

  Lock a spin lock by setting it to a non-zero value.

  **Call shape [`SDL_LockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12803):**

  ```lm2
  os\thread\sdl\LockSpinlock(input_lock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_spinlock.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_spinlock.c&lang=en#line-150)

  Source: [SDL_atomic.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L102) · [SDL_atomic.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef0c05bfe9ef424e).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LockSpinlock](https://wiki.libsdl.org/SDL3/SDL_LockSpinlock) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\TryLockMutex`](../../docs/core_catalog/bindings/os.lm2#L12632)

  Try to lock a mutex without blocking.

  **Result:** true on success, false if the mutex would block.

  **Call shape [`SDL_TryLockMutex`](../../docs/core_catalog/bindings/os.lm2#L12632):**

  ```lm2
  os\thread\sdl\TryLockMutex(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [generic/SDL_sysmutex.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=en#line-84) · [n3ds/SDL_sysmutex.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=en#line-50) · [psp/SDL_sysmutex.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=en#line-75) · [pthread/SDL_sysmutex.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=en#line-86) · [vita/SDL_sysmutex.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=en#line-71) · [windows/SDL_sysmutex.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=en#line-221)

  Source: [SDL_mutex.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L348) · [SDL_mutex.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b06f069ae97ad589).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_TryLockMutex](https://wiki.libsdl.org/SDL3/SDL_TryLockMutex) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\TryLockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L12704)

  Try to lock a read/write lock _for reading_ without blocking.

  **Result:** true on success, false if the lock would block.

  **Call shape [`SDL_TryLockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L12704):**

  ```lm2
  os\thread\sdl\TryLockRWLockForReading(input_rwlock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [generic/SDL_sysrwlock.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysrwlock.c&lang=en#line-142) · [pthread/SDL_sysrwlock.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=en#line-72) · [SDL_sysrwlock_srw.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=en#line-207)

  Source: [SDL_mutex.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L556) · [SDL_mutex.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L581)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_755ebdd0604da3b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_TryLockRWLockForReading](https://wiki.libsdl.org/SDL3/SDL_TryLockRWLockForReading) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\TryLockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L12711)

  Try to lock a read/write lock _for writing_ without blocking.

  **Result:** true on success, false if the lock would block.

  **Call shape [`SDL_TryLockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L12711):**

  ```lm2
  os\thread\sdl\TryLockRWLockForWriting(input_rwlock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [generic/SDL_sysrwlock.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysrwlock.c&lang=en#line-170) · [pthread/SDL_sysrwlock.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=en#line-89) · [SDL_sysrwlock_srw.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=en#line-216)

  Source: [SDL_mutex.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L583) · [SDL_mutex.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_298b0dc658ac8c3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_TryLockRWLockForWriting](https://wiki.libsdl.org/SDL3/SDL_TryLockRWLockForWriting) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\TryLockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12794)

  Try to lock a spin lock by setting it to a non-zero value.

  **Result:** true if the lock succeeded, false if the lock is already held.

  **Call shape [`SDL_TryLockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12794):**

  ```lm2
  os\thread\sdl\TryLockSpinlock(input_lock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_spinlock.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_spinlock.c&lang=en#line-48)

  Source: [SDL_spinlock.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/atomic/SDL_spinlock.c#L47) · [SDL_atomic.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2230e125c37bf03).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_TryLockSpinlock](https://wiki.libsdl.org/SDL3/SDL_TryLockSpinlock) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\UnlockMutex`](../../docs/core_catalog/bindings/os.lm2#L12653)

  Unlock the mutex.

  **Call shape [`SDL_UnlockMutex`](../../docs/core_catalog/bindings/os.lm2#L12653):**

  ```lm2
  os\thread\sdl\UnlockMutex(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [generic/SDL_sysmutex.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=en#line-108) · [n3ds/SDL_sysmutex.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=en#line-58) · [psp/SDL_sysmutex.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=en#line-92) · [pthread/SDL_sysmutex.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=en#line-127) · [vita/SDL_sysmutex.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=en#line-89) · [windows/SDL_sysmutex.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=en#line-231)

  Source: [SDL_mutex.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L371) · [SDL_mutex.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L391)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae980e51980d06b1).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UnlockMutex](https://wiki.libsdl.org/SDL3/SDL_UnlockMutex) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\UnlockRWLock`](../../docs/core_catalog/bindings/os.lm2#L12738)

  Unlock the read/write lock.

  **Call shape [`SDL_UnlockRWLock`](../../docs/core_catalog/bindings/os.lm2#L12738):**

  ```lm2
  os\thread\sdl\UnlockRWLock(input_rwlock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [SDL_sysrwlock.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=en#line-106) · [SDL_sysrwlock_srw.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=en#line-225)

  Source: [SDL_mutex.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L615) · [SDL_mutex.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L641)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_327379b54fa91454).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UnlockRWLock](https://wiki.libsdl.org/SDL3/SDL_UnlockRWLock) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\UnlockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12809)

  Unlock a spin lock by setting it to 0.

  **Call shape [`SDL_UnlockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12809):**

  ```lm2
  os\thread\sdl\UnlockSpinlock(input_lock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_spinlock.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_spinlock.c&lang=en#line-165)

  Source: [SDL_atomic.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L119) · [SDL_atomic.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_485456a6c077d97b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UnlockSpinlock](https://wiki.libsdl.org/SDL3/SDL_UnlockSpinlock) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\global_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9735)

  Acquire the lock for the given mutex. If the mutex is already locked, the current thread will be put to sleep until the lock becomes available.

  **Call shape [`apr_global_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9735):**

  ```lm2
  os\thread\apr\global_mutex_lock(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [global_mutex.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-93)

  Source: [apr_global_mutex.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L97) · [apr_global_mutex.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_effb615d036cda06).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\global_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L9759)

  Return the name of the lockfile for the mutex, or NULL if the mutex doesn't use a lock file

  **Call shape [`apr_global_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L9759):**

  ```lm2
  os\thread\apr\global_mutex_lockfile(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [global_mutex.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-220)

  Source: [apr_global_mutex.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L136) · [apr_global_mutex.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0dca1ba254f0e266).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\global_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L9718)

  Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

  **Call shape [`apr_global_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L9718):**

  ```lm2
  os\thread\apr\global_mutex_mech(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [global_mutex.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-225)

  Source: [apr_global_mutex.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L142) · [apr_global_mutex.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_67d5333986d167b6).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\global_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L8754)

  Attempt to acquire the lock for the given mutex until timeout expires. If the acquisition time outs, the call returns with APR_TIMEUP.

  **Call shape [`apr_global_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L8754):**

  ```lm2
  os\thread\apr\global_mutex_timedlock(input_mutex input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [global_mutex.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-145)

  Source: [apr_global_mutex.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L113) · [apr_global_mutex.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_11510d4af85e2399).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\global_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9743)

  Attempt to acquire the lock for the given mutex. If the mutex has already been acquired, the call returns immediately with APR_EBUSY. Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

  **Call shape [`apr_global_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9743):**

  ```lm2
  os\thread\apr\global_mutex_trylock(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [global_mutex.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-119)

  Source: [apr_global_mutex.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L104) · [apr_global_mutex.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_71e3667a6b2b301f).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\global_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9749)

  Release the lock for the given mutex.

  **Call shape [`apr_global_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9749):**

  ```lm2
  os\thread\apr\global_mutex_unlock(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [global_mutex.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-186)

  Source: [apr_global_mutex.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L124) · [apr_global_mutex.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e94506c0fe66291d).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L11716)

  **Call shape [`gb_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L11716):**

  ```lm2
  os\thread\gb\mutex_lock(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4630)

  Source: [gb.h:949](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L949)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b1214a9dcd114a1c).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_mutex_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L949)

- [`os\thread\mutex_try_lock`](../../docs/core_catalog/bindings/os.lm2#L11698)

  **Call shape [`gb_mutex_try_lock`](../../docs/core_catalog/bindings/os.lm2#L11698):**

  ```lm2
  os\thread\gb\mutex_try_lock(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4638)

  Source: [gb.h:950](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L950)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_14f7219be35e9d60).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_mutex_try_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L950)

- [`os\thread\mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L11721)

  **Call shape [`gb_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L11721):**

  ```lm2
  os\thread\gb\mutex_unlock(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4646)

  Source: [gb.h:951](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L951)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9bcd799f65461f24).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_mutex_unlock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L951)

- [`os\thread\thread_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9892)

  Acquire the lock for the given mutex. If the mutex is already locked, the current thread will be put to sleep until the lock becomes available.

  **Call shape [`apr_thread_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9892):**

  ```lm2
  os\thread\apr\thread_mutex_lock(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_mutex.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=en#line-84) · [netware/thread_mutex.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=en#line-71) · [os2/thread_mutex.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=en#line-58) · [unix/thread_mutex.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=en#line-101) · [win32/thread_mutex.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=en#line-87)

  Source: [apr_thread_mutex.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L70) · [apr_thread_mutex.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_00d9f6a1d3377d42).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L9163)

  Attempt to acquire the lock for the given mutex until timeout expires. If the acquisition time outs, the call returns with APR_TIMEUP.

  **Call shape [`apr_thread_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L9163):**

  ```lm2
  os\thread\apr\thread_mutex_timedlock(input_mutex input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_mutex.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=en#line-134) · [netware/thread_mutex.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=en#line-114) · [os2/thread_mutex.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=en#line-75) · [unix/thread_mutex.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=en#line-196) · [win32/thread_mutex.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=en#line-117)

  Source: [apr_thread_mutex.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L86) · [apr_thread_mutex.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c26720ecf799ffc5).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9900)

  Attempt to acquire the lock for the given mutex. If the mutex has already been acquired, the call returns immediately with APR_EBUSY. Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

  **Call shape [`apr_thread_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9900):**

  ```lm2
  os\thread\apr\thread_mutex_trylock(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_mutex.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=en#line-108) · [netware/thread_mutex.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=en#line-93) · [os2/thread_mutex.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=en#line-66) · [unix/thread_mutex.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=en#line-149) · [win32/thread_mutex.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=en#line-101)

  Source: [apr_thread_mutex.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L77) · [apr_thread_mutex.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0afb38cf3b106506).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9906)

  Release the lock for the given mutex.

  **Call shape [`apr_thread_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9906):**

  ```lm2
  os\thread\apr\thread_mutex_unlock(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_mutex.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=en#line-168) · [netware/thread_mutex.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=en#line-144) · [os2/thread_mutex.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=en#line-92) · [unix/thread_mutex.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=en#line-284) · [win32/thread_mutex.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=en#line-151)

  Source: [apr_thread_mutex.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L97) · [apr_thread_mutex.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0116a22d236ed4c5).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_rwlock_rdlock`](../../docs/core_catalog/bindings/os.lm2#L9924)

  Acquire a shared-read lock on the given read-write lock. This will allow multiple threads to enter the same critical section while they have acquired the read lock.

  **Call shape [`apr_thread_rwlock_rdlock`](../../docs/core_catalog/bindings/os.lm2#L9924):**

  ```lm2
  os\thread\apr\thread_rwlock_rdlock(input_rwlock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_rwlock.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=en#line-83) · [netware/thread_rwlock.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=en#line-59) · [os2/thread_rwlock.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=en#line-64) · [unix/thread_rwlock.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-64) · [unix/thread_rwlock.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-148) · [win32/thread_rwlock.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=en#line-85)

  Source: [apr_thread_rwlock.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L62) · [apr_thread_rwlock.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ee94d01ba0b043c7).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_rwlock_tryrdlock`](../../docs/core_catalog/bindings/os.lm2#L9933)

  Attempt to acquire the shared-read lock on the given read-write lock. This is the same as apr_thread_rwlock_rdlock(), only that the function fails if there is another thread holding the write lock, or if there are any write threads blocking on the lock. If the function fails for this case, APR_EBUSY will be returned. Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

  **Call shape [`apr_thread_rwlock_tryrdlock`](../../docs/core_catalog/bindings/os.lm2#L9933):**

  ```lm2
  os\thread\apr\thread_rwlock_tryrdlock(input_rwlock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_rwlock.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=en#line-103) · [netware/thread_rwlock.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=en#line-65) · [os2/thread_rwlock.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=en#line-85) · [unix/thread_rwlock.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-77) · [unix/thread_rwlock.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-153) · [win32/thread_rwlock.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=en#line-91)

  Source: [apr_thread_rwlock.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L70) · [apr_thread_rwlock.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2f8f2e4250b44774).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_rwlock_trywrlock`](../../docs/core_catalog/bindings/os.lm2#L9942)

  Attempt to acquire the exclusive-write lock on the given read-write lock. This is the same as apr_thread_rwlock_wrlock(), only that the function fails if there is any other thread holding the lock (for reading or writing), in which case the function will return APR_EBUSY. Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

  **Call shape [`apr_thread_rwlock_trywrlock`](../../docs/core_catalog/bindings/os.lm2#L9942):**

  ```lm2
  os\thread\apr\thread_rwlock_trywrlock(input_rwlock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_rwlock.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=en#line-139) · [netware/thread_rwlock.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=en#line-78) · [os2/thread_rwlock.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=en#line-128) · [unix/thread_rwlock.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-106) · [unix/thread_rwlock.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-163) · [win32/thread_rwlock.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=en#line-132)

  Source: [apr_thread_rwlock.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L91) · [apr_thread_rwlock.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9215c67bb1aa4bc7).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_rwlock_unlock`](../../docs/core_catalog/bindings/os.lm2#L9949)

  Release either the read or write lock currently held by the calling thread associated with the given read-write lock.

  **Call shape [`apr_thread_rwlock_unlock`](../../docs/core_catalog/bindings/os.lm2#L9949):**

  ```lm2
  os\thread\apr\thread_rwlock_unlock(input_rwlock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_rwlock.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=en#line-144) · [netware/thread_rwlock.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=en#line-85) · [os2/thread_rwlock.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=en#line-152) · [unix/thread_rwlock.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-122) · [unix/thread_rwlock.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-168) · [win32/thread_rwlock.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=en#line-137)

  Source: [apr_thread_rwlock.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L102) · [apr_thread_rwlock.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1f3200c267743e08).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_rwlock_wrlock`](../../docs/core_catalog/bindings/os.lm2#L9957)

  Acquire an exclusive-write lock on the given read-write lock. This will allow only one single thread to enter the critical sections. If there are any threads currently holding the read-lock, this thread is put to sleep until it can have exclusive access to the lock.

  **Call shape [`apr_thread_rwlock_wrlock`](../../docs/core_catalog/bindings/os.lm2#L9957):**

  ```lm2
  os\thread\apr\thread_rwlock_wrlock(input_rwlock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_rwlock.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=en#line-108) · [netware/thread_rwlock.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=en#line-72) · [os2/thread_rwlock.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=en#line-103) · [unix/thread_rwlock.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-93) · [unix/thread_rwlock.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-158) · [win32/thread_rwlock.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=en#line-127)

  Source: [apr_thread_rwlock.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L82) · [apr_thread_rwlock.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c92499534570acd4).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\mtx_lock`](../../docs/core_catalog/bindings/os.lm2#L13252)

  Lock the given mutex. Blocks until the given mutex can be locked. If the mutex is non-recursive, and the calling thread already has a lock on the mutex, this call will block forever.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`mtx_lock`](../../docs/core_catalog/bindings/os.lm2#L13252):**

  ```lm2
  os\thread\tinycthread\mtx_lock(input_mtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-80)

  Source: [tinycthread.h:207](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L207) · [tinycthread.h:215](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_f53e11efe3b3d51e).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: mtx_lock](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L215)

- [`os\thread\mtx_timedlock`](../../docs/core_catalog/bindings/os.lm2#L13109)

  NOT YET IMPLEMENTED.

  **Call shape [`mtx_timedlock`](../../docs/core_catalog/bindings/os.lm2#L13109):**

  ```lm2
  os\thread\tinycthread\mtx_timedlock(input_mtx input_ts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-95)

  Source: [tinycthread.h:217](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L217) · [tinycthread.h:219](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_f2a12ebae9124e1f).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: mtx_timedlock](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L219)

- [`os\thread\mtx_trylock`](../../docs/core_catalog/bindings/os.lm2#L13261)

  Try to lock the given mutex. The specified mutex shall support either test and return or timeout. If the mutex is already locked, the function returns without blocking.

  **Result:** `thrd_success` on success, or `thrd_busy` if the resource
  requested is already in use, or `thrd_error` if the request could not be
  honored.

  **Call shape [`mtx_trylock`](../../docs/core_catalog/bindings/os.lm2#L13261):**

  ```lm2
  os\thread\tinycthread\mtx_trylock(input_mtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-103)

  Source: [tinycthread.h:221](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L221) · [tinycthread.h:229](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_da17b18e1ba435d7).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: mtx_trylock](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L229)

- [`os\thread\mtx_unlock`](../../docs/core_catalog/bindings/os.lm2#L13268)

  Unlock the given mutex.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`mtx_unlock`](../../docs/core_catalog/bindings/os.lm2#L13268):**

  ```lm2
  os\thread\tinycthread\mtx_unlock(input_mtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-118)

  Source: [tinycthread.h:231](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L231) · [tinycthread.h:236](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_c4e904628b6bb302).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: mtx_unlock](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L236)

- [`os\thread\atomic32_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11392)

  **Call shape [`gb_atomic32_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11392):**

  ```lm2
  os\thread\gb\atomic32_spin_lock(input_a input_time_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4422)

  Source: [gb.h:884](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L884)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9c1ce246a009413f).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_spin_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L884)

- [`os\thread\atomic32_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11632)

  **Call shape [`gb_atomic32_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11632):**

  ```lm2
  os\thread\gb\atomic32_spin_unlock(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4432)

  Source: [gb.h:885](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L885)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_cca08a858992820d).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_spin_unlock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L885)

- [`os\thread\atomic64_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11463)

  **Call shape [`gb_atomic64_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11463):**

  ```lm2
  os\thread\gb\atomic64_spin_lock(input_a input_time_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4437)

  Source: [gb.h:896](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L896)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8beaceeb143944d7).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_spin_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L896)

- [`os\thread\atomic64_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11660)

  **Call shape [`gb_atomic64_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11660):**

  ```lm2
  os\thread\gb\atomic64_spin_unlock(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4448)

  Source: [gb.h:897](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L897)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d4137e44e85e2ae6).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_spin_unlock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L897)

- [`os\thread\atomic_ptr_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11475)

  **Call shape [`gb_atomic_ptr_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11475):**

  ```lm2
  os\thread\gb\atomic_ptr_spin_lock(input_a input_time_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4494) · [gb.h:4527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4527)

  Source: [gb.h:908](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L908)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_96894ad2f3b9357d).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_spin_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L908)

- [`os\thread\atomic_ptr_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11688)

  **Call shape [`gb_atomic_ptr_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11688):**

  ```lm2
  os\thread\gb\atomic_ptr_spin_unlock(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4497) · [gb.h:4530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4530)

  Source: [gb.h:909](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L909)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3f97887e05c08afc).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_spin_unlock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L909)

- [`os\thread\cute_lock`](../../docs/core_catalog/bindings/os.lm2#L10943)

  Returns 1 on success, zero otherwise.

  **Call shape [`cute_lock`](../../docs/core_catalog/bindings/os.lm2#L10943):**

  ```lm2
  os\thread\cute_sync\cute_lock(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-542) · [cute_sync.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-690) · [cute_sync.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-874)

  Source: [cute_sync.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L82) · [cute_sync.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_5f88c2dd009e6783).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_read_lock`](../../docs/core_catalog/bindings/os.lm2#L10973)

  Locks for reading. Many simultaneous readers are allowed.

  **Call shape [`cute_read_lock`](../../docs/core_catalog/bindings/os.lm2#L10973):**

  ```lm2
  os\thread\cute_sync\cute_read_lock(input_rw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_sync.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1155)

  Source: [cute_sync.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L239) · [cute_sync.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_2f396e4c4b5f2d11).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_read_unlock`](../../docs/core_catalog/bindings/os.lm2#L10979)

  Undoes a single call to `cute_read_lock`.

  **Call shape [`cute_read_unlock`](../../docs/core_catalog/bindings/os.lm2#L10979):**

  ```lm2
  os\thread\cute_sync\cute_read_unlock(input_rw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_sync.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1164)

  Source: [cute_sync.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L244) · [cute_sync.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_3e88166780ee8498).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_trylock`](../../docs/core_catalog/bindings/os.lm2#L10949)

  Attempts to lock the mutex without blocking. Returns one if lock was acquired, otherwise returns zero.

  **Call shape [`cute_trylock`](../../docs/core_catalog/bindings/os.lm2#L10949):**

  ```lm2
  os\thread\cute_sync\cute_trylock(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-556) · [cute_sync.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-702) · [cute_sync.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-886)

  Source: [cute_sync.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L92) · [cute_sync.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_54d4465b6ed2b8a7).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_unlock`](../../docs/core_catalog/bindings/os.lm2#L10955)

  Returns 1 on success, zero otherwise.

  **Call shape [`cute_unlock`](../../docs/core_catalog/bindings/os.lm2#L10955):**

  ```lm2
  os\thread\cute_sync\cute_unlock(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-549) · [cute_sync.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-696) · [cute_sync.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-880)

  Source: [cute_sync.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L87) · [cute_sync.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_8a6f831c599e07f8).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_write_lock`](../../docs/core_catalog/bindings/os.lm2#L10991)

  Locks for writing. When locked for writing, only one writer can be present, and no readers.

  **Call shape [`cute_write_lock`](../../docs/core_catalog/bindings/os.lm2#L10991):**

  ```lm2
  os\thread\cute_sync\cute_write_lock(input_rw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_sync.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1175)

  Source: [cute_sync.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L249) · [cute_sync.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_daaa4b874469aac3).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_write_unlock`](../../docs/core_catalog/bindings/os.lm2#L10997)

  Undoes a single call to `cute_write_lock`.

  **Call shape [`cute_write_unlock`](../../docs/core_catalog/bindings/os.lm2#L10997):**

  ```lm2
  os\thread\cute_sync\cute_write_unlock(input_rw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_sync.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1189)

  Source: [cute_sync.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L257) · [cute_sync.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_99ea10d80d5e2f0a).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

#### State and parameter queries

`mutex` is an APR global mutex; the result names the mechanism it uses.

- [`os\thread\global_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L9766)

  Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

  **Call shape [`apr_global_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L9766):**

  ```lm2
  os\thread\apr\global_mutex_name(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [global_mutex.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-230)

  Source: [apr_global_mutex.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L149) · [apr_global_mutex.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e700231df22454ca).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

### One-time initialization

These operations coordinate shared initialization among participants.

`state` is an SDL_InitState shared between threads. ShouldInit/ShouldQuit selects a thread for the transition; SetInitialized records the outcome according to `initialized`.

- [`os\thread\SetInitialized`](../../docs/core_catalog/bindings/os.lm2#L12359)

  Finish an initialization state transition.

  **Call shape [`SDL_SetInitialized`](../../docs/core_catalog/bindings/os.lm2#L12359):**

  ```lm2
  os\thread\sdl\SetInitialized(input_state input_initialized)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-584)

  Source: [SDL_mutex.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1090) · [SDL_mutex.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1107)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0852243c4c3a0a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetInitialized](https://wiki.libsdl.org/SDL3/SDL_SetInitialized) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\ShouldInit`](../../docs/core_catalog/bindings/os.lm2#L12613)

  Return whether initialization should be done.

  **Result:** true if initialization needs to be done, false otherwise.

  **Call shape [`SDL_ShouldInit`](../../docs/core_catalog/bindings/os.lm2#L12613):**

  ```lm2
  os\thread\sdl\ShouldInit(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-556)

  Source: [SDL_mutex.h:1046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1046) · [SDL_mutex.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1067)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0afe37d6128027de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShouldInit](https://wiki.libsdl.org/SDL3/SDL_ShouldInit) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\ShouldQuit`](../../docs/core_catalog/bindings/os.lm2#L12620)

  Return whether cleanup should be done.

  **Result:** true if cleanup needs to be done, false otherwise.

  **Call shape [`SDL_ShouldQuit`](../../docs/core_catalog/bindings/os.lm2#L12620):**

  ```lm2
  os\thread\sdl\ShouldQuit(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-570)

  Source: [SDL_mutex.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1069) · [SDL_mutex.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1088)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2466b8d0bd34e555).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShouldQuit](https://wiki.libsdl.org/SDL3/SDL_ShouldQuit) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`os\thread\cute_semaphore_create`](../../docs/core_catalog/bindings/os.lm2#L10769)

  Creates a semaphore with an initial internal value of `initial_count`. Returns NULL on failure.

  **Call shape [`cute_semaphore_create`](../../docs/core_catalog/bindings/os.lm2#L10769):**

  ```lm2
  os\thread\cute_sync\cute_semaphore_create(input_initial_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-600) · [cute_sync.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-744) · [cute_sync.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-928) · [cute_sync.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-977)

  Source: [cute_sync.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L123) · [cute_sync.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_152910621df72896).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L11035)

  **Call shape [`cute_semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L11035):**

  ```lm2
  os\thread\cute_sync\cute_semaphore_destroy(input_semaphore)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-633) · [cute_sync.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-787) · [cute_sync.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-959) · [cute_sync.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1043)

  Source: [cute_sync.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_68cf45f9d492a2f7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L11009)

  Automically increments the semaphore's value and then wakes a sleeping thread. Returns 1 on success, zero otherwise.

  **Call shape [`cute_semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L11009):**

  ```lm2
  os\thread\cute_sync\cute_semaphore_post(input_semaphore)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-608) · [cute_sync.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-752) · [cute_sync.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-937) · [cute_sync.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-990)

  Source: [cute_sync.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L129) · [cute_sync.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_2cbf2cb43b92c277).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_semaphore_try`](../../docs/core_catalog/bindings/os.lm2#L11015)

  Non-blocking version of `cute_semaphore_wait`. Returns 1 on success, zero otherwise.

  **Call shape [`cute_semaphore_try`](../../docs/core_catalog/bindings/os.lm2#L11015):**

  ```lm2
  os\thread\cute_sync\cute_semaphore_try(input_semaphore)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-615) · [cute_sync.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-772) · [cute_sync.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-942) · [cute_sync.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1002)

  Source: [cute_sync.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L135) · [cute_sync.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_324231e1dc372afe).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_semaphore_value`](../../docs/core_catalog/bindings/os.lm2#L11020)

  **Call shape [`cute_semaphore_value`](../../docs/core_catalog/bindings/os.lm2#L11020):**

  ```lm2
  os\thread\cute_sync\cute_semaphore_value(input_semaphore)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-628) · [cute_sync.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-782) · [cute_sync.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-952) · [cute_sync.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1033)

  Source: [cute_sync.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_03970cc22bab7d03).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L11027)

  Suspends the calling thread's execution unless the semaphore's value is positive. Will decrement the value atomically afterwards. Returns 1 on success, zero otherwise.

  **Call shape [`cute_semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L11027):**

  ```lm2
  os\thread\cute_sync\cute_semaphore_wait(input_semaphore)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-621) · [cute_sync.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-777) · [cute_sync.h:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-947) · [cute_sync.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1015)

  Source: [cute_sync.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L141) · [cute_sync.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_f3cbf45c69d469f5).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L11730)

  **Call shape [`gb_semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L11730):**

  ```lm2
  os\thread\gb\semaphore_destroy(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4592) · [gb.h:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4598) · [gb.h:4604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4604)

  Source: [gb.h:931](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L931)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_6e4bce6607e93e86).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_semaphore_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L931)

- [`os\thread\semaphore_init`](../../docs/core_catalog/bindings/os.lm2#L11735)

  **Call shape [`gb_semaphore_init`](../../docs/core_catalog/bindings/os.lm2#L11735):**

  ```lm2
  os\thread\gb\semaphore_init(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4591) · [gb.h:4597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4597) · [gb.h:4603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4603)

  Source: [gb.h:930](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L930)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_37afd6d717e2731f).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_semaphore_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L930)

- [`os\thread\semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L11545)

  **Call shape [`gb_semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L11545):**

  ```lm2
  os\thread\gb\semaphore_post(input_s input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4593) · [gb.h:4599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4599) · [gb.h:4605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4605)

  Source: [gb.h:932](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L932)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_dfc83f70788bb116).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_semaphore_post](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L932)

- [`os\thread\semaphore_release`](../../docs/core_catalog/bindings/os.lm2#L11740)

  **Call shape [`gb_semaphore_release`](../../docs/core_catalog/bindings/os.lm2#L11740):**

  ```lm2
  os\thread\gb\semaphore_release(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4588)

  Source: [gb.h:933](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L933)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8dd71df9615edfa2).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_semaphore_release](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L933)

- [`os\thread\semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L11745)

  **Call shape [`gb_semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L11745):**

  ```lm2
  os\thread\gb\semaphore_wait(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4594) · [gb.h:4600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4600) · [gb.h:4606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4606)

  Source: [gb.h:934](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L934)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_06de2943195fe284).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_semaphore_wait](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L934)

- [`os\thread\CreateSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12167)

  Create a semaphore.

  **Result:** a new semaphore or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12167):**

  ```lm2
  os\thread\sdl\CreateSemaphore(input_initial_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [generic/SDL_syssem.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-29) · [generic/SDL_syssem.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-64) · [n3ds/SDL_syssem.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_syssem.c&lang=en#line-34) · [ps2/SDL_syssem.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_syssem.c&lang=en#line-39) · [psp/SDL_syssem.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_syssem.c&lang=en#line-39) · [pthread/SDL_syssem.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syssem.c&lang=en#line-48) · [vita/SDL_syssem.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_syssem.c&lang=en#line-40) · [windows/SDL_syssem.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syssem.c&lang=en#line-300)

  Source: [SDL_mutex.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L686) · [SDL_mutex.h:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L710)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70673d9b11c5de0b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateSemaphore](https://wiki.libsdl.org/SDL3/SDL_CreateSemaphore) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\DestroySemaphore`](../../docs/core_catalog/bindings/os.lm2#L12770)

  Destroy a semaphore.

  **Call shape [`SDL_DestroySemaphore`](../../docs/core_catalog/bindings/os.lm2#L12770):**

  ```lm2
  os\thread\sdl\DestroySemaphore(input_sem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [generic/SDL_syssem.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-35) · [generic/SDL_syssem.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-88) · [n3ds/SDL_syssem.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_syssem.c&lang=en#line-56) · [ps2/SDL_syssem.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_syssem.c&lang=en#line-63) · [psp/SDL_syssem.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_syssem.c&lang=en#line-58) · [pthread/SDL_syssem.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syssem.c&lang=en#line-61) · [vita/SDL_syssem.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_syssem.c&lang=en#line-59) · [windows/SDL_syssem.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syssem.c&lang=en#line-331)

  Source: [SDL_mutex.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L712) · [SDL_mutex.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L726)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_907a6d8ed3685f7d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroySemaphore](https://wiki.libsdl.org/SDL3/SDL_DestroySemaphore) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\GetSemaphoreValue`](../../docs/core_catalog/bindings/os.lm2#L12750)

  Get the current value of a semaphore.

  **Result:** the current value of the semaphore.

  **Call shape [`SDL_GetSemaphoreValue`](../../docs/core_catalog/bindings/os.lm2#L12750):**

  ```lm2
  os\thread\sdl\GetSemaphoreValue(input_sem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [generic/SDL_syssem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-44) · [generic/SDL_syssem.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-156) · [n3ds/SDL_syssem.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_syssem.c&lang=en#line-95) · [ps2/SDL_syssem.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_syssem.c&lang=en#line-99) · [psp/SDL_syssem.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_syssem.c&lang=en#line-96) · [pthread/SDL_syssem.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syssem.c&lang=en#line-141) · [vita/SDL_syssem.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_syssem.c&lang=en#line-97) · [windows/SDL_syssem.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syssem.c&lang=en#line-341)

  Source: [SDL_syssem.c:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/thread/ps2/SDL_syssem.c#L98) · [SDL_mutex.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L808)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5b02904cbe3ee3f).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSemaphoreValue](https://wiki.libsdl.org/SDL3/SDL_GetSemaphoreValue) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\SignalSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12776)

  Atomically increment a semaphore's value and wake waiting threads.

  **Call shape [`SDL_SignalSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12776):**

  ```lm2
  os\thread\sdl\SignalSemaphore(input_sem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [generic/SDL_syssem.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-49) · [generic/SDL_syssem.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-169) · [n3ds/SDL_syssem.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_syssem.c&lang=en#line-103) · [ps2/SDL_syssem.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_syssem.c&lang=en#line-113) · [psp/SDL_syssem.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_syssem.c&lang=en#line-110) · [pthread/SDL_syssem.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syssem.c&lang=en#line-156) · [vita/SDL_syssem.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_syssem.c&lang=en#line-113) · [windows/SDL_syssem.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syssem.c&lang=en#line-346)

  Source: [SDL_mutex.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L793) · [SDL_mutex.h:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L806)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5a48287c1db4b1e).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SignalSemaphore](https://wiki.libsdl.org/SDL3/SDL_SignalSemaphore) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\TryWaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12761)

  See if a semaphore has a positive value and decrement it if it does.

  **Result:** true if the wait succeeds, false if the wait would block.

  **Call shape [`SDL_TryWaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12761):**

  ```lm2
  os\thread\sdl\TryWaitSemaphore(input_sem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-522)

  Source: [SDL_mutex.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L750) · [SDL_mutex.h:769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L769)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cfdb17f4d01142f).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_TryWaitSemaphore](https://wiki.libsdl.org/SDL3/SDL_TryWaitSemaphore) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\WaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12782)

  Wait until a semaphore has a positive value and then decrements it.

  **Call shape [`SDL_WaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12782):**

  ```lm2
  os\thread\sdl\WaitSemaphore(input_sem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-517)

  Source: [SDL_mutex.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L728) · [SDL_mutex.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L748)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22468c98da2017cd).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WaitSemaphore](https://wiki.libsdl.org/SDL3/SDL_WaitSemaphore) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\WaitSemaphoreTimeout`](../../docs/core_catalog/bindings/os.lm2#L12421)

  Wait until a semaphore has a positive value and then decrements it.

  **Result:** true if the wait succeeds or false if the wait times out.

  **Call shape [`SDL_WaitSemaphoreTimeout`](../../docs/core_catalog/bindings/os.lm2#L12421):**

  ```lm2
  os\thread\sdl\WaitSemaphoreTimeout(input_sem input_timeoutMS)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-527)

  Source: [SDL_mutex.h:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L771) · [SDL_mutex.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L791)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_769c7b1d50571927).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WaitSemaphoreTimeout](https://wiki.libsdl.org/SDL3/SDL_WaitSemaphoreTimeout) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Condition variables

Waiting is associated with a mutex and a predicate; signaling wakes waiting threads.

| Arguments | Purpose and use |
| --- | --- |
| `cond`, `cv`, `mutex`, `mtx` | A condition is associated with state protected by a mutex. Wait is called with the mutex locked, releases it while waiting and reacquires it before returning. |
| `timeout`, `timeoutMS`, `ts`, `pool` | APR timeout is relative microseconds; SDL timeoutMS is milliseconds (-1 for unlimited); cnd_timedwait ts is an absolute UTC deadline. A pool owns the APR condition. |

- [`os\thread\thread_cond_broadcast`](../../docs/core_catalog/bindings/os.lm2#L9860)

  Signals all threads blocking on the given condition variable. Each thread that was signaled is then scheduled to wake up and acquire the associated mutex. This will happen in a serialized manner. If no threads are waiting on the condition variable, nothing happens.

  **Call shape [`apr_thread_cond_broadcast`](../../docs/core_catalog/bindings/os.lm2#L9860):**

  ```lm2
  os\thread\apr\thread_cond_broadcast(input_cond)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_cond.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=en#line-159) · [netware/thread_cond.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=en#line-94) · [os2/thread_cond.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=en#line-164) · [unix/thread_cond.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=en#line-125) · [win32/thread_cond.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=en#line-169)

  Source: [apr_thread_cond.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L110) · [apr_thread_cond.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4a4f0d687a25bb69).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_cond_create`](../../docs/core_catalog/bindings/os.lm2#L9376)

  Create and initialize a condition variable that can be used to signal and schedule threads in a single process.

  **Call shape [`apr_thread_cond_create`](../../docs/core_catalog/bindings/os.lm2#L9376):**

  ```lm2
  os\thread\apr\thread_cond_create(input_cond input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_cond.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=en#line-49) · [netware/thread_cond.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=en#line-35) · [os2/thread_cond.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=en#line-47) · [unix/thread_cond.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=en#line-38) · [win32/thread_cond.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=en#line-35)

  Source: [apr_thread_cond.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L52) · [apr_thread_cond.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_658f656c34840ce4).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_cond_destroy`](../../docs/core_catalog/bindings/os.lm2#L9866)

  Destroy the condition variable and free the associated memory.

  **Call shape [`apr_thread_cond_destroy`](../../docs/core_catalog/bindings/os.lm2#L9866):**

  ```lm2
  os\thread\apr\thread_cond_destroy(input_cond)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_cond.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=en#line-175) · [netware/thread_cond.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=en#line-100) · [os2/thread_cond.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=en#line-187) · [unix/thread_cond.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=en#line-138) · [win32/thread_cond.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=en#line-59)

  Source: [apr_thread_cond.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L119) · [apr_thread_cond.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9ad0c362b679e0a7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_cond_signal`](../../docs/core_catalog/bindings/os.lm2#L9874)

  Signals a single thread, if one exists, that is blocking on the given condition variable. That thread is then scheduled to wake up and acquire the associated mutex. Although it is not required, if predictable scheduling is desired, that mutex must be locked while calling this function. If no threads are waiting on the condition variable, nothing happens.

  **Call shape [`apr_thread_cond_signal`](../../docs/core_catalog/bindings/os.lm2#L9874):**

  ```lm2
  os\thread\apr\thread_cond_signal(input_cond)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_cond.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=en#line-143) · [netware/thread_cond.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=en#line-88) · [os2/thread_cond.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=en#line-141) · [unix/thread_cond.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=en#line-112) · [win32/thread_cond.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=en#line-150)

  Source: [apr_thread_cond.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L100) · [apr_thread_cond.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5a0176a86e5dc358).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_cond_timedwait`](../../docs/core_catalog/bindings/os.lm2#L9149)

  Put the active calling thread to sleep until signaled to wake up or the timeout is reached. Each condition variable must be associated with a mutex, and that mutex must be locked before calling this function, or the behavior will be undefined. As the calling thread is put to sleep, the given mutex will be simultaneously released; and as this thread wakes up the lock is again simultaneously acquired.

  **Call shape [`apr_thread_cond_timedwait`](../../docs/core_catalog/bindings/os.lm2#L9149):**

  ```lm2
  os\thread\apr\thread_cond_timedwait(input_cond input_mutex input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_cond.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=en#line-136) · [netware/thread_cond.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=en#line-67) · [os2/thread_cond.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=en#line-130) · [unix/thread_cond.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=en#line-77) · [win32/thread_cond.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=en#line-143)

  Source: [apr_thread_cond.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L80) · [apr_thread_cond.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8dee70d327cfd42e).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\thread_cond_wait`](../../docs/core_catalog/bindings/os.lm2#L9129)

  Put the active calling thread to sleep until signaled to wake up. Each condition variable must be associated with a mutex, and that mutex must be locked before calling this function, or the behavior will be undefined. As the calling thread is put to sleep, the given mutex will be simultaneously released; and as this thread wakes up the lock is again simultaneously acquired. Spurious wakeups may occur. Before and after every call to wait on a condition variable, the caller should test whether the condition is already met.

  **Call shape [`apr_thread_cond_wait`](../../docs/core_catalog/bindings/os.lm2#L9129):**

  ```lm2
  os\thread\apr\thread_cond_wait(input_cond input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/thread_cond.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=en#line-130) · [netware/thread_cond.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=en#line-59) · [os2/thread_cond.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=en#line-122) · [unix/thread_cond.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=en#line-63) · [win32/thread_cond.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=en#line-137)

  Source: [apr_thread_cond.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L62) · [apr_thread_cond.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bf894035f4d34ff3).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\cnd_broadcast`](../../docs/core_catalog/bindings/os.lm2#L13214)

  Broadcast a condition variable. Unblocks all of the threads that are blocked on the given condition variable at the time of the call. If no threads are blocked on the condition variable at the time of the call, the function does nothing and return success.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`cnd_broadcast`](../../docs/core_catalog/bindings/os.lm2#L13214):**

  ```lm2
  os\thread\tinycthread\cnd_broadcast(input_cond)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-205)

  Source: [tinycthread.h:271](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L271) · [tinycthread.h:279](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_29328a620c741055).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: cnd_broadcast](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L279)

- [`os\thread\cnd_destroy`](../../docs/core_catalog/bindings/os.lm2#L13239)

  Release any resources used by the given condition variable.

  **Call shape [`cnd_destroy`](../../docs/core_catalog/bindings/os.lm2#L13239):**

  ```lm2
  os\thread\tinycthread\cnd_destroy(input_cond)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-163)

  Source: [tinycthread.h:256](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L256) · [tinycthread.h:259](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_d840eefd9d5ec224).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: cnd_destroy](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L259)

- [`os\thread\cnd_init`](../../docs/core_catalog/bindings/os.lm2#L13221)

  Create a condition variable object.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`cnd_init`](../../docs/core_catalog/bindings/os.lm2#L13221):**

  ```lm2
  os\thread\tinycthread\cnd_init(input_cond)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-134)

  Source: [tinycthread.h:249](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L249) · [tinycthread.h:254](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_2276719ae21a476a).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: cnd_init](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L254)

- [`os\thread\cnd_signal`](../../docs/core_catalog/bindings/os.lm2#L13230)

  Signal a condition variable. Unblocks one of the threads that are blocked on the given condition variable at the time of the call. If no threads are blocked on the condition variable at the time of the call, the function does nothing and return success.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`cnd_signal`](../../docs/core_catalog/bindings/os.lm2#L13230):**

  ```lm2
  os\thread\tinycthread\cnd_signal(input_cond)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-180)

  Source: [tinycthread.h:261](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L261) · [tinycthread.h:269](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_f98b5b27791c87b1).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: cnd_signal](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L269)

- [`os\thread\cnd_timedwait`](../../docs/core_catalog/bindings/os.lm2#L13064)

  Wait for a condition variable to become signaled. The function atomically unlocks the given mutex and endeavors to block until the given condition variable is signaled by a call to cnd_signal or to cnd_broadcast, or until after the specified time. When the calling thread becomes unblocked it locks the mutex before it returns. thrd_error if the request could not be honored.

  **Result:** `thrd_success` upon success, or `thrd_timeout` if the time
  specified in the call was reached without acquiring the requested resource, or

  **Call shape [`cnd_timedwait`](../../docs/core_catalog/bindings/os.lm2#L13064):**

  ```lm2
  os\thread\tinycthread\cnd_timedwait(input_cond input_mtx input_ts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-288)

  Source: [tinycthread.h:293](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L293) · [tinycthread.h:305](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_6cd86149e05ecfa6).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: cnd_timedwait](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L305)

- [`os\thread\cnd_wait`](../../docs/core_catalog/bindings/os.lm2#L13045)

  Wait for a condition variable to become signaled. The function atomically unlocks the given mutex and endeavors to block until the given condition variable is signaled by a call to cnd_signal or to cnd_broadcast. When the calling thread becomes unblocked it locks the mutex before it returns.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`cnd_wait`](../../docs/core_catalog/bindings/os.lm2#L13045):**

  ```lm2
  os\thread\tinycthread\cnd_wait(input_cond input_mtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tinycthread.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-279)

  Source: [tinycthread.h:281](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L281) · [tinycthread.h:291](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_7940997da910fc59).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: cnd_wait](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L291)

- [`os\thread\BroadcastCondition`](../../docs/core_catalog/bindings/os.lm2#L12589)

  Restart all threads that are waiting on the condition variable.

  **Call shape [`SDL_BroadcastCondition`](../../docs/core_catalog/bindings/os.lm2#L12589):**

  ```lm2
  os\thread\sdl\BroadcastCondition(input_cond)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [SDL_syscond.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=en#line-88) · [SDL_syscond_cv.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syscond_cv.c&lang=en#line-210)

  Source: [SDL_syscond.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/thread/pthread/SDL_syscond.c#L87) · [SDL_mutex.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L889)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51d43ee2819bc7ea).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_BroadcastCondition](https://wiki.libsdl.org/SDL3/SDL_BroadcastCondition) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\CreateCondition`](../../docs/core_catalog/bindings/os.lm2#L12503)

  Create a condition variable.

  **Result:** a new condition variable or NULL on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_CreateCondition`](../../docs/core_catalog/bindings/os.lm2#L12503):**

  ```lm2
  os\thread\sdl\CreateCondition()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [SDL_syscond.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=en#line-43) · [SDL_syscond_cv.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syscond_cv.c&lang=en#line-157)

  Source: [SDL_syscond.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/thread/pthread/SDL_syscond.c#L42) · [SDL_mutex.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90b9fa30a63ee1ff).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateCondition](https://wiki.libsdl.org/SDL3/SDL_CreateCondition) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\DestroyCondition`](../../docs/core_catalog/bindings/os.lm2#L12595)

  Destroy a condition variable.

  **Call shape [`SDL_DestroyCondition`](../../docs/core_catalog/bindings/os.lm2#L12595):**

  ```lm2
  os\thread\sdl\DestroyCondition(input_cond)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [SDL_syscond.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=en#line-69) · [SDL_syscond_cv.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syscond_cv.c&lang=en#line-194)

  Source: [SDL_syscond.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/thread/pthread/SDL_syscond.c#L68) · [SDL_mutex.h:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L861)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c9d9f8443a7194c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyCondition](https://wiki.libsdl.org/SDL3/SDL_DestroyCondition) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\SignalCondition`](../../docs/core_catalog/bindings/os.lm2#L12601)

  Restart one of the threads that are waiting on the condition variable.

  **Call shape [`SDL_SignalCondition`](../../docs/core_catalog/bindings/os.lm2#L12601):**

  ```lm2
  os\thread\sdl\SignalCondition(input_cond)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [SDL_syscond.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=en#line-78) · [SDL_syscond_cv.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syscond_cv.c&lang=en#line-201)

  Source: [SDL_syscond.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/thread/pthread/SDL_syscond.c#L77) · [SDL_mutex.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L874)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_290864872afa3197).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SignalCondition](https://wiki.libsdl.org/SDL3/SDL_SignalCondition) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\WaitCondition`](../../docs/core_catalog/bindings/os.lm2#L12331)

  Wait until a condition variable is signaled.

  **Call shape [`SDL_WaitCondition`](../../docs/core_catalog/bindings/os.lm2#L12331):**

  ```lm2
  os\thread\sdl\WaitCondition(input_cond input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-539)

  Source: [SDL_mutex.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L904) · [SDL_mutex.h:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L930)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2445621af938320e).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WaitCondition](https://wiki.libsdl.org/SDL3/SDL_WaitCondition) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\WaitConditionTimeout`](../../docs/core_catalog/bindings/os.lm2#L12347)

  Wait until a condition variable is signaled or a certain time has passed.

  **Result:** true if the condition variable is signaled, false if the condition
  is not signaled in the allotted time.

  **Call shape [`SDL_WaitConditionTimeout`](../../docs/core_catalog/bindings/os.lm2#L12347):**

  ```lm2
  os\thread\sdl\WaitConditionTimeout(input_cond input_mutex input_timeoutMS)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_thread.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-544)

  Source: [SDL_mutex.h:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L932) · [SDL_mutex.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L960)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f804628e2256a20).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WaitConditionTimeout](https://wiki.libsdl.org/SDL3/SDL_WaitConditionTimeout) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\cute_cv_wait`](../../docs/core_catalog/bindings/os.lm2#L10851)

  Places a thread to wait on the condition variable. Returns 1 on success, zero otherwise.

  **Call shape [`cute_cv_wait`](../../docs/core_catalog/bindings/os.lm2#L10851):**

  ```lm2
  os\thread\cute_sync\cute_cv_wait(input_cv input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-588) · [cute_sync.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-733) · [cute_sync.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-916)

  Source: [cute_sync.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L116) · [cute_sync.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_56735de19e06366b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_cv_create`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_4db5a852c15c5a59)

  Constructs a condition variable, used to sleep or wake threads.

  **Call form `cute_cv_create`:** C99 f() does not establish the argument contract

  **Implementation in header — source variants:** [cute_sync.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-567) · [cute_sync.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-713) · [cute_sync.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-896)

  Source: [cute_sync.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L99) · [cute_sync.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_4db5a852c15c5a59).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_cv_destroy`](../../docs/core_catalog/bindings/os.lm2#L10932)

  **Call shape [`cute_cv_destroy`](../../docs/core_catalog/bindings/os.lm2#L10932):**

  ```lm2
  os\thread\cute_sync\cute_cv_destroy(input_cv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-595) · [cute_sync.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-738) · [cute_sync.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-921)

  Source: [cute_sync.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_463fce82a5ff5123).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_cv_wake_all`](../../docs/core_catalog/bindings/os.lm2#L10917)

  Signals all sleeping threads to wake that are waiting on the condition variable. Returns 1 on success, zero otherwise.

  **Call shape [`cute_cv_wake_all`](../../docs/core_catalog/bindings/os.lm2#L10917):**

  ```lm2
  os\thread\cute_sync\cute_cv_wake_all(input_cv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-574) · [cute_sync.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-721) · [cute_sync.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-904)

  Source: [cute_sync.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L104) · [cute_sync.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_bb4c907529177bf3).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_cv_wake_one`](../../docs/core_catalog/bindings/os.lm2#L10924)

  Signals a single thread to wake that are waiting on the condition variable. Returns 1 on success, zero otherwise.

  **Call shape [`cute_cv_wake_one`](../../docs/core_catalog/bindings/os.lm2#L10924):**

  ```lm2
  os\thread\cute_sync\cute_cv_wake_one(input_cv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-581) · [cute_sync.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-727) · [cute_sync.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-910)

  Source: [cute_sync.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L110) · [cute_sync.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_8e73aebd5dcff0d1).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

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

- [`os\thread\AddAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12251)

  Add to an atomic variable.

  **Result:** the previous value of the atomic variable.

  **Call shape [`SDL_AddAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12251):**

  ```lm2
  os\thread\sdl\AddAtomicInt(input_a input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_atomic.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-254)

  Source: [SDL_atomic.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L464) · [SDL_atomic.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb97dedcb980c32f).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AddAtomicInt](https://wiki.libsdl.org/SDL3/SDL_AddAtomicInt) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\AddAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12319)

  Add to an atomic variable.

  **Result:** the previous value of the atomic variable.

  **Call shape [`SDL_AddAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12319):**

  ```lm2
  os\thread\sdl\AddAtomicU32(input_a input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_atomic.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-275)

  Source: [SDL_atomic.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L609) · [SDL_atomic.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L625)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56490eb1c5919abd).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AddAtomicU32](https://wiki.libsdl.org/SDL3/SDL_AddAtomicU32) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\CompareAndSwapAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12275)

  Set an atomic variable to a new value if it is currently an old value.

  **Result:** true if the atomic variable was set, false otherwise.

  **Call shape [`SDL_CompareAndSwapAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12275):**

  ```lm2
  os\thread\sdl\CompareAndSwapAtomicInt(input_a input_oldval input_newval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_atomic.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-94)

  Source: [SDL_atomic.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L407) · [SDL_atomic.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L425)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38e33d8ac808dfd2).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CompareAndSwapAtomicInt](https://wiki.libsdl.org/SDL3/SDL_CompareAndSwapAtomicInt) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\CompareAndSwapAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12482)

  Set a pointer to a new value if it is currently an old value.

  **Result:** true if the pointer was set, false otherwise.

  **Call shape [`SDL_CompareAndSwapAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12482):**

  ```lm2
  os\thread\sdl\CompareAndSwapAtomicPointer(input_a input_oldval input_newval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_atomic.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-150)

  Source: [SDL_atomic.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L627) · [SDL_atomic.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L646)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92aa93bb85b8e233).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CompareAndSwapAtomicPointer](https://wiki.libsdl.org/SDL3/SDL_CompareAndSwapAtomicPointer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\CompareAndSwapAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12305)

  Set an atomic variable to a new value if it is currently an old value.

  **Result:** true if the atomic variable was set, false otherwise.

  **Call shape [`SDL_CompareAndSwapAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12305):**

  ```lm2
  os\thread\sdl\CompareAndSwapAtomicU32(input_a input_oldval input_newval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_atomic.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-122)

  Source: [SDL_atomic.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L552) · [SDL_atomic.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42542b04429833fc).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CompareAndSwapAtomicU32](https://wiki.libsdl.org/SDL3/SDL_CompareAndSwapAtomicU32) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\GetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12567)

  Get the value of an atomic variable.

  **Result:** the current value of an atomic variable.

  **Call shape [`SDL_GetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12567):**

  ```lm2
  os\thread\sdl\GetAtomicInt(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_atomic.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-296)

  Source: [SDL_atomic.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L447) · [SDL_atomic.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L462)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b5ec763bd89dae5b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAtomicInt](https://wiki.libsdl.org/SDL3/SDL_GetAtomicInt) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\GetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12878)

  Get the value of a pointer atomically.

  **Result:** the current value of a pointer.

  **Call shape [`SDL_GetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12878):**

  ```lm2
  os\thread\sdl\GetAtomicPointer(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_atomic.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-353)

  Source: [SDL_atomic.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L667) · [SDL_atomic.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L683)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bdff7beb77e687bf).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAtomicPointer](https://wiki.libsdl.org/SDL3/SDL_GetAtomicPointer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\GetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12579)

  Get the value of an atomic variable.

  **Result:** the current value of an atomic variable.

  **Call shape [`SDL_GetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12579):**

  ```lm2
  os\thread\sdl\GetAtomicU32(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_atomic.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-324)

  Source: [SDL_atomic.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L592) · [SDL_atomic.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L607)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c33266f88aa19205).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAtomicU32](https://wiki.libsdl.org/SDL3/SDL_GetAtomicU32) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\SetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12259)

  Set an atomic variable to a value.

  **Result:** the previous value of the atomic variable.

  **Call shape [`SDL_SetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12259):**

  ```lm2
  os\thread\sdl\SetAtomicInt(input_a input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_atomic.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-178)

  Source: [SDL_atomic.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L427) · [SDL_atomic.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L445)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_561dae3913b891a4).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetAtomicInt](https://wiki.libsdl.org/SDL3/SDL_SetAtomicInt) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\SetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12466)

  Set a pointer to a value atomically.

  **Result:** the previous value of the pointer.

  **Call shape [`SDL_SetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12466):**

  ```lm2
  os\thread\sdl\SetAtomicPointer(input_a input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_atomic.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-230)

  Source: [SDL_atomic.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L648) · [SDL_atomic.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L665)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a28119b5d0cc3af).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetAtomicPointer](https://wiki.libsdl.org/SDL3/SDL_SetAtomicPointer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\SetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12289)

  Set an atomic variable to a value.

  **Result:** the previous value of the atomic variable.

  **Call shape [`SDL_SetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12289):**

  ```lm2
  os\thread\sdl\SetAtomicU32(input_a input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_atomic.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-204)

  Source: [SDL_atomic.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L572) · [SDL_atomic.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L590)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5a52a5bf9d4c404).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetAtomicU32](https://wiki.libsdl.org/SDL3/SDL_SetAtomicU32) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\atomic_add32`](../../docs/core_catalog/bindings/os.lm2#L9532)

  atomically add 'val' to an apr_uint32_t

  **Result:** old value pointed to by mem

  **Call shape [`apr_atomic_add32`](../../docs/core_catalog/bindings/os.lm2#L9532):**

  ```lm2
  os\thread\apr\atomic_add32(input_mem input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/apr_atomic.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-30) · [atomic.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-30) · [builtins.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-62) · [ia32.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-40) · [mutex.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-111) · [ppc.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-59) · [s390.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-56) · [solaris.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-42) · [win32/apr_atomic.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-24)

  Source: [apr_atomic.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L68) · [apr_atomic.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_77f1eca4c5ef643e).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_add64`](../../docs/core_catalog/bindings/os.lm2#L9588)

  atomically add 'val' to an apr_uint64_t

  **Result:** old value pointed to by mem

  **Call shape [`apr_atomic_add64`](../../docs/core_catalog/bindings/os.lm2#L9588):**

  ```lm2
  os\thread\apr\atomic_add64(input_mem input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [builtins64.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-53) · [mutex64.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-118) · [apr_atomic64.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-26)

  Source: [apr_atomic.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L135) · [apr_atomic.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3b69c55fe7ebdd1a).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_cas32`](../../docs/core_catalog/bindings/os.lm2#L9574)

  compare an apr_uint32_t's value with 'cmp'. If they are the same swap the value with 'with'

  **Result:** the old value of *mem

  **Call shape [`apr_atomic_cas32`](../../docs/core_catalog/bindings/os.lm2#L9574):**

  ```lm2
  os\thread\apr\atomic_cas32(input_mem input_with input_cmp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/apr_atomic.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-55) · [atomic.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-78) · [builtins.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-98) · [ia32.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-74) · [mutex.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-149) · [ppc.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-134) · [s390.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-92) · [solaris.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-62) · [win32/apr_atomic.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-80)

  Source: [apr_atomic.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L97) · [apr_atomic.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_12665e4fc12cd068).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_cas64`](../../docs/core_catalog/bindings/os.lm2#L9630)

  compare an apr_uint64_t's value with 'cmp'. If they are the same swap the value with 'with'

  **Result:** the old value of *mem

  **Call shape [`apr_atomic_cas64`](../../docs/core_catalog/bindings/os.lm2#L9630):**

  ```lm2
  os\thread\apr\atomic_cas64(input_mem input_with input_cmp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [builtins64.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-89) · [mutex64.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-156) · [apr_atomic64.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-73)

  Source: [apr_atomic.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L164) · [apr_atomic.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c1c7ee2bd6f657a8).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_casptr`](../../docs/core_catalog/bindings/os.lm2#L9660)

  compare the pointer's value with cmp. If they are the same swap the value with 'with'

  **Result:** the old value of the pointer

  **Call shape [`apr_atomic_casptr`](../../docs/core_catalog/bindings/os.lm2#L9660):**

  ```lm2
  os\thread\apr\atomic_casptr(input_mem input_with input_cmp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/apr_atomic.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-70) · [atomic.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-88) · [atomic.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-98) · [builtins.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-119) · [ia32.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-96) · [mutex.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-178) · [ppc.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-174) · [s390.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-117) · [solaris.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-73) · [win32/apr_atomic.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-90)

  Source: [apr_atomic.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L183) · [apr_atomic.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_87f87f4135af563a).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_dec32`](../../docs/core_catalog/bindings/os.lm2#L10020)

  atomically decrement an apr_uint32_t by 1

  **Result:** zero if the value becomes zero on decrement, otherwise non-zero

  **Call shape [`apr_atomic_dec32`](../../docs/core_catalog/bindings/os.lm2#L10020):**

  ```lm2
  os\thread\apr\atomic_dec32(input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/apr_atomic.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-65) · [atomic.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-56) · [builtins.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-89) · [ia32.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-62) · [mutex.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-136) · [ppc.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-115) · [s390.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-87) · [solaris.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-57) · [win32/apr_atomic.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-57)

  Source: [apr_atomic.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L90) · [apr_atomic.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_20ae26dad1f950e0).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_dec64`](../../docs/core_catalog/bindings/os.lm2#L10049)

  atomically decrement an apr_uint64_t by 1

  **Result:** zero if the value becomes zero on decrement, otherwise non-zero

  **Call shape [`apr_atomic_dec64`](../../docs/core_catalog/bindings/os.lm2#L10049):**

  ```lm2
  os\thread\apr\atomic_dec64(input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [builtins64.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-80) · [mutex64.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-143) · [apr_atomic64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-42)

  Source: [apr_atomic.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L157) · [apr_atomic.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cb0cbd1745c47af9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_inc32`](../../docs/core_catalog/bindings/os.lm2#L10003)

  atomically increment an apr_uint32_t by 1

  **Result:** old value pointed to by mem

  **Call shape [`apr_atomic_inc32`](../../docs/core_catalog/bindings/os.lm2#L10003):**

  ```lm2
  os\thread\apr\atomic_inc32(input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/apr_atomic.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-40) · [atomic.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-51) · [builtins.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-80) · [ia32.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-57) · [mutex.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-131) · [ppc.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-95) · [s390.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-61) · [solaris.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-52) · [win32/apr_atomic.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-47)

  Source: [apr_atomic.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L83) · [apr_atomic.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_87c940f161b9501b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_inc64`](../../docs/core_catalog/bindings/os.lm2#L10032)

  atomically increment an apr_uint64_t by 1

  **Result:** old value pointed to by mem

  **Call shape [`apr_atomic_inc64`](../../docs/core_catalog/bindings/os.lm2#L10032):**

  ```lm2
  os\thread\apr\atomic_inc64(input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [builtins64.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-71) · [mutex64.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-138) · [apr_atomic64.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-36)

  Source: [apr_atomic.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L150) · [apr_atomic.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_62b5b2b442cea557).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_init`](../../docs/core_catalog/bindings/os.lm2#L9779)

  this function is required on some platforms to initialize the atomic operation's internal structures Programs do NOT need to call this directly. APR will call this automatically from apr_initialize().

  **Result:** APR_SUCCESS on successful completion

  **Call shape [`apr_atomic_init`](../../docs/core_catalog/bindings/os.lm2#L9779):**

  ```lm2
  os\thread\apr\atomic_init(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/apr_atomic.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-21) · [atomic.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-21) · [builtins.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-28) · [ia32.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-21) · [mutex.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-54) · [mutex.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-90) · [ppc.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-27) · [s390.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-21) · [solaris.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-23) · [win32/apr_atomic.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-19)

  Source: [apr_atomic.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L38) · [apr_atomic.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2404a740fc7b054d).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_read32`](../../docs/core_catalog/bindings/os.lm2#L10009)

  atomically read an apr_uint32_t from memory

  **Call shape [`apr_atomic_read32`](../../docs/core_catalog/bindings/os.lm2#L10009):**

  ```lm2
  os\thread\apr\atomic_read32(input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/apr_atomic.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-50) · [atomic.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-68) · [builtins.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-37) · [ia32.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-30) · [mutex.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-97) · [ppc.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-36) · [s390.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-30) · [solaris.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-32) · [win32/apr_atomic.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-75)

  Source: [apr_atomic.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L55) · [apr_atomic.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_373b08403921b3b5).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_read64`](../../docs/core_catalog/bindings/os.lm2#L10038)

  atomically read an apr_uint64_t from memory

  **Call shape [`apr_atomic_read64`](../../docs/core_catalog/bindings/os.lm2#L10038):**

  ```lm2
  os\thread\apr\atomic_read64(input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [builtins64.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-28) · [mutex64.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-97) · [apr_atomic64.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-59)

  Source: [apr_atomic.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L122) · [apr_atomic.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_862ad80b30756355).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_set32`](../../docs/core_catalog/bindings/os.lm2#L9551)

  atomically set an apr_uint32_t in memory

  **Call shape [`apr_atomic_set32`](../../docs/core_catalog/bindings/os.lm2#L9551):**

  ```lm2
  os\thread\apr\atomic_set32(input_mem input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/apr_atomic.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-45) · [atomic.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-73) · [builtins.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-49) · [ia32.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-35) · [mutex.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-102) · [ppc.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-50) · [s390.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-35) · [solaris.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-37) · [win32/apr_atomic.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-66)

  Source: [apr_atomic.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L61) · [apr_atomic.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_39316844b3acdee7).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_set64`](../../docs/core_catalog/bindings/os.lm2#L9607)

  atomically set an apr_uint64_t in memory

  **Call shape [`apr_atomic_set64`](../../docs/core_catalog/bindings/os.lm2#L9607):**

  ```lm2
  os\thread\apr\atomic_set64(input_mem input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [builtins64.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-40) · [mutex64.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-109) · [apr_atomic64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-47)

  Source: [apr_atomic.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L128) · [apr_atomic.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0d093b8e71723400).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_sub32`](../../docs/core_catalog/bindings/os.lm2#L9558)

  atomically subtract 'val' from an apr_uint32_t

  **Call shape [`apr_atomic_sub32`](../../docs/core_catalog/bindings/os.lm2#L9558):**

  ```lm2
  os\thread\apr\atomic_sub32(input_mem input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/apr_atomic.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-35) · [atomic.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-41) · [builtins.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-71) · [ia32.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-49) · [mutex.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-124) · [ppc.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-78) · [s390.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-82) · [solaris.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-47) · [win32/apr_atomic.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-38)

  Source: [apr_atomic.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L76) · [apr_atomic.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_00b136861fbc657a).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_sub64`](../../docs/core_catalog/bindings/os.lm2#L9614)

  atomically subtract 'val' from an apr_uint64_t

  **Call shape [`apr_atomic_sub64`](../../docs/core_catalog/bindings/os.lm2#L9614):**

  ```lm2
  os\thread\apr\atomic_sub64(input_mem input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [builtins64.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-62) · [mutex64.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-131) · [apr_atomic64.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-31)

  Source: [apr_atomic.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L143) · [apr_atomic.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_953ee642f88ce588).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_xchg32`](../../docs/core_catalog/bindings/os.lm2#L9540)

  exchange an apr_uint32_t's value with 'val'.

  **Result:** the old value of *mem

  **Call shape [`apr_atomic_xchg32`](../../docs/core_catalog/bindings/os.lm2#L9540):**

  ```lm2
  os\thread\apr\atomic_xchg32(input_mem input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/apr_atomic.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-60) · [atomic.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-111) · [builtins.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-109) · [ia32.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-86) · [mutex.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-165) · [ppc.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-156) · [s390.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-103) · [solaris.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-68) · [win32/apr_atomic.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-99)

  Source: [apr_atomic.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L108) · [apr_atomic.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4b2ccf03812ad8db).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_xchg64`](../../docs/core_catalog/bindings/os.lm2#L9596)

  exchange an apr_uint64_t's value with 'val'.

  **Result:** the old value of *mem

  **Call shape [`apr_atomic_xchg64`](../../docs/core_catalog/bindings/os.lm2#L9596):**

  ```lm2
  os\thread\apr\atomic_xchg64(input_mem input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [builtins64.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-100) · [mutex64.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-172) · [apr_atomic64.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-79)

  Source: [apr_atomic.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L175) · [apr_atomic.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f12c4351973db402).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\atomic_xchgptr`](../../docs/core_catalog/bindings/os.lm2#L9644)

  exchange a pair of pointer values

  **Result:** the old value of the pointer

  **Call shape [`apr_atomic_xchgptr`](../../docs/core_catalog/bindings/os.lm2#L9644):**

  ```lm2
  os\thread\apr\atomic_xchgptr(input_mem input_with)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/apr_atomic.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-75) · [atomic.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-123) · [builtins.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-129) · [ia32.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-114) · [mutex.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-193) · [ppc.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-211) · [s390.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-136) · [solaris.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-78) · [win32/apr_atomic.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-108)

  Source: [apr_atomic.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L193) · [apr_atomic.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0cbd9ff42723f5c9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\cute_atomic_add`](../../docs/core_catalog/bindings/os.lm2#L10811)

  Atomics implementation. Use SDL3's implementation if available, otherwise WIN32 and GCC-like compilers are supported out-of-the-box.

  **Call shape [`cute_atomic_add`](../../docs/core_catalog/bindings/os.lm2#L10811):**

  ```lm2
  os\thread\cute_sync\cute_atomic_add(input_atomic input_addend)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-399) · [cute_sync.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-436) · [cute_sync.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-482)

  Source: [cute_sync.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L395) · [cute_sync.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_3b197b4c8378747a).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_atomic_cas`](../../docs/core_catalog/bindings/os.lm2#L10838)

  Atomically sets `atomic` to `value` if `expected` equals `atomic`. Returns 1 of the value was set, 0 otherwise.

  **Call shape [`cute_atomic_cas`](../../docs/core_catalog/bindings/os.lm2#L10838):**

  ```lm2
  os\thread\cute_sync\cute_atomic_cas(input_atomic input_expected input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-414) · [cute_sync.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-451) · [cute_sync.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-504)

  Source: [cute_sync.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L202) · [cute_sync.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_9b0f17d04a998de7).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_atomic_get`](../../docs/core_catalog/bindings/os.lm2#L10905)

  Atomically fetches the value at `atomic`.

  **Call shape [`cute_atomic_get`](../../docs/core_catalog/bindings/os.lm2#L10905):**

  ```lm2
  os\thread\cute_sync\cute_atomic_get(input_atomic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-409) · [cute_sync.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-446) · [cute_sync.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-499)

  Source: [cute_sync.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L197) · [cute_sync.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_1485a27592554898).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_atomic_ptr_cas`](../../docs/core_catalog/bindings/os.lm2#L10894)

  Atomically sets `atomic` to `value` if `expected` equals `atomic`. Returns 1 of the value was set, 0 otherwise.

  **Call shape [`cute_atomic_ptr_cas`](../../docs/core_catalog/bindings/os.lm2#L10894):**

  ```lm2
  os\thread\cute_sync\cute_atomic_ptr_cas(input_atomic input_expected input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-429) · [cute_sync.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-468) · [cute_sync.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-526)

  Source: [cute_sync.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L218) · [cute_sync.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_9a15bfa1eda3f4fa).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_atomic_ptr_get`](../../docs/core_catalog/bindings/os.lm2#L11102)

  Atomically fetches the value at `atomic`.

  **Call shape [`cute_atomic_ptr_get`](../../docs/core_catalog/bindings/os.lm2#L11102):**

  ```lm2
  os\thread\cute_sync\cute_atomic_ptr_get(input_atomic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-424) · [cute_sync.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-463) · [cute_sync.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-521)

  Source: [cute_sync.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L213) · [cute_sync.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_0e1dd35e3e87f689).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_atomic_ptr_set`](../../docs/core_catalog/bindings/os.lm2#L10879)

  Atomically sets `value` at `atomic` and returns the old value at `atomic`.

  **Call shape [`cute_atomic_ptr_set`](../../docs/core_catalog/bindings/os.lm2#L10879):**

  ```lm2
  os\thread\cute_sync\cute_atomic_ptr_set(input_atomic input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-419) · [cute_sync.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-458) · [cute_sync.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-509)

  Source: [cute_sync.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L208) · [cute_sync.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_0110f724f313e669).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_atomic_set`](../../docs/core_catalog/bindings/os.lm2#L10823)

  Atomically sets `value` at `atomic` and returns the old value at `atomic`.

  **Call shape [`cute_atomic_set`](../../docs/core_catalog/bindings/os.lm2#L10823):**

  ```lm2
  os\thread\cute_sync\cute_atomic_set(input_atomic input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cute_sync.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-404) · [cute_sync.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-441) · [cute_sync.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-487)

  Source: [cute_sync.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L192) · [cute_sync.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_fb5c01c55b8ba325).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\atomic32_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11380)

  **Call shape [`gb_atomic32_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11380):**

  ```lm2
  os\thread\gb\atomic32_compare_exchange(input_a input_expected input_desired)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4093) · [gb.h:4222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4222)

  Source: [gb.h:879](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L879)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f54f4e32384c5fad).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_compare_exchange](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L879)

- [`os\thread\atomic32_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11333)

  **Call shape [`gb_atomic32_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11333):**

  ```lm2
  os\thread\gb\atomic32_exchanged(input_a input_desired)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4096) · [gb.h:4232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4232)

  Source: [gb.h:880](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L880)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e5d351c0454c9e63).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_exchanged](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L880)

- [`os\thread\atomic32_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11344)

  **Call shape [`gb_atomic32_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11344):**

  ```lm2
  os\thread\gb\atomic32_fetch_add(input_a input_operand)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4099) · [gb.h:4243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4243)

  Source: [gb.h:881](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L881)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7f67492a8d992893).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_fetch_add](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L881)

- [`os\thread\atomic32_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11350)

  **Call shape [`gb_atomic32_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11350):**

  ```lm2
  os\thread\gb\atomic32_fetch_and(input_a input_operand)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4102) · [gb.h:4253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4253)

  Source: [gb.h:882](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L882)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_273997d76ed17613).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_fetch_and](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L882)

- [`os\thread\atomic32_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11356)

  **Call shape [`gb_atomic32_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11356):**

  ```lm2
  os\thread\gb\atomic32_fetch_or(input_a input_operand)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4105) · [gb.h:4268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4268)

  Source: [gb.h:883](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L883)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b567a624e913d51d).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_fetch_or](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L883)

- [`os\thread\atomic32_load`](../../docs/core_catalog/bindings/os.lm2#L11614)

  **Call shape [`gb_atomic32_load`](../../docs/core_catalog/bindings/os.lm2#L11614):**

  ```lm2
  os\thread\gb\atomic32_load(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4090) · [gb.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4219)

  Source: [gb.h:877](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L877)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_25b286ffc58179e9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_load](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L877)

- [`os\thread\atomic32_store`](../../docs/core_catalog/bindings/os.lm2#L11366)

  **Call shape [`gb_atomic32_store`](../../docs/core_catalog/bindings/os.lm2#L11366):**

  ```lm2
  os\thread\gb\atomic32_store(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4091) · [gb.h:4220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4220)

  Source: [gb.h:878](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L878)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d4c1c8a57d9282ec).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_store](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L878)

- [`os\thread\atomic32_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11624)

  **Call shape [`gb_atomic32_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11624):**

  ```lm2
  os\thread\gb\atomic32_try_acquire_lock(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4453)

  Source: [gb.h:886](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L886)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8314e52a83f37d04).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_try_acquire_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L886)

- [`os\thread\atomic64_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11451)

  **Call shape [`gb_atomic64_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11451):**

  ```lm2
  os\thread\gb\atomic64_compare_exchange(input_a input_expected input_desired)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4147) · [gb.h:4314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4314)

  Source: [gb.h:891](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9c6312391a5cbaac).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_compare_exchange](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L891)

- [`os\thread\atomic64_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11404)

  **Call shape [`gb_atomic64_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11404):**

  ```lm2
  os\thread\gb\atomic64_exchanged(input_a input_desired)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4151) · [gb.h:4334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4334)

  Source: [gb.h:892](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L892)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9bdbbb1686a1271b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_exchanged](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L892)

- [`os\thread\atomic64_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11415)

  **Call shape [`gb_atomic64_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11415):**

  ```lm2
  os\thread\gb\atomic64_fetch_add(input_a input_operand)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4167) · [gb.h:4354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4354)

  Source: [gb.h:893](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L893)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_15bb78830ccc624b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_fetch_add](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L893)

- [`os\thread\atomic64_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11421)

  **Call shape [`gb_atomic64_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11421):**

  ```lm2
  os\thread\gb\atomic64_fetch_and(input_a input_operand)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4183) · [gb.h:4372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4372)

  Source: [gb.h:894](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L894)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d21104d9bec842c5).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_fetch_and](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L894)

- [`os\thread\atomic64_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11427)

  **Call shape [`gb_atomic64_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11427):**

  ```lm2
  os\thread\gb\atomic64_fetch_or(input_a input_operand)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4199) · [gb.h:4395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4395)

  Source: [gb.h:895](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L895)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_cd623e8bffdeb63b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_fetch_or](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L895)

- [`os\thread\atomic64_load`](../../docs/core_catalog/bindings/os.lm2#L11642)

  **Call shape [`gb_atomic64_load`](../../docs/core_catalog/bindings/os.lm2#L11642):**

  ```lm2
  os\thread\gb\atomic64_load(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4109) · [gb.h:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4284)

  Source: [gb.h:889](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L889)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9056b3ea06998072).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_load](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L889)

- [`os\thread\atomic64_store`](../../docs/core_catalog/bindings/os.lm2#L11437)

  **Call shape [`gb_atomic64_store`](../../docs/core_catalog/bindings/os.lm2#L11437):**

  ```lm2
  os\thread\gb\atomic64_store(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4129) · [gb.h:4300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4300)

  Source: [gb.h:890](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L890)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_5aee15c9092c7c95).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_store](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L890)

- [`os\thread\atomic64_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11652)

  **Call shape [`gb_atomic64_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11652):**

  ```lm2
  os\thread\gb\atomic64_try_acquire_lock(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4461)

  Source: [gb.h:898](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L898)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2898191b2cc70826).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_try_acquire_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L898)

- [`os\thread\atomic_ptr_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11534)

  **Call shape [`gb_atomic_ptr_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11534):**

  ```lm2
  os\thread\gb\atomic_ptr_compare_exchange(input_a input_expected input_desired)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4479) · [gb.h:4512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4512)

  Source: [gb.h:903](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L903)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d78092521ca9d8c8).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_compare_exchange](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L903)

- [`os\thread\atomic_ptr_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11487)

  **Call shape [`gb_atomic_ptr_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11487):**

  ```lm2
  os\thread\gb\atomic_ptr_exchanged(input_a input_desired)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4482) · [gb.h:4515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4515)

  Source: [gb.h:904](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L904)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_48d13eb9b1d236d8).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_exchanged](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L904)

- [`os\thread\atomic_ptr_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11498)

  **Call shape [`gb_atomic_ptr_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11498):**

  ```lm2
  os\thread\gb\atomic_ptr_fetch_add(input_a input_operand)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4485) · [gb.h:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4518)

  Source: [gb.h:905](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L905)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_5df121df5b3b34af).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_fetch_add](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L905)

- [`os\thread\atomic_ptr_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11504)

  **Call shape [`gb_atomic_ptr_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11504):**

  ```lm2
  os\thread\gb\atomic_ptr_fetch_and(input_a input_operand)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4488) · [gb.h:4521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4521)

  Source: [gb.h:906](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L906)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_49f377f870e73f01).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_fetch_and](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L906)

- [`os\thread\atomic_ptr_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11510)

  **Call shape [`gb_atomic_ptr_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11510):**

  ```lm2
  os\thread\gb\atomic_ptr_fetch_or(input_a input_operand)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4491) · [gb.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4524)

  Source: [gb.h:907](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L907)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_954be83385c5ec5e).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_fetch_or](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L907)

- [`os\thread\atomic_ptr_load`](../../docs/core_catalog/bindings/os.lm2#L11670)

  **Call shape [`gb_atomic_ptr_load`](../../docs/core_catalog/bindings/os.lm2#L11670):**

  ```lm2
  os\thread\gb\atomic_ptr_load(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4473) · [gb.h:4506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4506)

  Source: [gb.h:901](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L901)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d5a0368b58d59949).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_load](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L901)

- [`os\thread\atomic_ptr_store`](../../docs/core_catalog/bindings/os.lm2#L11520)

  **Call shape [`gb_atomic_ptr_store`](../../docs/core_catalog/bindings/os.lm2#L11520):**

  ```lm2
  os\thread\gb\atomic_ptr_store(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4476) · [gb.h:4509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4509)

  Source: [gb.h:902](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L902)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_317b9eb67565626b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_store](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L902)

- [`os\thread\atomic_ptr_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11680)

  **Call shape [`gb_atomic_ptr_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11680):**

  ```lm2
  os\thread\gb\atomic_ptr_try_acquire_lock(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:4500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4500) · [gb.h:4533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4533)

  Source: [gb.h:910](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L910)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2855f56f3e3b4fa7).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_try_acquire_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L910)

<a id="example-capi_1485a27592554898"></a>
#### Call template: `os\thread\cute_atomic_get`

Read an isolated native atomic integer initialized to 42.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @os\thread\cute_sync\cute_atomic_int_t: atomic
        return: int
        run:
            return: os\thread\cute_atomic_get(atomic)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `atomic` | A correctly aligned cute_atomic_int_t initialized by cute_atomic_set to 42; no other thread changes it during this test. |

Conditions of this example:

- Use the selected platform atomic implementation; this value test intentionally starts no threads and acquires no locks.

The check expects the native result: `42`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lm2#L60)

Test execution status: `NOT_RUN`.

### Memory and synchronization barriers

Barriers define operation-observation order or coordinate participant progress according to their contract.

There are no explicit arguments. Compiler/acquire/release barriers impose their respective memory-access ordering; CPU pause supplies a wait instruction for a spin loop.

- [`os\thread\CPUPauseInstruction`](../../docs/core_catalog/bindings/os.lm2#L12531)

  **Call shape [`SDL_CPUPauseInstruction`](../../docs/core_catalog/bindings/os.lm2#L12531):**

  ```lm2
  os\thread\sdl\CPUPauseInstruction()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_atomic.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a21640f0170a488d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CPUPauseInstruction](https://wiki.libsdl.org/SDL3/SDL_CPUPauseInstruction) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\CompilerBarrier`](../../docs/core_catalog/bindings/os.lm2#L12543)

  This is correct for all CPUs when using GCC or Solaris Studio 12.1+.

  **Call shape [`SDL_CompilerBarrier`](../../docs/core_catalog/bindings/os.lm2#L12543):**

  ```lm2
  os\thread\sdl\CompilerBarrier()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_atomic.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L166) · [SDL_atomic.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7513c337714ce3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CompilerBarrier](https://wiki.libsdl.org/SDL3/SDL_CompilerBarrier) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\MemoryBarrierAcquireFunction`](../../docs/core_catalog/bindings/os.lm2#L12549)

  Insert a memory acquire barrier (function version).

  **Call shape [`SDL_MemoryBarrierAcquireFunction`](../../docs/core_catalog/bindings/os.lm2#L12549):**

  ```lm2
  os\thread\sdl\MemoryBarrierAcquireFunction()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_atomic.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-387)

  Source: [SDL_atomic.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L197) · [SDL_atomic.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9adfa9dc19610e4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MemoryBarrierAcquireFunction](https://wiki.libsdl.org/SDL3/SDL_MemoryBarrierAcquireFunction) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\MemoryBarrierReleaseFunction`](../../docs/core_catalog/bindings/os.lm2#L12555)

  Insert a memory release barrier (function version).

  **Call shape [`SDL_MemoryBarrierReleaseFunction`](../../docs/core_catalog/bindings/os.lm2#L12555):**

  ```lm2
  os\thread\sdl\MemoryBarrierReleaseFunction()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_atomic.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-382)

  Source: [SDL_atomic.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L177) · [SDL_atomic.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd7683a52daafdda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MemoryBarrierReleaseFunction](https://wiki.libsdl.org/SDL3/SDL_MemoryBarrierReleaseFunction) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-workers"></a>
## Work queues and pools

A queue retains jobs that worker threads fetch and execute.

### Coordinating work phases

A synchronization object tracks participants and completion of the current phase.

`s` is a gbSync coordinating threads reaching a stage; `count` sets the number of participants needed to complete the stage.

- [`os\thread\sync_reach_and_wait`](../../docs/core_catalog/bindings/os.lm2#L11773)

  **Call shape [`gb_sync_reach_and_wait`](../../docs/core_catalog/bindings/os.lm2#L11773):**

  ```lm2
  os\thread\gb\sync_reach_and_wait(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4851)

  Source: [gb.h:1015](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1015)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_10442620d7714b1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sync_reach_and_wait](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1015)

- [`os\thread\sync_destroy`](../../docs/core_catalog/bindings/os.lm2#L11763)

  **Call shape [`gb_sync_destroy`](../../docs/core_catalog/bindings/os.lm2#L11763):**

  ```lm2
  os\thread\gb\sync_destroy(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4811)

  Source: [gb.h:1011](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1011)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8068f30f748b3db7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sync_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1011)

- [`os\thread\sync_init`](../../docs/core_catalog/bindings/os.lm2#L11768)

  **Call shape [`gb_sync_init`](../../docs/core_catalog/bindings/os.lm2#L11768):**

  ```lm2
  os\thread\gb\sync_init(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4804)

  Source: [gb.h:1010](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1010)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_68cfc9028daf6365).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sync_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1010)

- [`os\thread\sync_reach`](../../docs/core_catalog/bindings/os.lm2#L11755)

  **Call shape [`gb_sync_reach`](../../docs/core_catalog/bindings/os.lm2#L11755):**

  ```lm2
  os\thread\gb\sync_reach(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4840)

  Source: [gb.h:1014](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1014)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d2e04f9d115524eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sync_reach](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1014)

- [`os\thread\sync_release`](../../docs/core_catalog/bindings/os.lm2#L11778)

  **Call shape [`gb_sync_release`](../../docs/core_catalog/bindings/os.lm2#L11778):**

  ```lm2
  os\thread\gb\sync_release(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4831)

  Source: [gb.h:1013](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1013)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e4758038f1c0727a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sync_release](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1013)

- [`os\thread\sync_set_target`](../../docs/core_catalog/bindings/os.lm2#L11556)

  **Call shape [`gb_sync_set_target`](../../docs/core_catalog/bindings/os.lm2#L11556):**

  ```lm2
  os\thread\gb\sync_set_target(input_s input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4820)

  Source: [gb.h:1012](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1012)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ce319e7fecf193c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sync_set_target](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1012)

### Work queues

Work is queued and executed by worker threads; completion is coordinated with remaining jobs.

| Arguments | Purpose and use |
| --- | --- |
| `me`, `pool`, `init_threads`, `max_threads`, `thread_count`, `cnt`, `mem_ctx` | The pool selects a work queue; init/max/thread_count specifies worker counts, and an APR pool or mem_ctx owns its storage. |
| `func`, `param`, `priority`, `owner`, `time` | A task is callback func with param; priority selects order, and owner tags tasks for grouped cancellation. APR schedule time is a delay in microseconds. |
| `timeout`, `thd`, `val` | APR `timeout` is idle-thread wait time in microseconds. `thd` selects the thread whose task owner is written through `owner`. `val` is the queued-task threshold for creating another worker. |

- [`os\thread\thread_pool_busy_count`](../../docs/core_catalog/bindings/os.lm2#L10542)

  Get the current number of busy threads

  **Result:** Number of busy threads

  **Call shape [`apr_thread_pool_busy_count`](../../docs/core_catalog/bindings/os.lm2#L10542):**

  ```lm2
  os\thread\apr_util\thread_pool_busy_count(input_me)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-821)

  Source: [apr_thread_pool.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L165) · [apr_thread_pool.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_204596c318ad5316).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_create`](../../docs/core_catalog/bindings/os.lm2#L10521)

  Create a thread pool

  **Result:** APR_SUCCESS if the thread pool was created successfully. Otherwise,
  the error code.

  **Call shape [`apr_thread_pool_create`](../../docs/core_catalog/bindings/os.lm2#L10521):**

  ```lm2
  os\thread\apr_util\thread_pool_create(input_me input_init_threads input_max_threads input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-413)

  Source: [apr_thread_pool.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L66) · [apr_thread_pool.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_bfd9d89b0197d32c).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L10622)

  Destroy the thread pool and stop all the threads

  **Result:** APR_SUCCESS if all threads are stopped.

  **Call shape [`apr_thread_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L10622):**

  ```lm2
  os\thread\apr_util\thread_pool_destroy(input_me)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-453)

  Source: [apr_thread_pool.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L82) · [apr_thread_pool.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_88df12da0f7d12c4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_idle_count`](../../docs/core_catalog/bindings/os.lm2#L10549)

  Get the current number of idle threads

  **Result:** Number of idle threads

  **Call shape [`apr_thread_pool_idle_count`](../../docs/core_catalog/bindings/os.lm2#L10549):**

  ```lm2
  os\thread\apr_util\thread_pool_idle_count(input_me)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-826)

  Source: [apr_thread_pool.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L172) · [apr_thread_pool.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7fdc8f58edf28c2f).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_idle_max_get`](../../docs/core_catalog/bindings/os.lm2#L10556)

  Access function for the maximum number of idle threads

  **Result:** The current maximum number

  **Call shape [`apr_thread_pool_idle_max_get`](../../docs/core_catalog/bindings/os.lm2#L10556):**

  ```lm2
  os\thread\apr_util\thread_pool_idle_max_get(input_me)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-856)

  Source: [apr_thread_pool.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L221) · [apr_thread_pool.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c0124367dbcfa6ba).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_idle_max_set`](../../docs/core_catalog/bindings/os.lm2#L10400)

  Access function for the maximum number of idle threads. Number of current idle threads will be reduced to the new limit.

  **Result:** The number of threads that were stopped.

  **Call shape [`apr_thread_pool_idle_max_set`](../../docs/core_catalog/bindings/os.lm2#L10400):**

  ```lm2
  os\thread\apr_util\thread_pool_idle_max_set(input_me input_cnt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-930)

  Source: [apr_thread_pool.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L179) · [apr_thread_pool.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7dbe38e14bd04a33).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_idle_wait_get`](../../docs/core_catalog/bindings/os.lm2#L10531)

  **Call shape [`apr_thread_pool_idle_wait_get`](../../docs/core_catalog/bindings/os.lm2#L10531):**

  ```lm2
  os\thread\apr_util\thread_pool_idle_wait_get(input_me)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-862)

  Source: [apr_thread_pool.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L258) · [apr_thread_pool.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_711e0dafd1334b8d).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_idle_wait_set`](../../docs/core_catalog/bindings/os.lm2#L10385)

  **Call shape [`apr_thread_pool_idle_wait_set`](../../docs/core_catalog/bindings/os.lm2#L10385):**

  ```lm2
  os\thread\apr_util\thread_pool_idle_wait_set(input_me input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-938)

  Source: [apr_thread_pool.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L248) · [apr_thread_pool.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_63de5dbbfd2ba162).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_push`](../../docs/core_catalog/bindings/os.lm2#L10441)

  Schedule a task to the bottom of the tasks of same priority.

  **Result:** APR_SUCCESS if the task had been scheduled successfully

  **Call shape [`apr_thread_pool_push`](../../docs/core_catalog/bindings/os.lm2#L10441):**

  ```lm2
  os\thread\apr_util\thread_pool_push(input_me input_func input_param input_priority input_owner)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-671)

  Source: [apr_thread_pool.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L88) · [apr_thread_pool.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d53e43e5987cda07).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_schedule`](../../docs/core_catalog/bindings/os.lm2#L10472)

  Schedule a task to be run after a delay

  **Result:** APR_SUCCESS if the task had been scheduled successfully

  **Call shape [`apr_thread_pool_schedule`](../../docs/core_catalog/bindings/os.lm2#L10472):**

  ```lm2
  os\thread\apr_util\thread_pool_schedule(input_me input_func input_param input_time input_owner)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-680)

  Source: [apr_thread_pool.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L102) · [apr_thread_pool.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b8f8bbae54ccd615).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_scheduled_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L10563)

  Get the current number of scheduled tasks waiting in the queue

  **Result:** Number of scheduled tasks in the queue

  **Call shape [`apr_thread_pool_scheduled_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L10563):**

  ```lm2
  os\thread\apr_util\thread_pool_scheduled_tasks_count(input_me)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-811)

  Source: [apr_thread_pool.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L151) · [apr_thread_pool.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_509f92dc1b8e975e).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_task_owner_get`](../../docs/core_catalog/bindings/os.lm2#L10501)

  Get owner of the task currently been executed by the thread.

  **Result:** APR_SUCCESS if the owner is retrieved successfully

  **Call shape [`apr_thread_pool_task_owner_get`](../../docs/core_catalog/bindings/os.lm2#L10501):**

  ```lm2
  os\thread\apr_util\thread_pool_task_owner_get(input_thd input_owner)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-995)

  Source: [apr_thread_pool.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L283) · [apr_thread_pool.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5cefbb7a8cf8eed5).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_tasks_cancel`](../../docs/core_catalog/bindings/os.lm2#L10487)

  Cancel tasks submitted by the owner. If there is any task from the owner that is currently running, the function will spin until the task finished.

  **Result:** APR_SUCCESS if the task has been cancelled successfully

  **Call shape [`apr_thread_pool_tasks_cancel`](../../docs/core_catalog/bindings/os.lm2#L10487):**

  ```lm2
  os\thread\apr_util\thread_pool_tasks_cancel(input_me input_owner)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-784)

  Source: [apr_thread_pool.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L132) · [apr_thread_pool.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_35a5859698f17857).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L10570)

  Get the current number of tasks waiting in the queue

  **Result:** Number of tasks in the queue

  **Call shape [`apr_thread_pool_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L10570):**

  ```lm2
  os\thread\apr_util\thread_pool_tasks_count(input_me)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-805)

  Source: [apr_thread_pool.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L144) · [apr_thread_pool.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f2c3ffecdf6cda05).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_tasks_high_count`](../../docs/core_catalog/bindings/os.lm2#L10575)

  **Call shape [`apr_thread_pool_tasks_high_count`](../../docs/core_catalog/bindings/os.lm2#L10575):**

  ```lm2
  os\thread\apr_util\thread_pool_tasks_high_count(input_me)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-838)

  Source: [apr_thread_pool.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L203) · [apr_thread_pool.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b97b7bdca6125821).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_tasks_run_count`](../../docs/core_catalog/bindings/os.lm2#L10580)

  **Call shape [`apr_thread_pool_tasks_run_count`](../../docs/core_catalog/bindings/os.lm2#L10580):**

  ```lm2
  os\thread\apr_util\thread_pool_tasks_run_count(input_me)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-832)

  Source: [apr_thread_pool.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L195) · [apr_thread_pool.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3c84192d1f572ae8).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_thread_max_get`](../../docs/core_catalog/bindings/os.lm2#L10587)

  Access function for the maximum number of threads

  **Result:** The current maximum number

  **Call shape [`apr_thread_pool_thread_max_get`](../../docs/core_catalog/bindings/os.lm2#L10587):**

  ```lm2
  os\thread\apr_util\thread_pool_thread_max_get(input_me)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-949)

  Source: [apr_thread_pool.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L260) · [apr_thread_pool.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e23172f7a633e45b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_thread_max_set`](../../docs/core_catalog/bindings/os.lm2#L10408)

  Access function for the maximum number of threads.

  **Result:** The original maximum number of threads

  **Call shape [`apr_thread_pool_thread_max_set`](../../docs/core_catalog/bindings/os.lm2#L10408):**

  ```lm2
  os\thread\apr_util\thread_pool_thread_max_set(input_me input_cnt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-958)

  Source: [apr_thread_pool.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L228) · [apr_thread_pool.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2d3832a4be273cb2).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_threads_count`](../../docs/core_catalog/bindings/os.lm2#L10594)

  Get the current number of threads

  **Result:** Total number of threads

  **Call shape [`apr_thread_pool_threads_count`](../../docs/core_catalog/bindings/os.lm2#L10594):**

  ```lm2
  os\thread\apr_util\thread_pool_threads_count(input_me)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-816)

  Source: [apr_thread_pool.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L158) · [apr_thread_pool.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d8f0aadb4c652ec3).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_threads_high_count`](../../docs/core_catalog/bindings/os.lm2#L10599)

  **Call shape [`apr_thread_pool_threads_high_count`](../../docs/core_catalog/bindings/os.lm2#L10599):**

  ```lm2
  os\thread\apr_util\thread_pool_threads_high_count(input_me)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-844)

  Source: [apr_thread_pool.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L211) · [apr_thread_pool.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_419298c4e0b7c3a6).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_threads_idle_timeout_count`](../../docs/core_catalog/bindings/os.lm2#L10604)

  **Call shape [`apr_thread_pool_threads_idle_timeout_count`](../../docs/core_catalog/bindings/os.lm2#L10604):**

  ```lm2
  os\thread\apr_util\thread_pool_threads_idle_timeout_count(input_me)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-850)

  Source: [apr_thread_pool.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L219) · [apr_thread_pool.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5265a2d5e74dc28a).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_threshold_get`](../../docs/core_catalog/bindings/os.lm2#L10611)

  Access function for the threshold of tasks in queue to trigger a new thread.

  **Result:** The current threshold

  **Call shape [`apr_thread_pool_threshold_get`](../../docs/core_catalog/bindings/os.lm2#L10611):**

  ```lm2
  os\thread\apr_util\thread_pool_threshold_get(input_me)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-980)

  Source: [apr_thread_pool.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L276) · [apr_thread_pool.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_63c46f447c13c4e3).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_threshold_set`](../../docs/core_catalog/bindings/os.lm2#L10421)

  Access function for the threshold of tasks in queue to trigger a new thread.

  **Result:** The original threshold

  **Call shape [`apr_thread_pool_threshold_set`](../../docs/core_catalog/bindings/os.lm2#L10421):**

  ```lm2
  os\thread\apr_util\thread_pool_threshold_set(input_me input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-985)

  Source: [apr_thread_pool.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L267) · [apr_thread_pool.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0b4b73150f470152).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\thread_pool_top`](../../docs/core_catalog/bindings/os.lm2#L10452)

  Schedule a task to the top of the tasks of same priority.

  **Result:** APR_SUCCESS if the task had been scheduled successfully

  **Call shape [`apr_thread_pool_top`](../../docs/core_catalog/bindings/os.lm2#L10452):**

  ```lm2
  os\thread\apr_util\thread_pool_top(input_me input_func input_param input_priority input_owner)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_thread_pool.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-689)

  Source: [apr_thread_pool.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L117) · [apr_thread_pool.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9af599ef291c5f7b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\thread\cute_threadpool_add_task`](../../docs/core_catalog/bindings/os.lm2#L10866)

  Atomically adds a single task to the internal task stack (FIFO order). The task is represented as a function pointer `func`, which does work. The `param` is passed to the `func` when the task is started.

  **Call shape [`cute_threadpool_add_task`](../../docs/core_catalog/bindings/os.lm2#L10866):**

  ```lm2
  os\thread\cute_sync\cute_threadpool_add_task(input_pool input_func input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_sync.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1307)

  Source: [cute_sync.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L281) · [cute_sync.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_5309bdba957c9aad).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_threadpool_create`](../../docs/core_catalog/bindings/os.lm2#L10797)

  Constructs a threadpool containing `thread_count`, useful for implementing job/task systems. `mem_ctx` can be NULL, and is used for custom allocation purposes.

  **Call shape [`cute_threadpool_create`](../../docs/core_catalog/bindings/os.lm2#L10797):**

  ```lm2
  os\thread\cute_sync\cute_threadpool_create(input_thread_count input_mem_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_sync.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1285)

  Source: [cute_sync.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L269) · [cute_sync.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_0f6eb245efb585b9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_threadpool_destroy`](../../docs/core_catalog/bindings/os.lm2#L11078)

  Cleans up all resources created from `cute_threadpool_create`.

  **Call shape [`cute_threadpool_destroy`](../../docs/core_catalog/bindings/os.lm2#L11078):**

  ```lm2
  os\thread\cute_sync\cute_threadpool_destroy(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_sync.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1363)

  Source: [cute_sync.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L299) · [cute_sync.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_c826adbcc3ff62e6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_threadpool_kick`](../../docs/core_catalog/bindings/os.lm2#L11084)

  Wakes internal threads to perform tasks and immediately returns.

  **Call shape [`cute_threadpool_kick`](../../docs/core_catalog/bindings/os.lm2#L11084):**

  ```lm2
  os\thread\cute_sync\cute_threadpool_kick(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_sync.h:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1348)

  Source: [cute_sync.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L294) · [cute_sync.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_7ca1d6785cfa4b14).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_threadpool_kick_and_wait`](../../docs/core_catalog/bindings/os.lm2#L11091)

  Wakes internal threads to perform tasks, and waits for all tasks to complete before returning. The calling thread will help perform available tasks while waiting.

  **Call shape [`cute_threadpool_kick_and_wait`](../../docs/core_catalog/bindings/os.lm2#L11091):**

  ```lm2
  os\thread\cute_sync\cute_threadpool_kick_and_wait(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_sync.h:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1328)

  Source: [cute_sync.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L288) · [cute_sync.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_892a8321564b6f4c).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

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

- [`os\thread\CreateProcess`](../../docs/core_catalog/bindings/os.lm2#L12237)

  Create a new process.

  **Result:** the newly created and running process, or NULL if the process
  couldn't be created.

  **Call shape [`SDL_CreateProcess`](../../docs/core_catalog/bindings/os.lm2#L12237):**

  ```lm2
  os\thread\sdl\CreateProcess(input_args input_pipe_stdio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_process.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-26)

  Source: [SDL_process.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L66) · [SDL_process.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd0bfabb5834d5df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateProcess](https://wiki.libsdl.org/SDL3/SDL_CreateProcess) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\CreateProcessWithProperties`](../../docs/core_catalog/bindings/os.lm2#L12011)

  Create a new process with the specified properties.

  **Result:** the newly created and running process, or NULL if the process
  couldn't be created.

  **Call shape [`SDL_CreateProcessWithProperties`](../../docs/core_catalog/bindings/os.lm2#L12011):**

  ```lm2
  os\thread\sdl\CreateProcessWithProperties(input_props)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_process.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-45)

  Source: [SDL_process.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L158) · [SDL_process.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_385ed41e633741d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateProcessWithProperties](https://wiki.libsdl.org/SDL3/SDL_CreateProcessWithProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\DestroyProcess`](../../docs/core_catalog/bindings/os.lm2#L12692)

  Destroy a previously created process object.

  **Call shape [`SDL_DestroyProcess`](../../docs/core_catalog/bindings/os.lm2#L12692):**

  ```lm2
  os\thread\sdl\DestroyProcess(input_process)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_process.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-190)

  Source: [SDL_process.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L416) · [SDL_process.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9d41927ec4d19a4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyProcess](https://wiki.libsdl.org/SDL3/SDL_DestroyProcess) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\GetProcessInput`](../../docs/core_catalog/bindings/os.lm2#L12676)

  Get the SDL_IOStream associated with process standard input.

  **Result:** the input stream or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetProcessInput`](../../docs/core_catalog/bindings/os.lm2#L12676):**

  ```lm2
  os\thread\sdl\GetProcessInput(input_process)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_process.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-119)

  Source: [SDL_process.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L310) · [SDL_process.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb04d02478c31de2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetProcessInput](https://wiki.libsdl.org/SDL3/SDL_GetProcessInput) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\GetProcessOutput`](../../docs/core_catalog/bindings/os.lm2#L12683)

  Get the SDL_IOStream associated with process standard output.

  **Result:** the output stream or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetProcessOutput`](../../docs/core_catalog/bindings/os.lm2#L12683):**

  ```lm2
  os\thread\sdl\GetProcessOutput(input_process)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_process.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-135)

  Source: [SDL_process.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L336) · [SDL_process.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L358)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c62d9bd4545cea2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetProcessOutput](https://wiki.libsdl.org/SDL3/SDL_GetProcessOutput) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\GetProcessProperties`](../../docs/core_catalog/bindings/os.lm2#L12665)

  Get the properties associated with a process.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetProcessProperties`](../../docs/core_catalog/bindings/os.lm2#L12665):**

  ```lm2
  os\thread\sdl\GetProcessProperties(input_process)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_process.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-82)

  Source: [SDL_process.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L242) · [SDL_process.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd088d382b32750b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetProcessProperties](https://wiki.libsdl.org/SDL3/SDL_GetProcessProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\KillProcess`](../../docs/core_catalog/bindings/os.lm2#L12375)

  Stop a process.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_KillProcess`](../../docs/core_catalog/bindings/os.lm2#L12375):**

  ```lm2
  os\thread\sdl\KillProcess(input_process input_force)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_process.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-151)

  Source: [SDL_process.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L360) · [SDL_process.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3e3ff47f2a17bf3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_KillProcess](https://wiki.libsdl.org/SDL3/SDL_KillProcess) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\ReadProcess`](../../docs/core_catalog/bindings/os.lm2#L12407)

  Read all the output from a process.

  **Result:** the data or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ReadProcess`](../../docs/core_catalog/bindings/os.lm2#L12407):**

  ```lm2
  os\thread\sdl\ReadProcess(input_process input_datasize input_exitcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_process.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-90)

  Source: [SDL_process.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L279) · [SDL_process.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d762e8cbef3fd974).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadProcess](https://wiki.libsdl.org/SDL3/SDL_ReadProcess) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\thread\pool_note_subprocess`](../../docs/core_catalog/bindings/os.lm2#L8784)

  Register a process to be killed when a pool dies.

  **Call shape [`apr_pool_note_subprocess`](../../docs/core_catalog/bindings/os.lm2#L8784):**

  ```lm2
  os\thread\apr\pool_note_subprocess(input_a input_proc input_how)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2729)

  Source: [apr_thread_proc.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L787) · [apr_thread_proc.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L800)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_64768c8245805e25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_create`](../../docs/core_catalog/bindings/os.lm2#L8845)

  Create a new process and execute a new program within that process.

  **Call shape [`apr_proc_create`](../../docs/core_catalog/bindings/os.lm2#L8845):**

  ```lm2
  os\thread\apr\proc_create(input_new_proc input_progname input_args input_env input_attr input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-207) · [netware/proc.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-309) · [os2/proc.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-298) · [unix/proc.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-344) · [win32/proc.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-448)

  Source: [apr_thread_proc.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L607) · [apr_thread_proc.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L623)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8082b29d759e385d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_detach`](../../docs/core_catalog/bindings/os.lm2#L8641)

  Detach the process from the controlling terminal.

  **Call shape [`apr_proc_detach`](../../docs/core_catalog/bindings/os.lm2#L8641):**

  ```lm2
  os\thread\apr\proc_detach(input_daemonize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/procsup.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fprocsup.c&lang=en#line-19) · [os2/proc.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-648) · [unix/procsup.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fprocsup.c&lang=en#line-19) · [win32/proc.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-1147)

  Source: [apr_thread_proc.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L695) · [apr_thread_proc.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6393b7e1c6aa72b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_fork`](../../docs/core_catalog/bindings/os.lm2#L8888)

  This is currently the only non-portable call in APR. This executes a standard unix fork. returns APR_INCHILD for the child, and APR_INPARENT for the parent or an error.

  **Call shape [`apr_proc_fork`](../../docs/core_catalog/bindings/os.lm2#L8888):**

  ```lm2
  os\thread\apr\proc_fork(input_proc input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-133) · [netware/proc.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-221) · [os2/proc.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-222) · [unix/proc.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-219)

  Source: [apr_thread_proc.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L596) · [apr_thread_proc.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_abfc3e230f98aaba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_kill`](../../docs/core_catalog/bindings/os.lm2#L8858)

  Terminate a process.

  **Call shape [`apr_proc_kill`](../../docs/core_catalog/bindings/os.lm2#L8858):**

  ```lm2
  os\thread\apr\proc_kill(input_proc input_sig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/signals.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=en#line-28) · [unix/signals.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-35) · [win32/signals.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=en#line-36)

  Source: [apr_thread_proc.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L780) · [apr_thread_proc.h:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L785)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2bdce5611f79d8a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_other_child_alert`](../../docs/core_catalog/bindings/os.lm2#L8874)

  Notify the maintenance callback of a registered other child process that application has detected an event, such as death. An example of code using this behavior;

  **Call shape [`apr_proc_other_child_alert`](../../docs/core_catalog/bindings/os.lm2#L8874):**

  ```lm2
  os\thread\apr\proc_other_child_alert(input_proc input_reason input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [otherchild.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-103) · [otherchild.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-203)

  Source: [apr_thread_proc.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L738) · [apr_thread_proc.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L758)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a0f99c20c20ebb3f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_other_child_refresh`](../../docs/core_catalog/bindings/os.lm2#L8767)

  Test one specific other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.

  **Call shape [`apr_proc_other_child_refresh`](../../docs/core_catalog/bindings/os.lm2#L8767):**

  ```lm2
  os\thread\apr\proc_other_child_refresh(input_ocr input_reason)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [otherchild.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-121) · [otherchild.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-210)

  Source: [apr_thread_proc.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L762) · [apr_thread_proc.h:769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L769)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b8a86d42524ca2eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_other_child_refresh_all`](../../docs/core_catalog/bindings/os.lm2#L8651)

  Test all registered other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.

  **Call shape [`apr_proc_other_child_refresh_all`](../../docs/core_catalog/bindings/os.lm2#L8651):**

  ```lm2
  os\thread\apr\proc_other_child_refresh_all(input_reason)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [otherchild.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-179) · [otherchild.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-216)

  Source: [apr_thread_proc.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L772) · [apr_thread_proc.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2bdb404b47081028).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_other_child_register`](../../docs/core_catalog/bindings/os.lm2#L8821)

  Register an other_child -- a child associated to its registered maintence callback. This callback is invoked when the process dies, is disconnected or disappears. write_fd duplicates the proc->out stream, it's really redundant and should be replaced in the APR 1.0 API with a bitflag of which proc->in/out/err handles should be health checked. no platform currently tests the pipes health.

  **Call shape [`apr_proc_other_child_register`](../../docs/core_catalog/bindings/os.lm2#L8821):**

  ```lm2
  os\thread\apr\proc_other_child_register(input_proc input_maintenance input_data input_write_fd input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [otherchild.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-55) · [otherchild.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-191)

  Source: [apr_thread_proc.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L703) · [apr_thread_proc.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L720)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9e25d0cf0feb594e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_other_child_unregister`](../../docs/core_catalog/bindings/os.lm2#L9697)

  Stop watching the specified other child.

  **Call shape [`apr_proc_other_child_unregister`](../../docs/core_catalog/bindings/os.lm2#L9697):**

  ```lm2
  os\thread\apr\proc_other_child_unregister(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [otherchild.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-86) · [otherchild.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-198)

  Source: [apr_thread_proc.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L727) · [apr_thread_proc.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L736)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6e5a622c84fbf213).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_wait`](../../docs/core_catalog/bindings/os.lm2#L8910)

  Wait for a child process to die The child's status is in the return code to this process. It is one of:

  **Call shape [`apr_proc_wait`](../../docs/core_catalog/bindings/os.lm2#L8910):**

  ```lm2
  os\thread\apr\proc_wait(input_proc input_exitcode input_exitwhy input_waithow)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-299) · [netware/proc.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-390) · [os2/proc.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-627) · [unix/proc.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-622) · [win32/proc.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-1118)

  Source: [apr_thread_proc.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L630) · [apr_thread_proc.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L656)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d68365ba7ac6d9cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_wait_all_procs`](../../docs/core_catalog/bindings/os.lm2#L8935)

  Wait for any current child process to die and return information about that child. Passing proc as a *proc rather than **proc was an odd choice for some platforms... this should be revisited in 1.0

  **Call shape [`apr_proc_wait_all_procs`](../../docs/core_catalog/bindings/os.lm2#L8935):**

  ```lm2
  os\thread\apr\proc_wait_all_procs(input_proc input_exitcode input_exitwhy input_waithow input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-289) · [netware/proc.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-380) · [os2/proc.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-602) · [unix/proc.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-612) · [win32/proc.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-992)

  Source: [apr_thread_proc.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L660) · [apr_thread_proc.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L686)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_98595f99f92a2c81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_addrspace_set`](../../docs/core_catalog/bindings/os.lm2#L8964)

  Determine if the child should start in its own address space or using the current one from its parent

  **Call shape [`apr_procattr_addrspace_set`](../../docs/core_catalog/bindings/os.lm2#L8964):**

  ```lm2
  os\thread\apr\procattr_addrspace_set(input_attr input_addrspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-200) · [netware/proc.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-302) · [os2/proc.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-289) · [unix/proc.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-307) · [win32/proc.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-400)

  Source: [apr_thread_proc.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L552) · [apr_thread_proc.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L559)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c5a55bd9366b6a6a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_child_err_set`](../../docs/core_catalog/bindings/os.lm2#L9484)

  Set the child_err and parent_err values to existing apr_file_t values. This is NOT a required initializer function. This is useful if you have already opened a pipe (or multiple files) that you wish to use, perhaps persistently across multiple process invocations - such as a log file. Note that calling this function with two NULL files on some platforms creates an APR_FULL_BLOCK pipe, but this behavior is neither portable nor is it supported. @see apr_procattr_io_set instead for simple pipes.

  **Call shape [`apr_procattr_child_err_set`](../../docs/core_catalog/bindings/os.lm2#L9484):**

  ```lm2
  os\thread\apr\procattr_child_err_set(input_attr input_child_err input_parent_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-401) · [netware/proc.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-170) · [os2/proc.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-171) · [unix/proc.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-161) · [win32/proc.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-179)

  Source: [apr_thread_proc.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L456) · [apr_thread_proc.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_74302cb3fcc9cad2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_child_errfn_set`](../../docs/core_catalog/bindings/os.lm2#L9082)

  Specify an error function to be called in the child process if APR encounters an error in the child prior to running the specified program. At the present time, it will only be called from apr_proc_create() on platforms where fork() is used. It will never be called on other platforms, on those platforms apr_proc_create() will return the error in the parent process rather than invoke the callback in the now-forked child process.

  **Call shape [`apr_procattr_child_errfn_set`](../../docs/core_catalog/bindings/os.lm2#L9082):**

  ```lm2
  os\thread\apr\procattr_child_errfn_set(input_attr input_errfn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-186) · [netware/proc.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-288) · [os2/proc.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-273) · [unix/proc.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-293) · [win32/proc.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-386)

  Source: [apr_thread_proc.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L523) · [apr_thread_proc.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_49dc93b444814606).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_child_in_set`](../../docs/core_catalog/bindings/os.lm2#L9501)

  Set the child_in and/or parent_in values to existing apr_file_t values. This is NOT a required initializer function. This is useful if you have already opened a pipe (or multiple files) that you wish to use, perhaps persistently across multiple process invocations - such as a log file. You can save some extra function calls by not creating your own pipe since this creates one in the process space for you. Note that calling this function with two NULL files on some platforms creates an APR_FULL_BLOCK pipe, but this behavior is neither portable nor is it supported. @see apr_procattr_io_set instead for simple pipes.

  **Call shape [`apr_procattr_child_in_set`](../../docs/core_catalog/bindings/os.lm2#L9501):**

  ```lm2
  os\thread\apr\procattr_child_in_set(input_attr input_child_in input_parent_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-345) · [netware/proc.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-110) · [os2/proc.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-113) · [unix/proc.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-93) · [win32/proc.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-127)

  Source: [apr_thread_proc.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L420) · [apr_thread_proc.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L435)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_aaa739b070aad5d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_child_out_set`](../../docs/core_catalog/bindings/os.lm2#L9518)

  Set the child_out and parent_out values to existing apr_file_t values. This is NOT a required initializer function. This is useful if you have already opened a pipe (or multiple files) that you wish to use, perhaps persistently across multiple process invocations - such as a log file. Note that calling this function with two NULL files on some platforms creates an APR_FULL_BLOCK pipe, but this behavior is neither portable nor is it supported. @see apr_procattr_io_set instead for simple pipes.

  **Call shape [`apr_procattr_child_out_set`](../../docs/core_catalog/bindings/os.lm2#L9518):**

  ```lm2
  os\thread\apr\procattr_child_out_set(input_attr input_child_out input_parent_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-373) · [netware/proc.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-140) · [os2/proc.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-142) · [unix/proc.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-127) · [win32/proc.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-153)

  Source: [apr_thread_proc.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L439) · [apr_thread_proc.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0a5385c48d26640d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_cmdtype_set`](../../docs/core_catalog/bindings/os.lm2#L8950)

  Set what type of command the child process will call.

  **Call shape [`apr_procattr_cmdtype_set`](../../docs/core_catalog/bindings/os.lm2#L8950):**

  ```lm2
  os\thread\apr\procattr_cmdtype_set(input_attr input_cmd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-120) · [netware/proc.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-207) · [os2/proc.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-209) · [unix/proc.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-205) · [win32/proc.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-215)

  Source: [apr_thread_proc.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L483) · [apr_thread_proc.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L494)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_269e91fef18b4dbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_create`](../../docs/core_catalog/bindings/os.lm2#L9363)

  Create and initialize a new procattr variable

  **Call shape [`apr_procattr_create`](../../docs/core_catalog/bindings/os.lm2#L9363):**

  ```lm2
  os\thread\apr\procattr_create(input_new_attr input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-31) · [netware/proc.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-43) · [os2/proc.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-42) · [unix/proc.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-28) · [win32/proc.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-68)

  Source: [apr_thread_proc.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L394) · [apr_thread_proc.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_73c23d7931ea7f08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L8992)

  Determine if the child should start in detached state.

  **Call shape [`apr_procattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L8992):**

  ```lm2
  os\thread\apr\procattr_detach_set(input_attr input_detach)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-127) · [netware/proc.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-214) · [os2/proc.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-216) · [unix/proc.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-212) · [win32/proc.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-222)

  Source: [apr_thread_proc.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L497) · [apr_thread_proc.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_04d669c849cce5ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_dir_set`](../../docs/core_catalog/bindings/os.lm2#L9038)

  Set which directory the child process should start executing in.

  **Call shape [`apr_procattr_dir_set`](../../docs/core_catalog/bindings/os.lm2#L9038):**

  ```lm2
  os\thread\apr\procattr_dir_set(input_attr input_dir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-102) · [netware/proc.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-200) · [os2/proc.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-200) · [unix/proc.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-194) · [win32/proc.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-205)

  Source: [apr_thread_proc.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L473) · [apr_thread_proc.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a599a995339db2c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_error_check_set`](../../docs/core_catalog/bindings/os.lm2#L8980)

  Specify that apr_proc_create() should do whatever it can to report failures to the caller of apr_proc_create(), rather than find out in the child. This flag only affects apr_proc_create() on platforms where fork() is used. This leads to extra overhead in the calling process, but that may help the application handle such errors more gracefully.

  **Call shape [`apr_procattr_error_check_set`](../../docs/core_catalog/bindings/os.lm2#L8980):**

  ```lm2
  os\thread\apr\procattr_error_check_set(input_attr input_chk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-193) · [netware/proc.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-295) · [os2/proc.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-282) · [unix/proc.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-300) · [win32/proc.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-393)

  Source: [apr_thread_proc.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L537) · [apr_thread_proc.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5f97ecd763560aac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_group_set`](../../docs/core_catalog/bindings/os.lm2#L9050)

  Set the group used for running process

  **Call shape [`apr_procattr_group_set`](../../docs/core_catalog/bindings/os.lm2#L9050):**

  ```lm2
  os\thread\apr\procattr_group_set(input_attr input_groupname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-442) · [netware/proc.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-502) · [os2/proc.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-660) · [unix/proc.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-334) · [win32/proc.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-337)

  Source: [apr_thread_proc.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L574) · [apr_thread_proc.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L579)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_929599908ab0d436).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_io_set`](../../docs/core_catalog/bindings/os.lm2#L9009)

  Determine if any of stdin, stdout, or stderr should be linked to pipes when starting a child process.

  **Call shape [`apr_procattr_io_set`](../../docs/core_catalog/bindings/os.lm2#L9009):**

  ```lm2
  os\thread\apr\procattr_io_set(input_attr input_in input_out input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-52) · [netware/proc.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-59) · [os2/proc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-63) · [unix/proc.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-42) · [win32/proc.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-77)

  Source: [apr_thread_proc.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L402) · [apr_thread_proc.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2aca5ad89811b014).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_limit_set`](../../docs/core_catalog/bindings/os.lm2#L9024)

  Set the Resource Utilization limits when starting a new process.

  **Call shape [`apr_procattr_limit_set`](../../docs/core_catalog/bindings/os.lm2#L9024):**

  ```lm2
  os\thread\apr\procattr_limit_set(input_attr input_what input_limit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-429) · [netware/proc.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-452) · [unix/proc.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-681)

  Source: [apr_thread_proc.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L506) · [apr_thread_proc.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7dfe5d7c867548fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_perms_set_register`](../../docs/core_catalog/bindings/os.lm2#L9099)

  Register permission set function

  **Call shape [`apr_procattr_perms_set_register`](../../docs/core_catalog/bindings/os.lm2#L9099):**

  ```lm2
  os\thread\apr\procattr_perms_set_register(input_attr input_perms_set_fn input_data input_perms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-448) · [netware/proc.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-509) · [os2/proc.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-666) · [unix/proc.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-724) · [win32/proc.c:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-1152)

  Source: [apr_thread_proc.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L583) · [apr_thread_proc.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L590)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fdfc8af80a29aed3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\procattr_user_set`](../../docs/core_catalog/bindings/os.lm2#L9066)

  Set the username used for running process

  **Call shape [`apr_procattr_user_set`](../../docs/core_catalog/bindings/os.lm2#L9066):**

  ```lm2
  os\thread\apr\procattr_user_set(input_attr input_username input_password)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-435) · [netware/proc.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-494) · [os2/proc.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-653) · [unix/proc.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-314) · [win32/proc.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-240)

  Source: [apr_thread_proc.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L562) · [apr_thread_proc.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6b2dc9fc33ec48df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L9350)

  Re-open a mutex in a child process. This function must be called to maintain portability, even if the underlying lock mechanism does not require it.

  **Call shape [`apr_proc_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L9350):**

  ```lm2
  os\thread\apr\proc_mutex_child_init(input_mutex input_fname input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc_mutex.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-74) · [netware/proc_mutex.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-54) · [os2/proc_mutex.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-110) · [unix/proc_mutex.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1568) · [win32/proc_mutex.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-87)

  Source: [apr_proc_mutex.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L87) · [apr_proc_mutex.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a228df205062c310).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_mutex_cleanup`](../../docs/core_catalog/bindings/os.lm2#L9707)

  Destroy the mutex and free the memory associated with the lock.

  **Call shape [`apr_proc_mutex_cleanup`](../../docs/core_catalog/bindings/os.lm2#L9707):**

  ```lm2
  os\thread\apr\proc_mutex_cleanup(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc_mutex.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-158) · [netware/proc_mutex.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-90) · [os2/proc_mutex.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-52) · [unix/proc_mutex.c:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1600) · [win32/proc_mutex.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-219)

  Source: [apr_proc_mutex.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L141) · [apr_proc_mutex.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4dac23351169cce9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9332)

  Create and initialize a mutex that can be used to synchronize processes.

  **Call shape [`apr_proc_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9332):**

  ```lm2
  os\thread\apr\proc_mutex_create(input_mutex input_fname input_mech input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc_mutex.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-42) · [netware/proc_mutex.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-23) · [os2/proc_mutex.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-79) · [unix/proc_mutex.c:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1550) · [win32/proc_mutex.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-38)

  Source: [apr_proc_mutex.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L61) · [apr_proc_mutex.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c08bfc73b1d4dd26).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_mutex_defname`](../../docs/core_catalog/bindings/os.lm2#L9679)

  Display the name of the default mutex: APR_LOCK_DEFAULT

  **Call shape [`apr_proc_mutex_defname`](../../docs/core_catalog/bindings/os.lm2#L9679):**

  ```lm2
  os\thread\apr\proc_mutex_defname()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [beos/proc_mutex.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-179) · [netware/proc_mutex.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-117) · [os2/proc_mutex.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-73) · [unix/proc_mutex.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1522) · [win32/proc_mutex.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-239)

  Source: [apr_proc_mutex.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L170) · [apr_proc_mutex.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0d736cb8fc874bcc).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9809)

  Destroy the mutex and free the memory associated with the lock.

  **Call shape [`apr_proc_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9809):**

  ```lm2
  os\thread\apr\proc_mutex_destroy(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc_mutex.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-148) · [netware/proc_mutex.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-95) · [os2/proc_mutex.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-201) · [unix/proc_mutex.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-24) · [win32/proc_mutex.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-208)

  Source: [apr_proc_mutex.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L135) · [apr_proc_mutex.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5183c36b875fc808).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9816)

  Acquire the lock for the given mutex. If the mutex is already locked, the current thread will be put to sleep until the lock becomes available.

  **Call shape [`apr_proc_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9816):**

  ```lm2
  os\thread\apr\proc_mutex_lock(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc_mutex.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-81) · [netware/proc_mutex.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-61) · [os2/proc_mutex.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-136) · [unix/proc_mutex.c:1575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1575) · [win32/proc_mutex.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-140)

  Source: [apr_proc_mutex.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L102) · [apr_proc_mutex.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f3b484c45f5f183c).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L9840)

  Return the name of the lockfile for the mutex, or NULL if the mutex doesn't use a lock file

  **Call shape [`apr_proc_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L9840):**

  ```lm2
  os\thread\apr\proc_mutex_lockfile(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc_mutex.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-164) · [netware/proc_mutex.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-102) · [os2/proc_mutex.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-58) · [unix/proc_mutex.c:1615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1615) · [win32/proc_mutex.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-224)

  Source: [apr_proc_mutex.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L149) · [apr_proc_mutex.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e0bacd822e283019).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L9799)

  Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

  **Call shape [`apr_proc_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L9799):**

  ```lm2
  os\thread\apr\proc_mutex_mech(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc_mutex.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-169) · [netware/proc_mutex.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-107) · [os2/proc_mutex.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-63) · [unix/proc_mutex.c:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1605) · [win32/proc_mutex.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-229)

  Source: [apr_proc_mutex.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L156) · [apr_proc_mutex.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c87de296cd827bea).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L9847)

  Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

  **Call shape [`apr_proc_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L9847):**

  ```lm2
  os\thread\apr\proc_mutex_name(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc_mutex.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-174) · [netware/proc_mutex.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-112) · [os2/proc_mutex.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-68) · [unix/proc_mutex.c:1610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1610) · [win32/proc_mutex.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-234)

  Source: [apr_proc_mutex.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L163) · [apr_proc_mutex.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7def6ba9a5a09d98).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L8798)

  Attempt to acquire the lock for the given mutex until timeout expires. If the acquisition time outs, the call returns with APR_TIMEUP.

  **Call shape [`apr_proc_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L8798):**

  ```lm2
  os\thread\apr\proc_mutex_timedlock(input_mutex input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc_mutex.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-111) · [netware/proc_mutex.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-75) · [os2/proc_mutex.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-164) · [unix/proc_mutex.c:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1585) · [win32/proc_mutex.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-167)

  Source: [apr_proc_mutex.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L118) · [apr_proc_mutex.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5fc86599d92fc5ca).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9824)

  Attempt to acquire the lock for the given mutex. If the mutex has already been acquired, the call returns immediately with APR_EBUSY. Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

  **Call shape [`apr_proc_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9824):**

  ```lm2
  os\thread\apr\proc_mutex_trylock(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc_mutex.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-94) · [netware/proc_mutex.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-68) · [os2/proc_mutex.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-150) · [unix/proc_mutex.c:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1580) · [win32/proc_mutex.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-152)

  Source: [apr_proc_mutex.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L109) · [apr_proc_mutex.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a1299c8ead96ee28).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\proc_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9830)

  Release the lock for the given mutex.

  **Call shape [`apr_proc_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9830):**

  ```lm2
  os\thread\apr\proc_mutex_unlock(input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/proc_mutex.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-135) · [netware/proc_mutex.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-83) · [os2/proc_mutex.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-186) · [unix/proc_mutex.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1595) · [win32/proc_mutex.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-200)

  Source: [apr_proc_mutex.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L129) · [apr_proc_mutex.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_96be46d91cb2f282).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\WaitProcess`](../../docs/core_catalog/bindings/os.lm2#L12391)

  Wait for a process to finish.

  **Result:** true if the process exited, false otherwise.

  **Call shape [`SDL_WaitProcess`](../../docs/core_catalog/bindings/os.lm2#L12391):**

  ```lm2
  os\thread\sdl\WaitProcess(input_process input_block input_exitcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_process.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-164)

  Source: [SDL_process.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L383) · [SDL_process.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L414)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed478c7ff5a671ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WaitProcess](https://wiki.libsdl.org/SDL3/SDL_WaitProcess) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Signals and handlers

A signal can be routed to a handler or have its blocking changed in the current context.

`signo`/`signum` selects a signal; `func` is its handler. Block/unblock changes the signal mask, description_get returns its description, and init takes pool `pglobal`.

- [`os\thread\signal`](../../docs/core_catalog/bindings/os.lm2#L8693)

  Set the signal handler function for a given signal

  **Call shape [`apr_signal`](../../docs/core_catalog/bindings/os.lm2#L8693):**

  ```lm2
  os\thread\apr\signal(input_signo input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [signals.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-74)

  Source: [apr_signal.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L59) · [apr_signal.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4f0e92b8d9167b02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\signal_block`](../../docs/core_catalog/bindings/os.lm2#L8662)

  Block the delivery of a particular signal

  **Result:** status

  **Call shape [`apr_signal_block`](../../docs/core_catalog/bindings/os.lm2#L8662):**

  ```lm2
  os\thread\apr\signal_block(input_signum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/signals.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=en#line-73) · [unix/signals.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-429) · [win32/signals.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=en#line-59)

  Source: [apr_signal.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L89) · [apr_signal.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7c2f7cddeb7efffa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\signal_description_get`](../../docs/core_catalog/bindings/os.lm2#L8680)

  Get the description for a specific signal number

  **Result:** The description of the signal

  **Call shape [`apr_signal_description_get`](../../docs/core_catalog/bindings/os.lm2#L8680):**

  ```lm2
  os\thread\apr\signal_description_get(input_signum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/signals.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=en#line-38) · [unix/signals.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-117) · [unix/signals.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-262) · [win32/signals.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=en#line-54)

  Source: [apr_signal.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L75) · [apr_signal.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d40215d10b5e8da7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\signal_init`](../../docs/core_catalog/bindings/os.lm2#L9788)

  APR-private function for initializing the signal package

  **Call shape [`apr_signal_init`](../../docs/core_catalog/bindings/os.lm2#L9788):**

  ```lm2
  os\thread\apr\signal_init(input_pglobal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/signals.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=en#line-34) · [unix/signals.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-114) · [unix/signals.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-148) · [win32/signals.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=en#line-50)

  Source: [signals.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/threadproc/unix/signals.c#L110) · [apr_signal.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3353b4a9098d206f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\thread\signal_unblock`](../../docs/core_catalog/bindings/os.lm2#L8669)

  Enable the delivery of a particular signal

  **Result:** status

  **Call shape [`apr_signal_unblock`](../../docs/core_catalog/bindings/os.lm2#L8669):**

  ```lm2
  os\thread\apr\signal_unblock(input_signum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/signals.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=en#line-78) · [unix/signals.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-456) · [win32/signals.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=en#line-64)

  Source: [apr_signal.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L96) · [apr_signal.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_78d2cfce5229a4ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

There are no arguments; the results report cache-line size in bytes, CPU core count and RAM in megabytes.

- [`os\thread\cute_cacheline_size`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_093da2395376c214)

  Returns the size of CPU's L1's cache line size in bytes.

  **Call form `cute_cacheline_size`:** C99 f() does not establish the argument contract

  **Implementation in header — source variants:** [cute_sync.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-670) · [cute_sync.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-831) · [cute_sync.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1121)

  Source: [cute_sync.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L177) · [cute_sync.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_093da2395376c214).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_core_count`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_1e5cf3e629de3a08)

  Returns the number of CPU cores on the machine. Can be affected my machine dependent technology, such as Intel's hyperthreading.

  **Call form `cute_core_count`:** C99 f() does not establish the argument contract

  **Implementation in header — source variants:** [cute_sync.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-665) · [cute_sync.h:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-824) · [cute_sync.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1116)

  Source: [cute_sync.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L171) · [cute_sync.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_1e5cf3e629de3a08).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

- [`os\thread\cute_ram_size`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_60b26145a6d4b5f6)

  Returns the size of the machine's RAM in megabytes.

  **Call form `cute_ram_size`:** C99 f() does not establish the argument contract

  **Implementation in header — source variants:** [cute_sync.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-675) · [cute_sync.h:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-856) · [cute_sync.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1133)

  Source: [cute_sync.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L182) · [cute_sync.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_60b26145a6d4b5f6).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

<a id="base-synchronized"></a>
## L2 structural synchronization

| Form | Action |
| --- | --- |
| `synchronized: lock code` | Execute a mutual-exclusion region and release the monitor on exit. |

[Synchronized](../../docs/spec/L2_spec_en.md#lowlevel-sync)

[All operator groups](../operators.en.md)
