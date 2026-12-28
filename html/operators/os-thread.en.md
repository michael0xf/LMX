# Threads and synchronization

Threads and synchronization — the Apache APR, Apache APR-util, cute_sync, gb, SDL 3 and TinyCThread libraries.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os.thread`.

A thread runs work concurrently; a mutex protects shared data, a condition variable waits for changes, and a semaphore counts available permits. Atomic operations update individual values with defined guarantees; coordinate thread completion with its data lifetime.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sync | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L10559) | Native atomic, mutex, semaphore and thread-pool primitives for low-level integration. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L11065) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L8163) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L10194) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L11804) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |
| TinyCThread | [Help](../../docs/core_catalog/bindings/systems_tinycthread.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_tinycthread.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L12890) | System threads, mutexes, condition variables and thread-local storage. |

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

- [`os.thread\CleanupTLS`](../../docs/core_catalog/bindings/os.lm2#L12426)

  Cleanup all TLS data for this thread.

  **Call shape [`SDL_CleanupTLS`](../../docs/core_catalog/bindings/os.lm2#L12426):**

  ```lm2
  os.thread\sdl\CleanupTLS()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you are creating your threads outside of SDL and then calling SDL
  functions, you should call this function before your thread exits, to
  properly clean up SDL memory.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_thread.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-124)

  Source: [SDL_thread.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-583) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12416) · [SDL_thread.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-594) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12416)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f533ee7e0d057c80).

  <a id="reading-method-capi_f533ee7e0d057c80"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\GetTLS`](../../docs/core_catalog/bindings/os.lm2#L12711)

  Get the current thread's value associated with a thread local storage ID.

  **Result:** the value associated with the ID for the current thread or NULL if
  no value has been set; call SDL_GetError() for more information.

  **Call shape [`SDL_GetTLS`](../../docs/core_catalog/bindings/os.lm2#L12711):**

  ```lm2
  os.thread\sdl\GetTLS(input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetTLS

  </details>

  **C implementation:** [SDL_thread.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-39)

  Source: [SDL_thread.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-527) · [LMX adapter: os.lm2:12703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12703) · [SDL_thread.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-540) · [LMX adapter: os.lm2:12703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12703)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ca4ec998132bc55).

  <a id="reading-method-capi_0ca4ec998132bc55"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\SetTLS`](../../docs/core_catalog/bindings/os.lm2#L12328)

  Set the current thread's value associated with a thread local storage ID.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTLS`](../../docs/core_catalog/bindings/os.lm2#L12328):**

  ```lm2
  os.thread\sdl\SetTLS(input_id input_value input_destructor)
  ```

  <a id="worked-capi_1d510bf263fdd4f1"></a>
  **LMX example · `SDL_SetTLS`**

  Record the answer from `SetTLS` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool os.thread\sdl\SetTLS(id givenValue destructor)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  If the thread local storage ID is not initialized (the value is 0), a new
  ID will be created in a thread-safe way, so all calls using a pointer to
  the same ID will refer to the same local storage.

  Note that replacing a value from a previous call to this function on the
  same thread does _not_ call the previous value's destructor!

  `destructor` can be NULL; it is assumed that `value` does not need to be
  cleaned up if so.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTLS

  </details>

  **C implementation:** [SDL_thread.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-57)

  Source: [SDL_thread.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-555) · [LMX adapter: os.lm2:12316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12316) · [SDL_thread.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-581) · [LMX adapter: os.lm2:12316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12316)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d510bf263fdd4f1).

  <a id="reading-method-capi_1d510bf263fdd4f1"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\threadkey_data_get`](../../docs/core_catalog/bindings/os.lm2#L9161)

  Return the pool associated with the current threadkey.

  **Call shape [`apr_threadkey_data_get`](../../docs/core_catalog/bindings/os.lm2#L9161):**

  ```lm2
  os.thread\apr\threadkey_data_get(input_data input_key input_threadkey)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/threadpriv.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=en#line-149)
  - [netware/threadpriv.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=en#line-70)
  - [os2/threadpriv.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=en#line-56)
  - [unix/threadpriv.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=en#line-80)
  - [win32/threadpriv.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=en#line-67)

  </details>

  Source: [apr_thread_proc.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-372) · [LMX adapter: os.lm2:9151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9151) · [apr_thread_proc.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-378) · [LMX adapter: os.lm2:9151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9151)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_59f79af9b9425f6b).

  <a id="reading-method-capi_59f79af9b9425f6b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\threadkey_data_set`](../../docs/core_catalog/bindings/os.lm2#L8634)

  Return the pool associated with the current threadkey.

  **Call shape [`apr_threadkey_data_set`](../../docs/core_catalog/bindings/os.lm2#L8634):**

  ```lm2
  os.thread\apr\threadkey_data_set(input_data input_key input_cleanup input_threadkey)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/threadpriv.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=en#line-155)
  - [netware/threadpriv.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=en#line-75)
  - [os2/threadpriv.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=en#line-62)
  - [unix/threadpriv.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=en#line-86)
  - [win32/threadpriv.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=en#line-73)

  </details>

  Source: [apr_thread_proc.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-381) · [LMX adapter: os.lm2:8622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8622) · [apr_thread_proc.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-388) · [LMX adapter: os.lm2:8622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f85de2d81b2fafaf).

  <a id="reading-method-capi_f85de2d81b2fafaf"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\threadkey_private_create`](../../docs/core_catalog/bindings/os.lm2#L9368)

  Create and initialize a new thread private address space

  **Call shape [`apr_threadkey_private_create`](../../docs/core_catalog/bindings/os.lm2#L9368):**

  ```lm2
  os.thread\apr\threadkey_private_create(input_key input_dest input_cont)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/threadpriv.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=en#line-23)
  - [netware/threadpriv.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=en#line-20)
  - [os2/threadpriv.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=en#line-25)
  - [unix/threadpriv.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=en#line-24)
  - [win32/threadpriv.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=en#line-24)

  </details>

  Source: [apr_thread_proc.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-340) · [LMX adapter: os.lm2:9358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9358) · [apr_thread_proc.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-346) · [LMX adapter: os.lm2:9358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9358)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7b179646dba6cb5d).

  <a id="reading-method-capi_7b179646dba6cb5d"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\threadkey_private_delete`](../../docs/core_catalog/bindings/os.lm2#L9890)

  Free the thread private memory

  **Call shape [`apr_threadkey_private_delete`](../../docs/core_catalog/bindings/os.lm2#L9890):**

  ```lm2
  os.thread\apr\threadkey_private_delete(input_key)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/threadpriv.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=en#line-134)
  - [netware/threadpriv.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=en#line-61)
  - [os2/threadpriv.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=en#line-51)
  - [unix/threadpriv.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=en#line-65)
  - [win32/threadpriv.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=en#line-59)

  </details>

  Source: [apr_thread_proc.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-366) · [LMX adapter: os.lm2:9884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9884) · [apr_thread_proc.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-370) · [LMX adapter: os.lm2:9884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9884)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7d1f8af118e375d1).

  <a id="reading-method-capi_7d1f8af118e375d1"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\threadkey_private_get`](../../docs/core_catalog/bindings/os.lm2#L9174)

  Get a pointer to the thread private memory

  **Call shape [`apr_threadkey_private_get`](../../docs/core_catalog/bindings/os.lm2#L9174):**

  ```lm2
  os.thread\apr\threadkey_private_get(input_new_mem input_key)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/threadpriv.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=en#line-47)
  - [netware/threadpriv.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=en#line-38)
  - [os2/threadpriv.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=en#line-39)
  - [unix/threadpriv.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=en#line-40)
  - [win32/threadpriv.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=en#line-41)

  </details>

  Source: [apr_thread_proc.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-350) · [LMX adapter: os.lm2:9166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9166) · [apr_thread_proc.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-355) · [LMX adapter: os.lm2:9166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9166)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_970c41216e7f1c24).

  <a id="reading-method-capi_970c41216e7f1c24"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\threadkey_private_set`](../../docs/core_catalog/bindings/os.lm2#L8647)

  Set the data to be stored in thread private memory

  **Call shape [`apr_threadkey_private_set`](../../docs/core_catalog/bindings/os.lm2#L8647):**

  ```lm2
  os.thread\apr\threadkey_private_set(input_priv input_key)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/threadpriv.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=en#line-79)
  - [netware/threadpriv.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=en#line-50)
  - [os2/threadpriv.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=en#line-45)
  - [unix/threadpriv.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=en#line-52)
  - [win32/threadpriv.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=en#line-50)

  </details>

  Source: [apr_thread_proc.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-358) · [LMX adapter: os.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8639) · [apr_thread_proc.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-363) · [LMX adapter: os.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8639)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1c58d2c71405ed84).

  <a id="reading-method-capi_1c58d2c71405ed84"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\tss_create`](../../docs/core_catalog/bindings/os.lm2#L13010)

  Create a thread-specific storage.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`tss_create`](../../docs/core_catalog/bindings/os.lm2#L13010):**

  ```lm2
  os.thread\tinycthread\tss_create(input_key input_dtor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The destructor function is not supported under Windows. If `dtor` is
  not NULL when calling this function under Windows, the function will fail
  and return `thrd_error`.

  </details>

  **C implementation:** [tinycthread.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-515)

  Source: [tinycthread.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-400) · [LMX adapter: os.lm2:13001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13001) · [tinycthread.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-410) · [LMX adapter: os.lm2:13001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13001)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_f5f067a9a75ec3c2).

  <a id="reading-method-capi_f5f067a9a75ec3c2"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

  <a id="scenario-more_systems_thread_local_slot"></a>
  **Keep context in a thread-local slot**

  Create a thread-local storage key and associate it with a counter’s address. Such a slot lets helper code find the current thread’s context.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/systems_tinycthread.lm2"

  MoreSystemsThreadLocalSlot:
      return: int
      run:
          key :os.thread\tinycthread\tss_t
          counter :int 42
          standard.assert(os.thread\tinycthread\tss_create(@key 0) = systems_tinycthread.thrd_success())
          standard.assert(os.thread\tinycthread\tss_get(key) = 0)
          standard.assert(os.thread\tinycthread\tss_set(key @counter) = systems_tinycthread.thrd_success())
          saved :@int os.thread\tinycthread\tss_get(key)
          standard.assert(saved = @counter && saved[0] = 42)
          standard.assert(os.thread\tinycthread\tss_set(key 0) = systems_tinycthread.thrd_success())
          standard.assert(os.thread\tinycthread\tss_get(key) = 0)
          os.thread\tinycthread\tss_delete(key)
          standard.puts("thread-local slot: 42, then empty")
          return: 0
  ```

  Reading the slot returns the same address and the value 42. Clearing it leaves an empty slot; deleting the key does not free the counter.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_thread_local_slot.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_thread_local_slot.lm3&lang=en&ref=main#line-1)

- [`os.thread\tss_delete`](../../docs/core_catalog/bindings/os.lm2#L13181)

  Delete a thread-specific storage. The function releases any resources used by the given thread-specific storage.

  **Call shape [`tss_delete`](../../docs/core_catalog/bindings/os.lm2#L13181):**

  ```lm2
  os.thread\tinycthread\tss_delete(input_key)
  ```

  **C implementation:** [tinycthread.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-537)

  Source: [tinycthread.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-412) · [LMX adapter: os.lm2:13176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13176) · [tinycthread.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-417) · [LMX adapter: os.lm2:13176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13176)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_3dc0631076aa5509).

  <a id="reading-method-capi_3dc0631076aa5509"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\tss_get`](../../docs/core_catalog/bindings/os.lm2#L13172)

  Get the value for a thread-specific storage.

  **Result:** The value for the current thread held in the given thread-specific
  storage.

  **Call shape [`tss_get`](../../docs/core_catalog/bindings/os.lm2#L13172):**

  ```lm2
  os.thread\tinycthread\tss_get(input_key)
  ```

  **C implementation:** [tinycthread.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-546)

  Source: [tinycthread.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-419) · [LMX adapter: os.lm2:13165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13165) · [tinycthread.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-424) · [LMX adapter: os.lm2:13165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13165)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_93e89d85a219885b).

  <a id="reading-method-capi_93e89d85a219885b"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\tss_set`](../../docs/core_catalog/bindings/os.lm2#L13040)

  Set the value for a thread-specific storage.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`tss_set`](../../docs/core_catalog/bindings/os.lm2#L13040):**

  ```lm2
  os.thread\tinycthread\tss_set(input_key input_val)
  ```

  **C implementation:** [tinycthread.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-555)

  Source: [tinycthread.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-426) · [LMX adapter: os.lm2:13031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13031) · [tinycthread.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-433) · [LMX adapter: os.lm2:13031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13031)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_1647d13164c4813b).

  <a id="reading-method-capi_1647d13164c4813b"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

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

- [`os.thread\CreateThread`](../../docs/core_catalog/bindings/os.lm2#L12094)

  Create a new thread with a default stack size.

  **Result:** an opaque pointer to the new thread object on success, NULL if the
  new thread could not be created; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateThread`](../../docs/core_catalog/bindings/os.lm2#L12094):**

  ```lm2
  os.thread\sdl\CreateThread(input_fn input_name input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a convenience function, equivalent to calling
  SDL_CreateThreadWithProperties with the following properties set:

  - `SDL_PROP_THREAD_CREATE_ENTRY_FUNCTION_POINTER`: `fn`
  - `SDL_PROP_THREAD_CREATE_NAME_STRING`: `name`
  - `SDL_PROP_THREAD_CREATE_USERDATA_POINTER`: `data`

  Note that this "function" is actually a macro that calls an internal
  function with two extra parameters not listed here; they are hidden through
  preprocessor macros and are needed to support various C runtimes at the
  point of the function call. Language bindings that aren't using the C
  headers will need to deal with this.

  Usually, apps should just call this function the same way on every platform
  and let the macros hide the details.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateThreadWithProperties
  sa: SDL_WaitThread

  </details>

  Source: [SDL_thread.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-185) · [LMX adapter: os.lm2:12082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12082) · [SDL_thread.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-218) · [LMX adapter: os.lm2:12082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12082)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d0d9a6c826722703).

  <a id="reading-method-capi_d0d9a6c826722703"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\CreateThreadRuntime`](../../docs/core_catalog/bindings/os.lm2#L12114)

  The actual entry point for SDL_CreateThread.

  **Result:** an opaque pointer to the new thread object on success, NULL if the
  new thread could not be created; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateThreadRuntime`](../../docs/core_catalog/bindings/os.lm2#L12114):**

  ```lm2
  os.thread\sdl\CreateThreadRuntime(input_fn input_name input_data input_pfnBeginThread input_pfnEndThread)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_thread.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-413)

  Source: [SDL_thread.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-324) · [LMX adapter: os.lm2:12099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12099) · [SDL_thread.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-340) · [LMX adapter: os.lm2:12099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12099)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5674eb5b53a84fb7).

  <a id="reading-method-capi_5674eb5b53a84fb7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\CreateThreadWithProperties`](../../docs/core_catalog/bindings/os.lm2#L12037)

  Create a new thread with with the specified properties.

  **Result:** an opaque pointer to the new thread object on success, NULL if the
  new thread could not be created; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateThreadWithProperties`](../../docs/core_catalog/bindings/os.lm2#L12037):**

  ```lm2
  os.thread\sdl\CreateThreadWithProperties(input_props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These are the supported properties:

  - `SDL_PROP_THREAD_CREATE_ENTRY_FUNCTION_POINTER`: an SDL_ThreadFunction
  value that will be called at the start of the new thread's life.
  Required.
  - `SDL_PROP_THREAD_CREATE_NAME_STRING`: the name of the new thread, which
  might be available to debuggers. Optional, defaults to NULL.
  - `SDL_PROP_THREAD_CREATE_USERDATA_POINTER`: an arbitrary app-defined
  pointer, which is passed to the entry function on the new thread, as its
  only parameter. Optional, defaults to NULL.
  - `SDL_PROP_THREAD_CREATE_STACKSIZE_NUMBER`: the size, in bytes, of the new
  thread's stack. Optional, defaults to 0 (system-defined default).

  SDL makes an attempt to report `SDL_PROP_THREAD_CREATE_NAME_STRING` to the
  system, so that debuggers can display it. Not all platforms support this.

  Thread naming is a little complicated: Most systems have very small limits
  for the string length (Haiku has 32 bytes, Linux currently has 16, Visual
  C++ 6.0 has _nine_!), and possibly other arbitrary rules. You'll have to
  see what happens with your system's debugger. The name should be UTF-8 (but
  using the naming limits of C identifiers is a better bet). There are no
  requirements for thread naming conventions, so long as the string is
  null-terminated UTF-8, but these guidelines are helpful in choosing a name:

  https://stackoverflow.com/questions/149932/naming-conventions-for-threads

  If a system imposes requirements, SDL will try to munge the string for it
  (truncate, etc), but the original string contents will be available from
  SDL_GetThreadName().

  The size (in bytes) of the new stack can be specified with
  `SDL_PROP_THREAD_CREATE_STACKSIZE_NUMBER`. Zero means "use the system
  default" which might be wildly different between platforms. x86 Linux
  generally defaults to eight megabytes, an embedded device might be a few
  kilobytes instead. You generally need to specify a stack that is a multiple
  of the system's page size (in many cases, this is 4 kilobytes, but check
  your system documentation).

  Note that this "function" is actually a macro that calls an internal
  function with two extra parameters not listed here; they are hidden through
  preprocessor macros and are needed to support various C runtimes at the
  point of the function call. Language bindings that aren't using the C
  headers will need to deal with this.

  The actual symbol in SDL is `SDL_CreateThreadWithPropertiesRuntime`, so
  there is no symbol clash, but trying to load an SDL shared library and look
  for "SDL_CreateThreadWithProperties" will fail.

  Usually, apps should just call this function the same way on every platform
  and let the macros hide the details.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateThread
  sa: SDL_WaitThread

  </details>

  Source: [SDL_thread.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-220) · [LMX adapter: os.lm2:12029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12029) · [SDL_thread.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-286) · [LMX adapter: os.lm2:12029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12029)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_584b9a7e923f5630).

  <a id="reading-method-capi_584b9a7e923f5630"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\CreateThreadWithPropertiesRuntime`](../../docs/core_catalog/bindings/os.lm2#L12077)

  The actual entry point for SDL_CreateThreadWithProperties.

  **Result:** an opaque pointer to the new thread object on success, NULL if the
  new thread could not be created; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateThreadWithPropertiesRuntime`](../../docs/core_catalog/bindings/os.lm2#L12077):**

  ```lm2
  os.thread\sdl\CreateThreadWithPropertiesRuntime(input_props input_pfnBeginThread input_pfnEndThread)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_thread.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-354)

  Source: [SDL_thread.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-342) · [LMX adapter: os.lm2:12066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12066) · [SDL_thread.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-356) · [LMX adapter: os.lm2:12066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12066)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc9386a2505a8c52).

  <a id="reading-method-capi_dc9386a2505a8c52"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\DetachThread`](../../docs/core_catalog/bindings/os.lm2#L12755)

  Let a thread clean up on exit without intervention.

  **Call shape [`SDL_DetachThread`](../../docs/core_catalog/bindings/os.lm2#L12755):**

  ```lm2
  os.thread\sdl\DetachThread(input_thread)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A thread may be "detached" to signify that it should not remain until
  another thread has called SDL_WaitThread() on it. Detaching a thread is
  useful for long-running threads that nothing needs to synchronize with or
  further manage. When a detached thread is done, it simply goes away.

  There is no way to recover the return code of a detached thread. If you
  need this, don't detach the thread and instead use SDL_WaitThread().

  Once a thread is detached, you should usually assume the SDL_Thread isn't
  safe to reference again, as it will become invalid immediately upon the
  detached thread's exit, instead of remaining until someone has called
  SDL_WaitThread() to finally clean it up. As such, don't detach the same
  thread more than once.

  If a thread has already exited when passed to SDL_DetachThread(), it will
  stop waiting for a call to SDL_WaitThread() and clean up immediately. It is
  not safe to detach a thread that might be used with SDL_WaitThread().

  You may not call SDL_WaitThread() on a thread that has been detached. Use
  either that function or this one, but not both, or behavior is undefined.

  It is safe to pass NULL to this function; it is a no-op.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateThread
  sa: SDL_WaitThread

  </details>

  **C implementation:** [SDL_thread.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-495)

  Source: [SDL_thread.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-489) · [LMX adapter: os.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12749) · [SDL_thread.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-525) · [LMX adapter: os.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12749)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a5651f0de1b898d).

  <a id="reading-method-capi_3a5651f0de1b898d"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\GetCurrentThreadID`](../../docs/core_catalog/bindings/os.lm2#L12382)

  Get the thread identifier for the current thread.

  **Result:** the ID of the current thread.

  **Call shape [`SDL_GetCurrentThreadID`](../../docs/core_catalog/bindings/os.lm2#L12382):**

  ```lm2
  os.thread\sdl\GetCurrentThreadID()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This thread identifier is as reported by the underlying operating system.
  If SDL is running on a platform that does not support threads the return
  value will always be zero.

  This function also returns a valid thread ID when called from the main
  thread.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetThreadID

  </details>

  <details>
  <summary>C implementation — source variants (7)</summary>

  - [generic/SDL_systhread.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_systhread.c&lang=en#line-39)
  - [n3ds/SDL_systhread.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_systhread.c&lang=en#line-96)
  - [ps2/SDL_systhread.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_systhread.c&lang=en#line-109)
  - [psp/SDL_systhread.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_systhread.c&lang=en#line-80)
  - [pthread/SDL_systhread.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_systhread.c&lang=en#line-183)
  - [vita/SDL_systhread.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_systhread.c&lang=en#line-100)
  - [windows/SDL_systhread.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_systhread.c&lang=en#line-165)

  </details>

  Source: [SDL_thread.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-380) · [LMX adapter: os.lm2:12375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12375) · [SDL_thread.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-398) · [LMX adapter: os.lm2:12375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12375)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5610a5532ff0f9a7).

  <a id="reading-method-capi_5610a5532ff0f9a7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\GetThreadID`](../../docs/core_catalog/bindings/os.lm2#L12723)

  Get the thread identifier for the specified thread.

  **Result:** the ID of the specified thread, or the ID of the current thread if
  `thread` is NULL.

  **Call shape [`SDL_GetThreadID`](../../docs/core_catalog/bindings/os.lm2#L12723):**

  ```lm2
  os.thread\sdl\GetThreadID(input_thread)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This thread identifier is as reported by the underlying operating system.
  If SDL is running on a platform that does not support threads the return
  value will always be zero.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetCurrentThreadID

  </details>

  **C implementation:** [SDL_thread.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-440)

  Source: [SDL_thread.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-400) · [LMX adapter: os.lm2:12716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12716) · [SDL_thread.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-417) · [LMX adapter: os.lm2:12716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12716)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7da802f46de56536).

  <a id="reading-method-capi_7da802f46de56536"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\GetThreadName`](../../docs/core_catalog/bindings/os.lm2#L12745)

  Get the thread name as it was specified in SDL_CreateThread().

  **Result:** a pointer to a UTF-8 string that names the specified thread, or
  NULL if it doesn't have a name.

  **Call shape [`SDL_GetThreadName`](../../docs/core_catalog/bindings/os.lm2#L12745):**

  ```lm2
  os.thread\sdl\GetThreadName(input_thread)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_thread.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-454)

  Source: [SDL_thread.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-367) · [LMX adapter: os.lm2:12738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12738) · [SDL_thread.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-378) · [LMX adapter: os.lm2:12738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12738)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a39918e85130b1a).

  <a id="reading-method-capi_4a39918e85130b1a"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\GetThreadState`](../../docs/core_catalog/bindings/os.lm2#L12734)

  Get the current state of a thread.

  **Result:** the current state of a thread, or SDL_THREAD_UNKNOWN if the thread
  isn't valid.

  **Call shape [`SDL_GetThreadState`](../../docs/core_catalog/bindings/os.lm2#L12734):**

  ```lm2
  os.thread\sdl\GetThreadState(input_thread)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ThreadState

  </details>

  **C implementation:** [SDL_thread.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-486)

  Source: [SDL_thread.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-474) · [LMX adapter: os.lm2:12727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12727) · [SDL_thread.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-487) · [LMX adapter: os.lm2:12727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12727)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c87920c246930bb).

  <a id="reading-method-capi_9c87920c246930bb"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\SetCurrentThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L12049)

  Set the priority for the current thread.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetCurrentThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L12049):**

  ```lm2
  os.thread\sdl\SetCurrentThreadPriority(input_priority)
  ```

  <a id="worked-capi_c2d2b66f39be5f7a"></a>
  **LMX example · `SDL_SetCurrentThreadPriority`**

  Restore the calling thread to SDL_THREAD_PRIORITY_NORMAL.

  ```lm2
  NormalPriority:
      return: native_bool
      run:
          priority :os.thread\sdl\SDL_ThreadPriority 1
          return: os.thread\sdl\SetCurrentThreadPriority(priority)
  ```

  True confirms the change. Use SDL_GetError for details on failure.

  <details>
  <summary>Details from the library documentation</summary>

  Note that some platforms will not let you alter the priority (or at least,
  promote the thread to a higher priority) at all, and some require you to be
  an administrator account. Be prepared for this to fail.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_thread.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-463)

  Source: [SDL_thread.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-419) · [LMX adapter: os.lm2:12042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12042) · [SDL_thread.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-434) · [LMX adapter: os.lm2:12042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12042)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2d2b66f39be5f7a).

  <a id="reading-method-capi_c2d2b66f39be5f7a"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\WaitThread`](../../docs/core_catalog/bindings/os.lm2#L12342)

  Wait for a thread to finish.

  **Call shape [`SDL_WaitThread`](../../docs/core_catalog/bindings/os.lm2#L12342):**

  ```lm2
  os.thread\sdl\WaitThread(input_thread input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Threads that haven't been detached will remain until this function cleans
  them up. Not doing so is a resource leak.

  Once a thread has been cleaned up through this function, the SDL_Thread
  that references it becomes invalid and should not be referenced again. As
  such, only one thread may call SDL_WaitThread() on another.

  The return code from the thread function is placed in the area pointed to
  by `status`, if `status` is not NULL.

  You may not wait on a thread that has been used in a call to
  SDL_DetachThread(). Use either that function or this one, but not both, or
  behavior is undefined.

  It is safe to pass a NULL thread to this function; it is a no-op.

  Note that the thread pointer is freed by this function and is not valid
  afterward.

  threadsafety: It is safe to call this function from any thread, but only a
  single thread can wait any specific thread to finish.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateThread
  sa: SDL_DetachThread

  </details>

  **C implementation:** [SDL_thread.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-468)

  Source: [SDL_thread.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-436) · [LMX adapter: os.lm2:12333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12333) · [SDL_thread.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_thread.h&lang=en#line-472) · [LMX adapter: os.lm2:12333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12333)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e59bc1e1d5f7f384).

  <a id="reading-method-capi_e59bc1e1d5f7f384"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_create`](../../docs/core_catalog/bindings/os.lm2#L9340)

  Create a new thread of execution

  **Call shape [`apr_thread_create`](../../docs/core_catalog/bindings/os.lm2#L9340):**

  ```lm2
  os.thread\apr\thread_create(input_new_thread input_attr input_func input_data input_cont)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-71)
  - [netware/thread.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-73)
  - [os2/thread.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-77)
  - [unix/thread.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-145)
  - [win32/thread.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-82)

  </details>

  Source: [apr_thread_proc.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-259) · [LMX adapter: os.lm2:9326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9326) · [apr_thread_proc.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-267) · [LMX adapter: os.lm2:9326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9326)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6b17f758e8e883ed).

  <a id="reading-method-capi_6b17f758e8e883ed"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_data_get`](../../docs/core_catalog/bindings/os.lm2#L9146)

  Return user data associated with the current thread.

  **Call shape [`apr_thread_data_get`](../../docs/core_catalog/bindings/os.lm2#L9146):**

  ```lm2
  os.thread\apr\thread_data_get(input_data input_key input_thread)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-165)
  - [netware/thread.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-186)
  - [os2/thread.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-203)
  - [unix/thread.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-266)
  - [win32/thread.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-196)

  </details>

  Source: [apr_thread_proc.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-320) · [LMX adapter: os.lm2:9136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9136) · [apr_thread_proc.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-326) · [LMX adapter: os.lm2:9136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9136)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5a67951d8b140ad3).

  <a id="reading-method-capi_5a67951d8b140ad3"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_data_set`](../../docs/core_catalog/bindings/os.lm2#L8617)

  Set user data associated with the current thread.

  **Call shape [`apr_thread_data_set`](../../docs/core_catalog/bindings/os.lm2#L8617):**

  ```lm2
  os.thread\apr\thread_data_set(input_data input_key input_cleanup input_thread)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-170)
  - [netware/thread.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-198)
  - [os2/thread.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-210)
  - [unix/thread.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-272)
  - [win32/thread.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-202)

  </details>

  Source: [apr_thread_proc.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-329) · [LMX adapter: os.lm2:8605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8605) · [apr_thread_proc.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-336) · [LMX adapter: os.lm2:8605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8605)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5c70efbbafb566f7).

  <a id="reading-method-capi_5c70efbbafb566f7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_detach`](../../docs/core_catalog/bindings/os.lm2#L9867)

  detach a thread

  **Call shape [`apr_thread_detach`](../../docs/core_catalog/bindings/os.lm2#L9867):**

  ```lm2
  os.thread\apr\thread_detach(input_thd)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-151)
  - [netware/thread.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-181)
  - [os2/thread.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-160)
  - [unix/thread.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-230)
  - [win32/thread.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-171)

  </details>

  Source: [apr_thread_proc.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-314) · [LMX adapter: os.lm2:9861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9861) · [apr_thread_proc.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-318) · [LMX adapter: os.lm2:9861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9861)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_203b7ce3ab50e361).

  <a id="reading-method-capi_203b7ce3ab50e361"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_exit`](../../docs/core_catalog/bindings/os.lm2#L9093)

  stop the current thread

  **Call shape [`apr_thread_exit`](../../docs/core_catalog/bindings/os.lm2#L9093):**

  ```lm2
  os.thread\apr\thread_exit(input_thd input_retval)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-122)
  - [netware/thread.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-157)
  - [os2/thread.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-132)
  - [unix/thread.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-202)
  - [win32/thread.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-132)

  </details>

  Source: [apr_thread_proc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-272) · [LMX adapter: os.lm2:9085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9085) · [apr_thread_proc.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-277) · [LMX adapter: os.lm2:9085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9085)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_24d080d7da64b67d).

  <a id="reading-method-capi_24d080d7da64b67d"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_join`](../../docs/core_catalog/bindings/os.lm2#L9014)

  block until the desired thread stops executing.

  **Call shape [`apr_thread_join`](../../docs/core_catalog/bindings/os.lm2#L9014):**

  ```lm2
  os.thread\apr\thread_join(input_retval input_thd)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-131)
  - [netware/thread.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-166)
  - [os2/thread.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-141)
  - [unix/thread.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-211)
  - [win32/thread.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-146)

  </details>

  Source: [apr_thread_proc.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-280) · [LMX adapter: os.lm2:9006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9006) · [apr_thread_proc.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-285) · [LMX adapter: os.lm2:9006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9006)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d7b205692d049219).

  <a id="reading-method-capi_d7b205692d049219"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_yield`](../../docs/core_catalog/bindings/os.lm2#L9584)

  force the current thread to yield the processor

  **Call shape [`apr_thread_yield`](../../docs/core_catalog/bindings/os.lm2#L9584):**

  ```lm2
  os.thread\apr\thread_yield()
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-161)
  - [netware/thread.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-152)
  - [os2/thread.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-168)
  - [unix/thread.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-251)
  - [win32/thread.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-182)

  </details>

  Source: [apr_thread_proc.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-288) · [LMX adapter: os.lm2:9579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9579) · [apr_thread_proc.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-291) · [LMX adapter: os.lm2:9579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9579)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_762411f74a110ec3).

  <a id="reading-method-capi_762411f74a110ec3"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\threadattr_create`](../../docs/core_catalog/bindings/os.lm2#L9353)

  Create and initialize a new threadattr variable

  **Call shape [`apr_threadattr_create`](../../docs/core_catalog/bindings/os.lm2#L9353):**

  ```lm2
  os.thread\apr\threadattr_create(input_new_attr input_cont)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-20)
  - [netware/thread.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-24)
  - [os2/thread.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-27)
  - [unix/thread.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-40)
  - [win32/thread.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-31)

  </details>

  Source: [apr_thread_proc.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-214) · [LMX adapter: os.lm2:9345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9345) · [apr_thread_proc.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-219) · [LMX adapter: os.lm2:9345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9345)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0360965bfc86e0de).

  <a id="reading-method-capi_0360965bfc86e0de"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\threadattr_detach_get`](../../docs/core_catalog/bindings/os.lm2#L9879)

  Get the detach state for this threadattr.

  **Result:** APR_DETACH if threads are to be detached, or APR_NOTDETACH
  if threads are to be joinable.

  **Call shape [`apr_threadattr_detach_get`](../../docs/core_catalog/bindings/os.lm2#L9879):**

  ```lm2
  os.thread\apr\threadattr_detach_get(input_attr)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-45)
  - [netware/thread.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-47)
  - [os2/thread.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-51)
  - [unix/thread.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-90)
  - [win32/thread.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-55)

  </details>

  Source: [apr_thread_proc.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-230) · [LMX adapter: os.lm2:9872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9872) · [apr_thread_proc.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-236) · [LMX adapter: os.lm2:9872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9872)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4f581a6bcc874e5f).

  <a id="reading-method-capi_4f581a6bcc874e5f"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\threadattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L9106)

  Set if newly created threads should be created in detached state.

  **Call shape [`apr_threadattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L9106):**

  ```lm2
  os.thread\apr\threadattr_detach_set(input_attr input_on)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-35)
  - [netware/thread.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-41)
  - [os2/thread.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-43)
  - [unix/thread.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-67)
  - [win32/thread.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-48)

  </details>

  Source: [apr_thread_proc.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-222) · [LMX adapter: os.lm2:9098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9098) · [apr_thread_proc.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-227) · [LMX adapter: os.lm2:9098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9098)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_920e659408179403).

  <a id="reading-method-capi_920e659408179403"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_thread_create`](../../docs/core_catalog/bindings/os.lm2#L10583)

  **Call shape [`cute_thread_create`](../../docs/core_catalog/bindings/os.lm2#L10583):**

  ```lm2
  os.thread\cute_sync\cute_thread_create(input_func input_name input_udata)
  ```

  **Implementation in header — source variants:** [cute_sync.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-638) · [LMX adapter: os.lm2:10574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10574) · [cute_sync.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-792) · [LMX adapter: os.lm2:10574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10574) · [cute_sync.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1074) · [LMX adapter: os.lm2:10574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10574)

  Source: [cute_sync.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-150) · [LMX adapter: os.lm2:10574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10574)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_b69fbdd447c214db).

  <a id="reading-method-capi_b69fbdd447c214db"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_thread_detach`](../../docs/core_catalog/bindings/os.lm2#L10870)

  An optimization, meaning the thread will never have `cute_thread_wait` called on it. Useful for certain long-lived threads. It is invalid to call `cute_thread_wait` on a detached thread. It is invalid to call `cute_thread_wait` on a thread more than once. Please see this link for a longer description: https://wiki.libsdl.org/SDL3/SDL_DetachThread

  **Call shape [`cute_thread_detach`](../../docs/core_catalog/bindings/os.lm2#L10870):**

  ```lm2
  os.thread\cute_sync\cute_thread_detach(input_thread)
  ```

  **Implementation in header — source variants:** [cute_sync.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-643) · [LMX adapter: os.lm2:10862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10862) · [cute_sync.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-800) · [LMX adapter: os.lm2:10862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10862) · [cute_sync.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1093) · [LMX adapter: os.lm2:10862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10862)

  Source: [cute_sync.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-152) · [LMX adapter: os.lm2:10862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10862) · [cute_sync.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-159) · [LMX adapter: os.lm2:10862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10862)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_d6b36eff8e33b8ad).

  <a id="reading-method-capi_d6b36eff8e33b8ad"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_thread_get_id`](../../docs/core_catalog/bindings/os.lm2#L10845)

  **Call shape [`cute_thread_get_id`](../../docs/core_catalog/bindings/os.lm2#L10845):**

  ```lm2
  os.thread\cute_sync\cute_thread_get_id(input_thread)
  ```

  **Implementation in header — source variants:** [cute_sync.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-648) · [LMX adapter: os.lm2:10839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10839) · [cute_sync.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-805) · [LMX adapter: os.lm2:10839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10839) · [cute_sync.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1098) · [LMX adapter: os.lm2:10839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10839)

  Source: [cute_sync.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-160) · [LMX adapter: os.lm2:10839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10839)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_600144cc7da8077f).

  <a id="reading-method-capi_600144cc7da8077f"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_thread_id`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_9c76f3f12ee1686d)

  **Call form `cute_thread_id`:** C99 f() does not establish the argument contract

  **Implementation in header — source variants:** [cute_sync.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-653) · [LMX description: bundles_extra_cute_sync.lmx:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-86) · [cute_sync.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-810) · [LMX description: bundles_extra_cute_sync.lmx:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-86) · [cute_sync.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1103) · [LMX description: bundles_extra_cute_sync.lmx:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-86)

  Source: [cute_sync.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-161) · [LMX description: bundles_extra_cute_sync.lmx:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-86)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_9c76f3f12ee1686d).

  <a id="reading-method-capi_9c76f3f12ee1686d"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_thread_wait`](../../docs/core_catalog/bindings/os.lm2#L10858)

  Waits until the thread exits (unless it has already exited), and returns the thread's return code. Unless the thread was detached, this function must be used, otherwise it is considered a leak to leave an thread hanging around (even if it finished execution and returned).

  **Call shape [`cute_thread_wait`](../../docs/core_catalog/bindings/os.lm2#L10858):**

  ```lm2
  os.thread\cute_sync\cute_thread_wait(input_thread)
  ```

  **Implementation in header — source variants:** [cute_sync.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-658) · [LMX adapter: os.lm2:10849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10849) · [cute_sync.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-815) · [LMX adapter: os.lm2:10849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10849) · [cute_sync.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1108) · [LMX adapter: os.lm2:10849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10849)

  Source: [cute_sync.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-163) · [LMX adapter: os.lm2:10849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10849) · [cute_sync.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-169) · [LMX adapter: os.lm2:10849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10849)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_def9e8b0c15c1ce1).

  <a id="reading-method-capi_def9e8b0c15c1ce1"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_current_id`](../../docs/core_catalog/bindings/os.lm2#L11357)

  **Call shape [`gb_thread_current_id`](../../docs/core_catalog/bindings/os.lm2#L11357):**

  ```lm2
  os.thread\gb\thread_current_id()
  ```

  **Implementation in header:** [gb.h:4742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4742) · [LMX adapter: os.lm2:11352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11352)

  Source: [gb.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-994) · [LMX adapter: os.lm2:11352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11352)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c4106ad4f180cac5).

  <a id="reading-method-capi_c4106ad4f180cac5"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_destroy`](../../docs/core_catalog/bindings/os.lm2#L11540)

  **Call shape [`gb_thread_destroy`](../../docs/core_catalog/bindings/os.lm2#L11540):**

  ```lm2
  os.thread\gb\thread_destroy(input_t)
  ```

  **Implementation in header:** [gb.h:4670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4670) · [LMX adapter: os.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11536)

  Source: [gb.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-989) · [LMX adapter: os.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11536)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c451c028a1dffd84).

  <a id="reading-method-capi_c451c028a1dffd84"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_init`](../../docs/core_catalog/bindings/os.lm2#L11545)

  **Call shape [`gb_thread_init`](../../docs/core_catalog/bindings/os.lm2#L11545):**

  ```lm2
  os.thread\gb\thread_init(input_t)
  ```

  **Implementation in header:** [gb.h:4660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4660) · [LMX adapter: os.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11536)

  Source: [gb.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-988) · [LMX adapter: os.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11536)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e129f5d1501a8684).

  <a id="reading-method-capi_e129f5d1501a8684"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_is_running`](../../docs/core_catalog/bindings/os.lm2#L11560)

  **Call shape [`gb_thread_is_running`](../../docs/core_catalog/bindings/os.lm2#L11560):**

  ```lm2
  os.thread\gb\thread_is_running(input_t)
  ```

  **Implementation in header:** [gb.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4740) · [LMX adapter: os.lm2:11555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11555)

  Source: [gb.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-993) · [LMX adapter: os.lm2:11555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11555)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_56245a4511cc5950).

  <a id="reading-method-capi_56245a4511cc5950"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\gb\thread_join`](../../docs/core_catalog/bindings/os.lm2#L11550)

  **Call shape [`gb_thread_join`](../../docs/core_catalog/bindings/os.lm2#L11550):**

  ```lm2
  os.thread\gb\thread_join(input_t)
  ```

  **Implementation in header:** [gb.h:4726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4726) · [LMX adapter: os.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11536)

  Source: [gb.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-992) · [LMX adapter: os.lm2:11536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11536)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9d3e630736e28ebd).

  <a id="reading-method-capi_9d3e630736e28ebd"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_set_name`](../../docs/core_catalog/bindings/os.lm2#L11320)

  **Call shape [`gb_thread_set_name`](../../docs/core_catalog/bindings/os.lm2#L11320):**

  ```lm2
  os.thread\gb\thread_set_name(input_t input_name)
  ```

  **Implementation in header:** [gb.h:4768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4768) · [LMX adapter: os.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11314)

  Source: [gb.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-995) · [LMX adapter: os.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11314)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3382350793807fd4).

  <a id="reading-method-capi_3382350793807fd4"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_start`](../../docs/core_catalog/bindings/os.lm2#L11333)

  **Call shape [`gb_thread_start`](../../docs/core_catalog/bindings/os.lm2#L11333):**

  ```lm2
  os.thread\gb\thread_start(input_t input_proc input_data)
  ```

  **Implementation in header:** [gb.h:4697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4697) · [LMX adapter: os.lm2:11325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325)

  Source: [gb.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-990) · [LMX adapter: os.lm2:11325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_00f653f7179684a1).

  <a id="reading-method-capi_00f653f7179684a1"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_start_with_stack`](../../docs/core_catalog/bindings/os.lm2#L11348)

  **Call shape [`gb_thread_start_with_stack`](../../docs/core_catalog/bindings/os.lm2#L11348):**

  ```lm2
  os.thread\gb\thread_start_with_stack(input_t input_proc input_data input_stack_size)
  ```

  **Implementation in header:** [gb.h:4699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4699) · [LMX adapter: os.lm2:11338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11338)

  Source: [gb.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-991) · [LMX adapter: os.lm2:11338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11338)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f0d66d3c25dc4cd0).

  <a id="reading-method-capi_f0d66d3c25dc4cd0"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thrd_create`](../../docs/core_catalog/bindings/os.lm2#L12996)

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

  Example license — Zlib.

  **Call shape [`thrd_create`](../../docs/core_catalog/bindings/os.lm2#L12996):**

  ```lm2
  os.thread\tinycthread\thrd_create(input_thr input_func input_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: A thread’s identifier may be reused for a different thread once the
  original thread has exited and either been detached or joined to another
  thread.

  </details>

  **C implementation:** [tinycthread.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-355)

  Source: [tinycthread.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-324) · [LMX adapter: os.lm2:12984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12984) · [tinycthread.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-336) · [LMX adapter: os.lm2:12984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12984)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_2c3107e411f68857).

  <a id="reading-method-capi_2c3107e411f68857"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thrd_current`](../../docs/core_catalog/bindings/os.lm2#L13051)

  Identify the calling thread.

  **Result:** The identifier of the calling thread.

  **Call shape [`thrd_current`](../../docs/core_catalog/bindings/os.lm2#L13051):**

  ```lm2
  os.thread\tinycthread\thrd_current()
  ```

  **C implementation:** [tinycthread.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-387)

  Source: [tinycthread.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-338) · [LMX adapter: os.lm2:13044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13044) · [tinycthread.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-341) · [LMX adapter: os.lm2:13044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13044)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_0fb1f069aa7ff255).

  <a id="reading-method-capi_0fb1f069aa7ff255"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thrd_detach`](../../docs/core_catalog/bindings/os.lm2#L13160)

  NOT YET IMPLEMENTED.

  **Call shape [`thrd_detach`](../../docs/core_catalog/bindings/os.lm2#L13160):**

  ```lm2
  os.thread\tinycthread\thrd_detach(input_thr)
  ```

  **C implementation:** [tinycthread.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-396)

  Source: [tinycthread.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-343) · [LMX adapter: os.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13154) · [tinycthread.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-345) · [LMX adapter: os.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13154)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_55d276627c6d821b).

  <a id="reading-method-capi_55d276627c6d821b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thrd_equal`](../../docs/core_catalog/bindings/os.lm2#L13150)

  Compare two thread identifiers. The function determines if two thread identifiers refer to the same thread.

  **Result:** Zero if the two thread identifiers refer to different threads.
  Otherwise a nonzero value is returned.

  **Call shape [`thrd_equal`](../../docs/core_catalog/bindings/os.lm2#L13150):**

  ```lm2
  os.thread\tinycthread\thrd_equal(input_thr0 input_thr1)
  ```

  **C implementation:** [tinycthread.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-403)

  Source: [tinycthread.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-347) · [LMX adapter: os.lm2:13142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13142) · [tinycthread.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-352) · [LMX adapter: os.lm2:13142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13142)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_dd46ba538bf8ad27).

  <a id="reading-method-capi_dd46ba538bf8ad27"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thrd_exit`](../../docs/core_catalog/bindings/os.lm2#L12899)

  Terminate execution of the calling thread.

  **Call shape [`thrd_exit`](../../docs/core_catalog/bindings/os.lm2#L12899):**

  ```lm2
  os.thread\tinycthread\thrd_exit(input_res)
  ```

  **C implementation:** [tinycthread.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-412)

  Source: [tinycthread.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-354) · [LMX adapter: os.lm2:12894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12894) · [tinycthread.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-357) · [LMX adapter: os.lm2:12894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12894)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_04aa9365a56af247).

  <a id="reading-method-capi_04aa9365a56af247"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thrd_join`](../../docs/core_catalog/bindings/os.lm2#L13026)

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

  Example license — Zlib.

  **Call shape [`thrd_join`](../../docs/core_catalog/bindings/os.lm2#L13026):**

  ```lm2
  os.thread\tinycthread\thrd_join(input_thr input_res)
  ```

  **C implementation:** [tinycthread.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-426)

  Source: [tinycthread.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-359) · [LMX adapter: os.lm2:13015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13015) · [tinycthread.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-368) · [LMX adapter: os.lm2:13015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13015)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_2f84f25e3140cbce).

  <a id="reading-method-capi_2f84f25e3140cbce"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

<a id="example-capi_dd46ba538bf8ad27"></a>
#### LMX example · `thrd_equal`

Compare the identities of a running owner thread and its worker using TinyCThread’s dedicated operation.

```lm2
SameThread:
    owner :os.thread\tinycthread\thrd_t
    worker :os.thread\tinycthread\thrd_t
    return: int
    run:
        return: os.thread\tinycthread\thrd_equal(owner worker)
```

Result 0 indicates distinct threads, regardless of the representation of their identifiers.

[`thrd_equal`](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_dd46ba538bf8ad27) · [Reference inputs](../../docs/core_catalog/bindings/systems_tinycthread.help.lm2#L52) · [Call check](../../docs/core_catalog/bindings/systems_tinycthread.help.lm2#L65)

**Practical examples**

- [Keep context in a thread-local slot](../../docs/core_catalog/bindings/help/systems_tinycthread.md#scenario-more_systems_thread_local_slot)

### Signals and handlers

A signal can be routed to a handler or have its blocking changed in the current context.

`signal_handler` is the callback to which APR passes a received signal number for handling in a dedicated signal thread.

- [`os.thread\setup_signal_thread`](../../docs/core_catalog/bindings/os.lm2#L9567)

  Setup the process for a single thread to be used for all signal handling.

  **Call shape [`apr_setup_signal_thread`](../../docs/core_catalog/bindings/os.lm2#L9567):**

  ```lm2
  os.thread\apr\setup_signal_thread()
  ```

  <a id="worked-capi_b3b9b225b1d9f692"></a>
  **LMX example · `apr_setup_signal_thread`**

  Call `setup_signal_thread` once and compare the status with the one expected for this case.

  ```lm2
  observed :os.thread\apr\apr_status_t os.thread\apr\setup_signal_thread()
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  <details>
  <summary>Details from the library documentation</summary>

  warning: This must be called before any threads are created

  </details>

  **C implementation — source variants:** [netware/signals.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=en#line-67) · [unix/signals.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-393)

  Source: [apr_thread_proc.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-807) · [LMX adapter: os.lm2:9561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9561) · [apr_thread_proc.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-811) · [LMX adapter: os.lm2:9561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9561)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b3b9b225b1d9f692).

  <a id="reading-method-capi_b3b9b225b1d9f692"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\signal_thread`](../../docs/core_catalog/bindings/os.lm2#L8536)

  Make the current thread listen for signals. This thread will loop forever, calling a provided function whenever it receives a signal. That functions should return 1 if the signal has been handled, 0 otherwise. In APR version 1.6 and ealier, SIGUSR2 was part of these ignored signals and thus was never passed in to the signal_handler. From APR 1.7 this is no more the case so SIGUSR2 can be handled in signal_handler and acted upon like the other asynchronous signals.

  **Call shape [`apr_signal_thread`](../../docs/core_catalog/bindings/os.lm2#L8536):**

  ```lm2
  os.thread\apr\signal_thread(input_signal_handler)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Synchronous signals like SIGABRT/SIGSEGV/SIGBUS/... are ignored by
  apr_signal_thread() and thus can't be waited by this function (they remain
  handled by the operating system or its native signals interface).

  </details>

  **C implementation:** [signals.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-313)

  Source: [apr_thread_proc.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-813) · [LMX adapter: os.lm2:8527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8527) · [apr_thread_proc.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-827) · [LMX adapter: os.lm2:8527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8527)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1d4abd801065e6ef).

  <a id="reading-method-capi_1d4abd801065e6ef"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

### One-time initialization

These operations coordinate shared initialization among participants.

`control` is the once control shared by calling threads; `func` executes once. `apr_thread_once_init` creates the control in pool `p`.

- [`os.thread\thread_once`](../../docs/core_catalog/bindings/os.lm2#L9080)

  Run the specified function one time, regardless of how many threads call it.

  **Call shape [`apr_thread_once`](../../docs/core_catalog/bindings/os.lm2#L9080):**

  ```lm2
  os.thread\apr\thread_once(input_control input_func)
  ```

  <a id="worked-capi_553093cfd65cd4d7"></a>
  **LMX example · `apr_thread_once`**

  Call `thread_once` once and compare the status with the one expected for this case.

  ```lm2
  observed :os.thread\apr\apr_status_t os.thread\apr\thread_once(control func)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-225)
  - [netware/thread.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-243)
  - [os2/thread.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-246)
  - [unix/thread.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-313)
  - [win32/thread.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-262)

  </details>

  Source: [apr_thread_proc.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-302) · [LMX adapter: os.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9070) · [apr_thread_proc.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-311) · [LMX adapter: os.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9070)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_553093cfd65cd4d7).

  <a id="reading-method-capi_553093cfd65cd4d7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_once_init`](../../docs/core_catalog/bindings/os.lm2#L9308)

  Initialize the control variable for apr_thread_once. If this isn't called, apr_initialize won't work.

  **Call shape [`apr_thread_once_init`](../../docs/core_catalog/bindings/os.lm2#L9308):**

  ```lm2
  os.thread\apr\thread_once_init(input_control input_p)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-209)
  - [netware/thread.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-236)
  - [os2/thread.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-234)
  - [unix/thread.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-303)
  - [win32/thread.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-255)

  </details>

  Source: [apr_thread_proc.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-293) · [LMX adapter: os.lm2:9300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9300) · [apr_thread_proc.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-299) · [LMX adapter: os.lm2:9300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9300)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3c7cbb51d4bdf87a).

  <a id="reading-method-capi_3c7cbb51d4bdf87a"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`attr` is the thread-attributes object; `guardsize` sets the guard area and `stacksize` the stack size. Both sizes are bytes.

- [`os.thread\threadattr_guardsize_set`](../../docs/core_catalog/bindings/os.lm2#L9119)

  Set the stack guard area size of newly created threads.

  **Call shape [`apr_threadattr_guardsize_set`](../../docs/core_catalog/bindings/os.lm2#L9119):**

  ```lm2
  os.thread\apr\threadattr_guardsize_set(input_attr input_guardsize)
  ```

  <a id="worked-capi_7abd52b8140a5e6c"></a>
  **LMX example · `apr_threadattr_guardsize_set`**

  Call `threadattr_guardsize_set` once and compare the status with the one expected for this case.

  ```lm2
  observed :os.thread\apr\apr_status_t os.thread\apr\threadattr_guardsize_set(attr guardsize)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  <details>
  <summary>Details from the library documentation</summary>

  note: Thread library implementations commonly use a "guard area"
  after each thread's stack which is not readable or writable such that
  stack overflows cause a segfault; this consumes e.g. 4K of memory
  and increases memory management overhead.  Setting the guard area
  size to zero hence trades off reliable behaviour on stack overflow
  for performance.

  </details>

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-59)
  - [netware/thread.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-61)
  - [os2/thread.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-63)
  - [unix/thread.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-120)
  - [win32/thread.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-69)

  </details>

  Source: [apr_thread_proc.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-246) · [LMX adapter: os.lm2:9111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9111) · [apr_thread_proc.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-256) · [LMX adapter: os.lm2:9111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9111)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7abd52b8140a5e6c).

  <a id="reading-method-capi_7abd52b8140a5e6c"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\threadattr_stacksize_set`](../../docs/core_catalog/bindings/os.lm2#L9131)

  Set the stack size of newly created threads.

  **Call shape [`apr_threadattr_stacksize_set`](../../docs/core_catalog/bindings/os.lm2#L9131):**

  ```lm2
  os.thread\apr\threadattr_stacksize_set(input_attr input_stacksize)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-53)
  - [netware/thread.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-54)
  - [os2/thread.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-56)
  - [unix/thread.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-104)
  - [win32/thread.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-62)

  </details>

  Source: [apr_thread_proc.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-238) · [LMX adapter: os.lm2:9123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9123) · [apr_thread_proc.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-243) · [LMX adapter: os.lm2:9123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9123)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6a03d3c14887632a).

  <a id="reading-method-capi_6a03d3c14887632a"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

### Timers and time

A timer schedules handling after an interval; time queries help determine the next step.

`time_point` specifies a sleep duration as a timespec: seconds and nanoseconds; `remaining` receives the unused duration on interruption. Thrd_yield takes no arguments.

- [`os.thread\thrd_sleep`](../../docs/core_catalog/bindings/os.lm2#L12950)

  Put the calling thread to sleep. Suspend execution of the calling thread.

  **Result:** 0 (zero) on successful sleep, or -1 if an interrupt occurred.

  **Call shape [`thrd_sleep`](../../docs/core_catalog/bindings/os.lm2#L12950):**

  ```lm2
  os.thread\tinycthread\thrd_sleep(input_time_point input_remaining)
  ```

  <a id="worked-capi_eda223a0470adaa0"></a>
  **LMX example · `thrd_sleep`**

  Compare the result of `thrd_sleep` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := os.thread\tinycthread\thrd_sleep(time_point remaining)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [tinycthread.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-459)

  Source: [tinycthread.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-370) · [LMX adapter: os.lm2:12939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12939) · [tinycthread.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-380) · [LMX adapter: os.lm2:12939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12939)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_eda223a0470adaa0).

  <a id="reading-method-capi_eda223a0470adaa0"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thrd_yield`](../../docs/core_catalog/bindings/os.lm2#L13060)

  Yield execution to another thread. Permit other threads to run, even if the current thread would ordinarily continue to run.

  **Call shape [`thrd_yield`](../../docs/core_catalog/bindings/os.lm2#L13060):**

  ```lm2
  os.thread\tinycthread\thrd_yield()
  ```

  **C implementation:** [tinycthread.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-506)

  Source: [tinycthread.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-382) · [LMX adapter: os.lm2:13054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13054) · [tinycthread.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-386) · [LMX adapter: os.lm2:13054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13054)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_79b424762d76bcdc).

  <a id="reading-method-capi_79b424762d76bcdc"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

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

- [`os.thread\CreateMutex`](../../docs/core_catalog/bindings/os.lm2#L12402)

  Create a new mutex.

  **Result:** the initialized and unlocked mutex or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateMutex`](../../docs/core_catalog/bindings/os.lm2#L12402):**

  ```lm2
  os.thread\sdl\CreateMutex()
  ```

  <a id="worked-capi_55d357ceb1608b70"></a>
  **LMX example · `SDL_CreateMutex`**

  Two threads update one counter. Create a mutex so they can take turns accessing it.

  ```lm2
  SharedAccess:
      return: @os.thread\sdl\SDL_Mutex
      run:
          return: os.thread\sdl\CreateMutex()
  ```

  Check the returned pointer. A new mutex starts unlocked. Destroy it with SDL_DestroyMutex once both threads are done.

  <details>
  <summary>Details from the library documentation</summary>

  All newly-created mutexes begin in the _unlocked_ state.

  Calls to SDL_LockMutex() will not return while the mutex is locked by
  another thread. See SDL_TryLockMutex() to attempt to lock without blocking.

  SDL mutexes are reentrant.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DestroyMutex
  sa: SDL_LockMutex
  sa: SDL_TryLockMutex
  sa: SDL_UnlockMutex

  </details>

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [generic/SDL_sysmutex.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=en#line-34)
  - [n3ds/SDL_sysmutex.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=en#line-29)
  - [psp/SDL_sysmutex.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=en#line-39)
  - [pthread/SDL_sysmutex.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=en#line-28)
  - [vita/SDL_sysmutex.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=en#line-35)
  - [windows/SDL_sysmutex.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=en#line-182)

  </details>

  Source: [SDL_mutex.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-298) · [LMX adapter: os.lm2:12395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12395) · [SDL_mutex.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-320) · [LMX adapter: os.lm2:12395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12395)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55d357ceb1608b70).

  <a id="reading-method-capi_55d357ceb1608b70"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\CreateRWLock`](../../docs/core_catalog/bindings/os.lm2#L12413)

  Create a new read/write lock.

  **Result:** the initialized and unlocked read/write lock or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_CreateRWLock`](../../docs/core_catalog/bindings/os.lm2#L12413):**

  ```lm2
  os.thread\sdl\CreateRWLock()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A read/write lock is useful for situations where you have multiple threads
  trying to access a resource that is rarely updated. All threads requesting
  a read-only lock will be allowed to run in parallel; if a thread requests a
  write lock, it will be provided exclusive access. This makes it safe for
  multiple threads to use a resource at the same time if they promise not to
  change it, and when it has to be changed, the rwlock will serve as a
  gateway to make sure those changes can be made safely.

  In the right situation, a rwlock can be more efficient than a mutex, which
  only lets a single thread proceed at a time, even if it won't be modifying
  the data.

  All newly-created read/write locks begin in the _unlocked_ state.

  Calls to SDL_LockRWLockForReading() and SDL_LockRWLockForWriting will not
  return while the rwlock is locked _for writing_ by another thread. See
  SDL_TryLockRWLockForReading() and SDL_TryLockRWLockForWriting() to attempt
  to lock without blocking.

  SDL read/write locks are only recursive for read-only locks! They are not
  guaranteed to be fair, or provide access in a FIFO manner! They are not
  guaranteed to favor writers. You may not lock a rwlock for both read-only
  and write access at the same time from the same thread (so you can't
  promote your read-only lock to a write lock without unlocking first).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DestroyRWLock
  sa: SDL_LockRWLockForReading
  sa: SDL_LockRWLockForWriting
  sa: SDL_TryLockRWLockForReading
  sa: SDL_TryLockRWLockForWriting
  sa: SDL_UnlockRWLock

  </details>

  **C implementation — source variants:** [SDL_sysrwlock.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=en#line-32) · [SDL_sysrwlock_srw.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=en#line-157)

  Source: [SDL_mutex.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-440) · [LMX adapter: os.lm2:12405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12405) · [SDL_mutex.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-482) · [LMX adapter: os.lm2:12405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12405)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6363dd894102b85d).

  <a id="reading-method-capi_6363dd894102b85d"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\global_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L9214)

  Re-open a mutex in a child process. This function must be called to maintain portability, even if the underlying lock mechanism does not require it.

  **Call shape [`apr_global_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L9214):**

  ```lm2
  os.thread\apr\global_mutex_child_init(input_mutex input_fname input_pool)
  ```

  **C implementation:** [global_mutex.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-82)

  Source: [apr_global_mutex.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-81) · [LMX adapter: os.lm2:9201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9201) · [apr_global_mutex.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-92) · [LMX adapter: os.lm2:9201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9201)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f694402fb04517e4).

  <a id="reading-method-capi_f694402fb04517e4"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\global_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9196)

  Create and initialize a mutex that can be used to synchronize both processes and threads.

  **Call shape [`apr_global_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9196):**

  ```lm2
  os.thread\apr\global_mutex_create(input_mutex input_fname input_mech input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create and initialize a mutex that can be used to synchronize both processes and threads.

  Note: There is considerable overhead in using this API if only cross-process or cross-thread mutual exclusion is required. See apr_proc_mutex.h and apr_thread_mutex.h for more specialized lock routines.

  warning: Check APR_HAS_foo_SERIALIZE defines to see if the platform supports
  APR_LOCK_foo.  Only APR_LOCK_DEFAULT is portable.

  </details>

  **C implementation:** [global_mutex.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-46)

  Source: [apr_global_mutex.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-51) · [LMX adapter: os.lm2:9179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9179) · [apr_global_mutex.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-76) · [LMX adapter: os.lm2:9179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9179)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_24327330ee56849b).

  <a id="reading-method-capi_24327330ee56849b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_mutex_create`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_976e1f48c0ed3e12)

  Creates an unlocked mutex.

  **Call form `cute_mutex_create`:** C99 f() does not establish the argument contract

  **Implementation in header — source variants:** [cute_sync.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-535) · [LMX description: bundles_extra_cute_sync.lmx:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-68) · [cute_sync.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-682) · [LMX description: bundles_extra_cute_sync.lmx:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-68) · [cute_sync.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-866) · [LMX description: bundles_extra_cute_sync.lmx:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-68)

  Source: [cute_sync.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-77) · [LMX description: bundles_extra_cute_sync.lmx:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-68) · [cute_sync.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-80) · [LMX description: bundles_extra_cute_sync.lmx:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-68)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_976e1f48c0ed3e12).

  <a id="reading-method-capi_976e1f48c0ed3e12"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\mutex_init`](../../docs/core_catalog/bindings/os.lm2#L11464)

  **Call shape [`gb_mutex_init`](../../docs/core_catalog/bindings/os.lm2#L11464):**

  ```lm2
  os.thread\gb\mutex_init(input_m)
  ```

  **Implementation in header:** [gb.h:4612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4612) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11455)

  Source: [gb.h:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-947) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11455)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_5991e23377880324).

  <a id="reading-method-capi_5991e23377880324"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9295)

  Create and initialize a mutex that can be used to synchronize threads.

  **Call shape [`apr_thread_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9295):**

  ```lm2
  os.thread\apr\thread_mutex_create(input_mutex input_flags input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Be cautious in using APR_THREAD_MUTEX_DEFAULT.  While this is the
  most optimal mutex based on a given platform's performance characteristics,
  it will behave as either a nested or an unnested lock.

  </details>

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread_mutex.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=en#line-42)
  - [netware/thread_mutex.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=en#line-33)
  - [os2/thread_mutex.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=en#line-37)
  - [unix/thread_mutex.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=en#line-37)
  - [win32/thread_mutex.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=en#line-42)

  </details>

  Source: [apr_thread_mutex.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=en#line-52) · [LMX adapter: os.lm2:9283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9283) · [apr_thread_mutex.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=en#line-67) · [LMX adapter: os.lm2:9283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9283)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dfc91ed87e6c0e90).

  <a id="reading-method-capi_dfc91ed87e6c0e90"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_rwlock_create`](../../docs/core_catalog/bindings/os.lm2#L9321)

  Create and initialize a read-write lock that can be used to synchronize threads.

  **Call shape [`apr_thread_rwlock_create`](../../docs/core_catalog/bindings/os.lm2#L9321):**

  ```lm2
  os.thread\apr\thread_rwlock_create(input_rwlock input_pool)
  ```

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [beos/thread_rwlock.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=en#line-53)
  - [netware/thread_rwlock.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=en#line-32)
  - [os2/thread_rwlock.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=en#line-33)
  - [unix/thread_rwlock.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-40)
  - [unix/thread_rwlock.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-142)
  - [win32/thread_rwlock.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=en#line-37)

  </details>

  Source: [apr_thread_rwlock.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=en#line-53) · [LMX adapter: os.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9313) · [apr_thread_rwlock.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=en#line-60) · [LMX adapter: os.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9313)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_437ba53d5061ce11).

  <a id="reading-method-capi_437ba53d5061ce11"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\mtx_init`](../../docs/core_catalog/bindings/os.lm2#L12966)

  Create a mutex object. `mtx_plain` for a simple non-recursive mutex `mtx_timed` for a non-recursive mutex that supports timeout `mtx_try` for a non-recursive mutex that supports test and return `mtx_plain` | `mtx_recursive` (same as `mtx_plain`, but recursive) `mtx_timed` | `mtx_recursive` (same as `mtx_timed`, but recursive) `mtx_try` | `mtx_recursive` (same as `mtx_try`, but recursive)

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`mtx_init`](../../docs/core_catalog/bindings/os.lm2#L12966):**

  ```lm2
  os.thread\tinycthread\mtx_init(input_mtx input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Standard, good-to-have defines

  </details>

  **C implementation:** [tinycthread.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-50)

  Source: [tinycthread.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-39) · [tinycthread.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-188) · [LMX adapter: os.lm2:12955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12955)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_c9ec46b33ddf0e4d).

  <a id="reading-method-capi_c9ec46b33ddf0e4d"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_rw_lock_create`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_5c534ed27f6792c0)

  Constructs an unlocked mutual exclusion read/write lock. The `rw` lock can safely sit on the stack.

  **Call form `cute_rw_lock_create`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_sync.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1144) · [LMX description: bundles_extra_cute_sync.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-74)

  Source: [cute_sync.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-233) · [LMX description: bundles_extra_cute_sync.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-74) · [cute_sync.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-237) · [LMX description: bundles_extra_cute_sync.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-74)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_5c534ed27f6792c0).

  <a id="reading-method-capi_5c534ed27f6792c0"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

#### Completion and release

`mutex`, `rwlock`, `m`, `mtx` or `rw` selects a synchronization object to destroy. Use the destroy operation from the same API as create/init.

- [`os.thread\DestroyMutex`](../../docs/core_catalog/bindings/os.lm2#L12530)

  Destroy a mutex created with SDL_CreateMutex().

  **Call shape [`SDL_DestroyMutex`](../../docs/core_catalog/bindings/os.lm2#L12530):**

  ```lm2
  os.thread\sdl\DestroyMutex(input_mutex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must be called on any mutex that is no longer needed. Failure
  to destroy a mutex will result in a system memory or resource leak. While
  it is safe to destroy a mutex that is _unlocked_, it is not safe to attempt
  to destroy a locked mutex, and may result in undefined behavior depending
  on the platform.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateMutex

  </details>

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [generic/SDL_sysmutex.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=en#line-54)
  - [n3ds/SDL_sysmutex.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=en#line-38)
  - [psp/SDL_sysmutex.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=en#line-59)
  - [pthread/SDL_sysmutex.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=en#line-54)
  - [vita/SDL_sysmutex.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=en#line-55)
  - [windows/SDL_sysmutex.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=en#line-207)

  </details>

  Source: [SDL_mutex.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-393) · [LMX adapter: os.lm2:12525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12525) · [SDL_mutex.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-410) · [LMX adapter: os.lm2:12525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12525)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a22f05bb899edc9).

  <a id="reading-method-capi_9a22f05bb899edc9"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\DestroyRWLock`](../../docs/core_catalog/bindings/os.lm2#L12609)

  Destroy a read/write lock created with SDL_CreateRWLock().

  **Call shape [`SDL_DestroyRWLock`](../../docs/core_catalog/bindings/os.lm2#L12609):**

  ```lm2
  os.thread\sdl\DestroyRWLock(input_rwlock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must be called on any read/write lock that is no longer
  needed. Failure to destroy a rwlock will result in a system memory or
  resource leak. While it is safe to destroy a rwlock that is _unlocked_, it
  is not safe to attempt to destroy a locked rwlock, and may result in
  undefined behavior depending on the platform.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateRWLock

  </details>

  **C implementation — source variants:** [SDL_sysrwlock.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=en#line-48) · [SDL_sysrwlock_srw.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=en#line-186)

  Source: [SDL_mutex.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-643) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12604) · [SDL_mutex.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-660) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e57fed687223c70f).

  <a id="reading-method-capi_e57fed687223c70f"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\global_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9625)

  Destroy the mutex and free the memory associated with the lock.

  **Call shape [`apr_global_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9625):**

  ```lm2
  os.thread\apr\global_mutex_destroy(input_mutex)
  ```

  <a id="worked-capi_adc78b75b2e28bfe"></a>
  **LMX example · `apr_global_mutex_destroy`**

  Call `global_mutex_destroy` once and compare the status with the one expected for this case.

  ```lm2
  observed :os.thread\apr\apr_status_t os.thread\apr\global_mutex_destroy(mutex)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [global_mutex.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-215)

  Source: [apr_global_mutex.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-130) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9619) · [apr_global_mutex.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-134) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9619)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_adc78b75b2e28bfe).

  <a id="reading-method-capi_adc78b75b2e28bfe"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L10762)

  **Call shape [`cute_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L10762):**

  ```lm2
  os.thread\cute_sync\cute_mutex_destroy(input_mutex)
  ```

  **Implementation in header — source variants:** [cute_sync.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-562) · [LMX adapter: os.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10758) · [cute_sync.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-708) · [LMX adapter: os.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10758) · [cute_sync.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-891) · [LMX adapter: os.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10758)

  Source: [cute_sync.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-97) · [LMX adapter: os.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10758)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_8d9fbf7bab4062b0).

  <a id="reading-method-capi_8d9fbf7bab4062b0"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L11459)

  **Call shape [`gb_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L11459):**

  ```lm2
  os.thread\gb\mutex_destroy(input_m)
  ```

  **Implementation in header:** [gb.h:4622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4622) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11455)

  Source: [gb.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-948) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11455)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3ebfe1d1ef728b9c).

  <a id="reading-method-capi_3ebfe1d1ef728b9c"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9784)

  Destroy the mutex and free the memory associated with the lock.

  **Call shape [`apr_thread_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9784):**

  ```lm2
  os.thread\apr\thread_mutex_destroy(input_mutex)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread_mutex.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=en#line-191)
  - [netware/thread_mutex.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=en#line-166)
  - [os2/thread_mutex.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=en#line-100)
  - [unix/thread_mutex.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=en#line-323)
  - [win32/thread_mutex.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=en#line-169)

  </details>

  Source: [apr_thread_mutex.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=en#line-103) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9778) · [apr_thread_mutex.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=en#line-107) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b1f44a2b523467e6).

  <a id="reading-method-capi_b1f44a2b523467e6"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_rwlock_destroy`](../../docs/core_catalog/bindings/os.lm2#L9816)

  Destroy the read-write lock and free the associated memory.

  **Call shape [`apr_thread_rwlock_destroy`](../../docs/core_catalog/bindings/os.lm2#L9816):**

  ```lm2
  os.thread\apr\thread_rwlock_destroy(input_rwlock)
  ```

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [beos/thread_rwlock.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=en#line-179)
  - [netware/thread_rwlock.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=en#line-91)
  - [os2/thread_rwlock.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=en#line-179)
  - [unix/thread_rwlock.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-135)
  - [unix/thread_rwlock.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-173)
  - [win32/thread_rwlock.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=en#line-160)

  </details>

  Source: [apr_thread_rwlock.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=en#line-109) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9810) · [apr_thread_rwlock.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=en#line-113) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9810)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3169cadf575645d8).

  <a id="reading-method-capi_3169cadf575645d8"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\mtx_destroy`](../../docs/core_catalog/bindings/os.lm2#L13137)

  Release any resources used by the given mutex.

  **Call shape [`mtx_destroy`](../../docs/core_catalog/bindings/os.lm2#L13137):**

  ```lm2
  os.thread\tinycthread\mtx_destroy(input_mtx)
  ```

  **C implementation:** [tinycthread.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-71)

  Source: [tinycthread.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-202) · [LMX adapter: os.lm2:13132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13132) · [tinycthread.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-205) · [LMX adapter: os.lm2:13132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13132)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_119d50abe17cb7d6).

  <a id="reading-method-capi_119d50abe17cb7d6"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_rw_lock_destroy`](../../docs/core_catalog/bindings/os.lm2#L10784)

  Destroys the internal semaphores, and mutex.

  **Call shape [`cute_rw_lock_destroy`](../../docs/core_catalog/bindings/os.lm2#L10784):**

  ```lm2
  os.thread\cute_sync\cute_rw_lock_destroy(input_rw)
  ```

  **Implementation in header:** [cute_sync.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1203) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767)

  Source: [cute_sync.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-262) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767) · [cute_sync.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-265) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_47bd4ab7f5be3f30).

  <a id="reading-method-capi_47bd4ab7f5be3f30"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

#### Operations on working state

| Arguments | Purpose and use |
| --- | --- |
| `mutex`, `rwlock`, `lock`, `m`, `mtx`, `rw` | A mutex/rwlock/spinlock object selects the synchronized resource; lock/trylock/unlock selects the action, and read/write selects the rwlock mode. |
| `timeout`, `ts` | APR timedlock takes a relative timeout in microseconds; mtx_timedlock takes an absolute UTC deadline as a timespec. |
| `a`, `time_out` | A GB atomic spin lock uses atomic a; time_out limits attempts, and a negative value leaves the wait without that limit. |

- [`os.thread\LockMutex`](../../docs/core_catalog/bindings/os.lm2#L12536)

  Lock the mutex.

  **Call shape [`SDL_LockMutex`](../../docs/core_catalog/bindings/os.lm2#L12536):**

  ```lm2
  os.thread\sdl\LockMutex(input_mutex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will block until the mutex is available, which is to say it is in the
  unlocked state and the OS has chosen the caller as the next thread to lock
  it. Of all threads waiting to lock the mutex, only one may do so at a time.

  It is legal for the owning thread to lock an already-locked mutex. It must
  unlock it the same number of times before it is actually made available for
  other threads in the system (this is known as a "recursive mutex").

  This function does not fail; if mutex is NULL, it will return immediately
  having locked nothing. If the mutex is valid, this function will always
  block until it can lock the mutex, and return with it locked.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_TryLockMutex
  sa: SDL_UnlockMutex

  </details>

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [generic/SDL_sysmutex.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=en#line-64)
  - [n3ds/SDL_sysmutex.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=en#line-43)
  - [psp/SDL_sysmutex.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=en#line-67)
  - [pthread/SDL_sysmutex.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=en#line-62)
  - [vita/SDL_sysmutex.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=en#line-63)
  - [windows/SDL_sysmutex.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=en#line-214)

  </details>

  Source: [SDL_mutex.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-322) · [LMX adapter: os.lm2:12525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12525) · [SDL_mutex.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-346) · [LMX adapter: os.lm2:12525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12525)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6232e39dd8ae4d1b).

  <a id="reading-method-capi_6232e39dd8ae4d1b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\LockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L12615)

  Lock the read/write lock for _read only_ operations.

  **Call shape [`SDL_LockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L12615):**

  ```lm2
  os.thread\sdl\LockRWLockForReading(input_rwlock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will block until the rwlock is available, which is to say it is not
  locked for writing by any other thread. Of all threads waiting to lock the
  rwlock, all may do so at the same time as long as they are requesting
  read-only access; if a thread wants to lock for writing, only one may do so
  at a time, and no other threads, read-only or not, may hold the lock at the
  same time.

  It is legal for the owning thread to lock an already-locked rwlock for
  reading. It must unlock it the same number of times before it is actually
  made available for other threads in the system (this is known as a
  "recursive rwlock").

  Note that locking for writing is not recursive (this is only available to
  read-only locks).

  It is illegal to request a read-only lock from a thread that already holds
  the write lock. Doing so results in undefined behavior. Unlock the write
  lock before requesting a read-only lock. (But, of course, if you have the
  write lock, you don't need further locks to read in any case.)

  This function does not fail; if rwlock is NULL, it will return immediately
  having locked nothing. If the rwlock is valid, this function will always
  block until it can lock the mutex, and return with it locked.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockRWLockForWriting
  sa: SDL_TryLockRWLockForReading
  sa: SDL_UnlockRWLock

  </details>

  **C implementation — source variants:** [SDL_sysrwlock.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=en#line-56) · [SDL_sysrwlock_srw.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=en#line-193)

  Source: [SDL_mutex.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-484) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12604) · [SDL_mutex.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-521) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5805e9c5933e5516).

  <a id="reading-method-capi_5805e9c5933e5516"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\LockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L12621)

  Lock the read/write lock for _write_ operations.

  **Call shape [`SDL_LockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L12621):**

  ```lm2
  os.thread\sdl\LockRWLockForWriting(input_rwlock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will block until the rwlock is available, which is to say it is not
  locked for reading or writing by any other thread. Only one thread may hold
  the lock when it requests write access; all other threads, whether they
  also want to write or only want read-only access, must wait until the
  writer thread has released the lock.

  It is illegal for the owning thread to lock an already-locked rwlock for
  writing (read-only may be locked recursively, writing can not). Doing so
  results in undefined behavior.

  It is illegal to request a write lock from a thread that already holds a
  read-only lock. Doing so results in undefined behavior. Unlock the
  read-only lock before requesting a write lock.

  This function does not fail; if rwlock is NULL, it will return immediately
  having locked nothing. If the rwlock is valid, this function will always
  block until it can lock the mutex, and return with it locked.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockRWLockForReading
  sa: SDL_TryLockRWLockForWriting
  sa: SDL_UnlockRWLock

  </details>

  **C implementation — source variants:** [SDL_sysrwlock.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=en#line-64) · [SDL_sysrwlock_srw.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=en#line-200)

  Source: [SDL_mutex.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-523) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12604) · [SDL_mutex.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-554) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_999320833591e84c).

  <a id="reading-method-capi_999320833591e84c"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\LockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12692)

  Lock a spin lock by setting it to a non-zero value.

  **Call shape [`SDL_LockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12692):**

  ```lm2
  os.thread\sdl\LockSpinlock(input_lock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ***Please note that spinlocks are dangerous if you don't know what you're
  doing. Please be careful using any sort of spinlock!***

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_TryLockSpinlock
  sa: SDL_UnlockSpinlock

  </details>

  **C implementation:** [SDL_spinlock.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_spinlock.c&lang=en#line-150)

  Source: [SDL_atomic.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-102) · [LMX adapter: os.lm2:12687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12687) · [SDL_atomic.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-117) · [LMX adapter: os.lm2:12687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12687)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef0c05bfe9ef424e).

  <a id="reading-method-capi_ef0c05bfe9ef424e"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\TryLockMutex`](../../docs/core_catalog/bindings/os.lm2#L12521)

  Try to lock a mutex without blocking.

  **Result:** true on success, false if the mutex would block.

  **Call shape [`SDL_TryLockMutex`](../../docs/core_catalog/bindings/os.lm2#L12521):**

  ```lm2
  os.thread\sdl\TryLockMutex(input_mutex)
  ```

  <a id="worked-capi_b06f069ae97ad589"></a>
  **LMX example · `SDL_TryLockMutex`**

  Try to acquire a valid mutex without waiting to update a counter.

  ```lm2
  TryAccess:
      mutex :@os.thread\sdl\SDL_Mutex
      return: native_bool
      run:
          return: os.thread\sdl\TryLockMutex(mutex)
  ```

  If another thread holds the mutex the result is false. After a successful update release the lock with SDL_UnlockMutex.

  <details>
  <summary>Details from the library documentation</summary>

  This works just like SDL_LockMutex(), but if the mutex is not available,
  this function returns false immediately.

  This technique is useful if you need exclusive access to a resource but
  don't want to wait for it, and will return to it to try again later.

  This function returns true if passed a NULL mutex.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockMutex
  sa: SDL_UnlockMutex

  </details>

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [generic/SDL_sysmutex.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=en#line-84)
  - [n3ds/SDL_sysmutex.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=en#line-50)
  - [psp/SDL_sysmutex.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=en#line-75)
  - [pthread/SDL_sysmutex.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=en#line-86)
  - [vita/SDL_sysmutex.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=en#line-71)
  - [windows/SDL_sysmutex.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=en#line-221)

  </details>

  Source: [SDL_mutex.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-348) · [LMX adapter: os.lm2:12514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12514) · [SDL_mutex.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-369) · [LMX adapter: os.lm2:12514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12514)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b06f069ae97ad589).

  <a id="reading-method-capi_b06f069ae97ad589"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\TryLockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L12593)

  Try to lock a read/write lock _for reading_ without blocking.

  **Result:** true on success, false if the lock would block.

  **Call shape [`SDL_TryLockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L12593):**

  ```lm2
  os.thread\sdl\TryLockRWLockForReading(input_rwlock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This works just like SDL_LockRWLockForReading(), but if the rwlock is not
  available, then this function returns false immediately.

  This technique is useful if you need access to a resource but don't want to
  wait for it, and will return to it to try again later.

  Trying to lock for read-only access can succeed if other threads are
  holding read-only locks, as this won't prevent access.

  This function returns true if passed a NULL rwlock.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockRWLockForReading
  sa: SDL_TryLockRWLockForWriting
  sa: SDL_UnlockRWLock

  </details>

  **C implementation — source variants:** [generic/SDL_sysrwlock.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysrwlock.c&lang=en#line-142) · [pthread/SDL_sysrwlock.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=en#line-72) · [SDL_sysrwlock_srw.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=en#line-207)

  Source: [SDL_mutex.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-556) · [LMX adapter: os.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12586) · [SDL_mutex.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-581) · [LMX adapter: os.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12586)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_755ebdd0604da3b6).

  <a id="reading-method-capi_755ebdd0604da3b6"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\TryLockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L12600)

  Try to lock a read/write lock _for writing_ without blocking.

  **Result:** true on success, false if the lock would block.

  **Call shape [`SDL_TryLockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L12600):**

  ```lm2
  os.thread\sdl\TryLockRWLockForWriting(input_rwlock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This works just like SDL_LockRWLockForWriting(), but if the rwlock is not
  available, then this function returns false immediately.

  This technique is useful if you need exclusive access to a resource but
  don't want to wait for it, and will return to it to try again later.

  It is illegal for the owning thread to lock an already-locked rwlock for
  writing (read-only may be locked recursively, writing can not). Doing so
  results in undefined behavior.

  It is illegal to request a write lock from a thread that already holds a
  read-only lock. Doing so results in undefined behavior. Unlock the
  read-only lock before requesting a write lock.

  This function returns true if passed a NULL rwlock.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockRWLockForWriting
  sa: SDL_TryLockRWLockForReading
  sa: SDL_UnlockRWLock

  </details>

  **C implementation — source variants:** [generic/SDL_sysrwlock.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysrwlock.c&lang=en#line-170) · [pthread/SDL_sysrwlock.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=en#line-89) · [SDL_sysrwlock_srw.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=en#line-216)

  Source: [SDL_mutex.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-583) · [LMX adapter: os.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12586) · [SDL_mutex.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-613) · [LMX adapter: os.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12586)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_298b0dc658ac8c3b).

  <a id="reading-method-capi_298b0dc658ac8c3b"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\TryLockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12683)

  Try to lock a spin lock by setting it to a non-zero value.

  **Result:** true if the lock succeeded, false if the lock is already held.

  **Call shape [`SDL_TryLockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12683):**

  ```lm2
  os.thread\sdl\TryLockSpinlock(input_lock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ***Please note that spinlocks are dangerous if you don't know what you're
  doing. Please be careful using any sort of spinlock!***

  This function is where all the magic happens...

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockSpinlock
  sa: SDL_UnlockSpinlock

  </details>

  **C implementation:** [SDL_spinlock.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_spinlock.c&lang=en#line-48)

  Source: [SDL_spinlock.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_spinlock.c&lang=en#line-47) · [SDL_atomic.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-84) · [LMX adapter: os.lm2:12676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12676)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2230e125c37bf03).

  <a id="reading-method-capi_a2230e125c37bf03"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\UnlockMutex`](../../docs/core_catalog/bindings/os.lm2#L12542)

  Unlock the mutex.

  **Call shape [`SDL_UnlockMutex`](../../docs/core_catalog/bindings/os.lm2#L12542):**

  ```lm2
  os.thread\sdl\UnlockMutex(input_mutex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is legal for the owning thread to lock an already-locked mutex. It must
  unlock it the same number of times before it is actually made available for
  other threads in the system (this is known as a "recursive mutex").

  It is illegal to unlock a mutex that has not been locked by the current
  thread, and doing so results in undefined behavior.

  threadsafety: This call must be paired with a previous locking call on the
  same thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockMutex
  sa: SDL_TryLockMutex

  </details>

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [generic/SDL_sysmutex.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_sysmutex.c&lang=en#line-108)
  - [n3ds/SDL_sysmutex.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_sysmutex.c&lang=en#line-58)
  - [psp/SDL_sysmutex.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_sysmutex.c&lang=en#line-92)
  - [pthread/SDL_sysmutex.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysmutex.c&lang=en#line-127)
  - [vita/SDL_sysmutex.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_sysmutex.c&lang=en#line-89)
  - [windows/SDL_sysmutex.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysmutex.c&lang=en#line-231)

  </details>

  Source: [SDL_mutex.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-371) · [LMX adapter: os.lm2:12525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12525) · [SDL_mutex.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-391) · [LMX adapter: os.lm2:12525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12525)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae980e51980d06b1).

  <a id="reading-method-capi_ae980e51980d06b1"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\UnlockRWLock`](../../docs/core_catalog/bindings/os.lm2#L12627)

  Unlock the read/write lock.

  **Call shape [`SDL_UnlockRWLock`](../../docs/core_catalog/bindings/os.lm2#L12627):**

  ```lm2
  os.thread\sdl\UnlockRWLock(input_rwlock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use this function to unlock the rwlock, whether it was locked for read-only
  or write operations.

  It is legal for the owning thread to lock an already-locked read-only lock.
  It must unlock it the same number of times before it is actually made
  available for other threads in the system (this is known as a "recursive
  rwlock").

  It is illegal to unlock a rwlock that has not been locked by the current
  thread, and doing so results in undefined behavior.

  threadsafety: This call must be paired with a previous locking call on the
  same thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockRWLockForReading
  sa: SDL_LockRWLockForWriting
  sa: SDL_TryLockRWLockForReading
  sa: SDL_TryLockRWLockForWriting

  </details>

  **C implementation — source variants:** [SDL_sysrwlock.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_sysrwlock.c&lang=en#line-106) · [SDL_sysrwlock_srw.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_sysrwlock_srw.c&lang=en#line-225)

  Source: [SDL_mutex.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-615) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12604) · [SDL_mutex.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-641) · [LMX adapter: os.lm2:12604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_327379b54fa91454).

  <a id="reading-method-capi_327379b54fa91454"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\UnlockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12698)

  Unlock a spin lock by setting it to 0.

  **Call shape [`SDL_UnlockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L12698):**

  ```lm2
  os.thread\sdl\UnlockSpinlock(input_lock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Always returns immediately.

  ***Please note that spinlocks are dangerous if you don't know what you're
  doing. Please be careful using any sort of spinlock!***

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockSpinlock
  sa: SDL_TryLockSpinlock

  </details>

  **C implementation:** [SDL_spinlock.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_spinlock.c&lang=en#line-165)

  Source: [SDL_atomic.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-119) · [LMX adapter: os.lm2:12687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12687) · [SDL_atomic.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-136) · [LMX adapter: os.lm2:12687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12687)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_485456a6c077d97b).

  <a id="reading-method-capi_485456a6c077d97b"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\global_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9632)

  Acquire the lock for the given mutex. If the mutex is already locked, the current thread will be put to sleep until the lock becomes available.

  **Call shape [`apr_global_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9632):**

  ```lm2
  os.thread\apr\global_mutex_lock(input_mutex)
  ```

  **C implementation:** [global_mutex.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-93)

  Source: [apr_global_mutex.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-97) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9619) · [apr_global_mutex.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-102) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9619)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_effb615d036cda06).

  <a id="reading-method-capi_effb615d036cda06"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\global_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L9657)

  Return the name of the lockfile for the mutex, or NULL if the mutex doesn't use a lock file

  **Call shape [`apr_global_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L9657):**

  ```lm2
  os.thread\apr\global_mutex_lockfile(input_mutex)
  ```

  **C implementation:** [global_mutex.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-220)

  Source: [apr_global_mutex.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-136) · [LMX adapter: os.lm2:9650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9650) · [apr_global_mutex.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-140) · [LMX adapter: os.lm2:9650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9650)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0dca1ba254f0e266).

  <a id="reading-method-capi_0dca1ba254f0e266"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\global_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L9615)

  Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

  **Call shape [`apr_global_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L9615):**

  ```lm2
  os.thread\apr\global_mutex_mech(input_mutex)
  ```

  **C implementation:** [global_mutex.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-225)

  Source: [apr_global_mutex.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-142) · [LMX adapter: os.lm2:9609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9609) · [apr_global_mutex.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-147) · [LMX adapter: os.lm2:9609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9609)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_67d5333986d167b6).

  <a id="reading-method-capi_67d5333986d167b6"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\global_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L8661)

  Attempt to acquire the lock for the given mutex until timeout expires. If the acquisition time outs, the call returns with APR_TIMEUP.

  **Call shape [`apr_global_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L8661):**

  ```lm2
  os.thread\apr\global_mutex_timedlock(input_mutex input_timeout)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: A negative or nul timeout means immediate attempt, returning
  APR_TIMEUP without blocking if it the lock is already acquired.

  </details>

  **C implementation:** [global_mutex.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-145)

  Source: [apr_global_mutex.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-113) · [LMX adapter: os.lm2:8652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8652) · [apr_global_mutex.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-121) · [LMX adapter: os.lm2:8652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8652)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_11510d4af85e2399).

  <a id="reading-method-capi_11510d4af85e2399"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\global_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9640)

  Attempt to acquire the lock for the given mutex. If the mutex has already been acquired, the call returns immediately with APR_EBUSY.

  **Call shape [`apr_global_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9640):**

  ```lm2
  os.thread\apr\global_mutex_trylock(input_mutex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Attempt to acquire the lock for the given mutex. If the mutex has already been acquired, the call returns immediately with APR_EBUSY.

  Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

  </details>

  **C implementation:** [global_mutex.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-119)

  Source: [apr_global_mutex.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-104) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9619) · [apr_global_mutex.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-111) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9619)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_71e3667a6b2b301f).

  <a id="reading-method-capi_71e3667a6b2b301f"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\global_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9646)

  Release the lock for the given mutex.

  **Call shape [`apr_global_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9646):**

  ```lm2
  os.thread\apr\global_mutex_unlock(input_mutex)
  ```

  **C implementation:** [global_mutex.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-186)

  Source: [apr_global_mutex.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-124) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9619) · [apr_global_mutex.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-128) · [LMX adapter: os.lm2:9619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9619)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e94506c0fe66291d).

  <a id="reading-method-capi_e94506c0fe66291d"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L11469)

  **Call shape [`gb_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L11469):**

  ```lm2
  os.thread\gb\mutex_lock(input_m)
  ```

  **Implementation in header:** [gb.h:4630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4630) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11455)

  Source: [gb.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-949) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11455)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b1214a9dcd114a1c).

  <a id="reading-method-capi_b1214a9dcd114a1c"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\mutex_try_lock`](../../docs/core_catalog/bindings/os.lm2#L11451)

  **Call shape [`gb_mutex_try_lock`](../../docs/core_catalog/bindings/os.lm2#L11451):**

  ```lm2
  os.thread\gb\mutex_try_lock(input_m)
  ```

  **Implementation in header:** [gb.h:4638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4638) · [LMX adapter: os.lm2:11446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11446)

  Source: [gb.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-950) · [LMX adapter: os.lm2:11446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11446)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_14f7219be35e9d60).

  <a id="reading-method-capi_14f7219be35e9d60"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L11474)

  **Call shape [`gb_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L11474):**

  ```lm2
  os.thread\gb\mutex_unlock(input_m)
  ```

  **Implementation in header:** [gb.h:4646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4646) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11455)

  Source: [gb.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-951) · [LMX adapter: os.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11455)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9bcd799f65461f24).

  <a id="reading-method-capi_9bcd799f65461f24"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9791)

  Acquire the lock for the given mutex. If the mutex is already locked, the current thread will be put to sleep until the lock becomes available.

  **Call shape [`apr_thread_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9791):**

  ```lm2
  os.thread\apr\thread_mutex_lock(input_mutex)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread_mutex.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=en#line-84)
  - [netware/thread_mutex.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=en#line-71)
  - [os2/thread_mutex.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=en#line-58)
  - [unix/thread_mutex.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=en#line-101)
  - [win32/thread_mutex.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=en#line-87)

  </details>

  Source: [apr_thread_mutex.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=en#line-70) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9778) · [apr_thread_mutex.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=en#line-75) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_00d9f6a1d3377d42).

  <a id="reading-method-capi_00d9f6a1d3377d42"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L9065)

  Attempt to acquire the lock for the given mutex until timeout expires. If the acquisition time outs, the call returns with APR_TIMEUP.

  **Call shape [`apr_thread_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L9065):**

  ```lm2
  os.thread\apr\thread_mutex_timedlock(input_mutex input_timeout)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: A timeout negative or nul means immediate attempt, returning
  APR_TIMEUP without blocking if it the lock is already acquired.

  </details>

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread_mutex.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=en#line-134)
  - [netware/thread_mutex.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=en#line-114)
  - [os2/thread_mutex.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=en#line-75)
  - [unix/thread_mutex.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=en#line-196)
  - [win32/thread_mutex.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=en#line-117)

  </details>

  Source: [apr_thread_mutex.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=en#line-86) · [LMX adapter: os.lm2:9056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9056) · [apr_thread_mutex.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=en#line-94) · [LMX adapter: os.lm2:9056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9056)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c26720ecf799ffc5).

  <a id="reading-method-capi_c26720ecf799ffc5"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9799)

  Attempt to acquire the lock for the given mutex. If the mutex has already been acquired, the call returns immediately with APR_EBUSY.

  **Call shape [`apr_thread_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9799):**

  ```lm2
  os.thread\apr\thread_mutex_trylock(input_mutex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Attempt to acquire the lock for the given mutex. If the mutex has already been acquired, the call returns immediately with APR_EBUSY.

  Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

  </details>

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread_mutex.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=en#line-108)
  - [netware/thread_mutex.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=en#line-93)
  - [os2/thread_mutex.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=en#line-66)
  - [unix/thread_mutex.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=en#line-149)
  - [win32/thread_mutex.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=en#line-101)

  </details>

  Source: [apr_thread_mutex.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=en#line-77) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9778) · [apr_thread_mutex.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=en#line-84) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0afb38cf3b106506).

  <a id="reading-method-capi_0afb38cf3b106506"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9805)

  Release the lock for the given mutex.

  **Call shape [`apr_thread_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9805):**

  ```lm2
  os.thread\apr\thread_mutex_unlock(input_mutex)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread_mutex.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_mutex.c&lang=en#line-168)
  - [netware/thread_mutex.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_mutex.c&lang=en#line-144)
  - [os2/thread_mutex.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_mutex.c&lang=en#line-92)
  - [unix/thread_mutex.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_mutex.c&lang=en#line-284)
  - [win32/thread_mutex.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_mutex.c&lang=en#line-151)

  </details>

  Source: [apr_thread_mutex.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=en#line-97) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9778) · [apr_thread_mutex.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_mutex.h&lang=en#line-101) · [LMX adapter: os.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0116a22d236ed4c5).

  <a id="reading-method-capi_0116a22d236ed4c5"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_rwlock_rdlock`](../../docs/core_catalog/bindings/os.lm2#L9823)

  Acquire a shared-read lock on the given read-write lock. This will allow multiple threads to enter the same critical section while they have acquired the read lock.

  **Call shape [`apr_thread_rwlock_rdlock`](../../docs/core_catalog/bindings/os.lm2#L9823):**

  ```lm2
  os.thread\apr\thread_rwlock_rdlock(input_rwlock)
  ```

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [beos/thread_rwlock.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=en#line-83)
  - [netware/thread_rwlock.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=en#line-59)
  - [os2/thread_rwlock.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=en#line-64)
  - [unix/thread_rwlock.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-64)
  - [unix/thread_rwlock.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-148)
  - [win32/thread_rwlock.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=en#line-85)

  </details>

  Source: [apr_thread_rwlock.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=en#line-62) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9810) · [apr_thread_rwlock.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=en#line-68) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9810)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ee94d01ba0b043c7).

  <a id="reading-method-capi_ee94d01ba0b043c7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_rwlock_tryrdlock`](../../docs/core_catalog/bindings/os.lm2#L9832)

  Attempt to acquire the shared-read lock on the given read-write lock. This is the same as apr_thread_rwlock_rdlock(), only that the function fails if there is another thread holding the write lock, or if there are any write threads blocking on the lock. If the function fails for this case, APR_EBUSY will be returned.

  **Call shape [`apr_thread_rwlock_tryrdlock`](../../docs/core_catalog/bindings/os.lm2#L9832):**

  ```lm2
  os.thread\apr\thread_rwlock_tryrdlock(input_rwlock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Attempt to acquire the shared-read lock on the given read-write lock. This is the same as apr_thread_rwlock_rdlock(), only that the function fails if there is another thread holding the write lock, or if there are any write threads blocking on the lock. If the function fails for this case, APR_EBUSY will be returned.

  Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

  </details>

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [beos/thread_rwlock.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=en#line-103)
  - [netware/thread_rwlock.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=en#line-65)
  - [os2/thread_rwlock.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=en#line-85)
  - [unix/thread_rwlock.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-77)
  - [unix/thread_rwlock.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-153)
  - [win32/thread_rwlock.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=en#line-91)

  </details>

  Source: [apr_thread_rwlock.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=en#line-70) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9810) · [apr_thread_rwlock.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=en#line-80) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9810)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2f8f2e4250b44774).

  <a id="reading-method-capi_2f8f2e4250b44774"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_rwlock_trywrlock`](../../docs/core_catalog/bindings/os.lm2#L9841)

  Attempt to acquire the exclusive-write lock on the given read-write lock. This is the same as apr_thread_rwlock_wrlock(), only that the function fails if there is any other thread holding the lock (for reading or writing), in which case the function will return APR_EBUSY.

  **Call shape [`apr_thread_rwlock_trywrlock`](../../docs/core_catalog/bindings/os.lm2#L9841):**

  ```lm2
  os.thread\apr\thread_rwlock_trywrlock(input_rwlock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Attempt to acquire the exclusive-write lock on the given read-write lock. This is the same as apr_thread_rwlock_wrlock(), only that the function fails if there is any other thread holding the lock (for reading or writing), in which case the function will return APR_EBUSY.

  Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

  </details>

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [beos/thread_rwlock.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=en#line-139)
  - [netware/thread_rwlock.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=en#line-78)
  - [os2/thread_rwlock.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=en#line-128)
  - [unix/thread_rwlock.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-106)
  - [unix/thread_rwlock.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-163)
  - [win32/thread_rwlock.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=en#line-132)

  </details>

  Source: [apr_thread_rwlock.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=en#line-91) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9810) · [apr_thread_rwlock.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=en#line-100) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9810)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9215c67bb1aa4bc7).

  <a id="reading-method-capi_9215c67bb1aa4bc7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_rwlock_unlock`](../../docs/core_catalog/bindings/os.lm2#L9848)

  Release either the read or write lock currently held by the calling thread associated with the given read-write lock.

  **Call shape [`apr_thread_rwlock_unlock`](../../docs/core_catalog/bindings/os.lm2#L9848):**

  ```lm2
  os.thread\apr\thread_rwlock_unlock(input_rwlock)
  ```

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [beos/thread_rwlock.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=en#line-144)
  - [netware/thread_rwlock.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=en#line-85)
  - [os2/thread_rwlock.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=en#line-152)
  - [unix/thread_rwlock.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-122)
  - [unix/thread_rwlock.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-168)
  - [win32/thread_rwlock.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=en#line-137)

  </details>

  Source: [apr_thread_rwlock.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=en#line-102) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9810) · [apr_thread_rwlock.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=en#line-107) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9810)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1f3200c267743e08).

  <a id="reading-method-capi_1f3200c267743e08"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_rwlock_wrlock`](../../docs/core_catalog/bindings/os.lm2#L9856)

  Acquire an exclusive-write lock on the given read-write lock. This will allow only one single thread to enter the critical sections. If there are any threads currently holding the read-lock, this thread is put to sleep until it can have exclusive access to the lock.

  **Call shape [`apr_thread_rwlock_wrlock`](../../docs/core_catalog/bindings/os.lm2#L9856):**

  ```lm2
  os.thread\apr\thread_rwlock_wrlock(input_rwlock)
  ```

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [beos/thread_rwlock.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_rwlock.c&lang=en#line-108)
  - [netware/thread_rwlock.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_rwlock.c&lang=en#line-72)
  - [os2/thread_rwlock.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_rwlock.c&lang=en#line-103)
  - [unix/thread_rwlock.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-93)
  - [unix/thread_rwlock.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_rwlock.c&lang=en#line-158)
  - [win32/thread_rwlock.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_rwlock.c&lang=en#line-127)

  </details>

  Source: [apr_thread_rwlock.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=en#line-82) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9810) · [apr_thread_rwlock.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_rwlock.h&lang=en#line-89) · [LMX adapter: os.lm2:9810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9810)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c92499534570acd4).

  <a id="reading-method-capi_c92499534570acd4"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\mtx_lock`](../../docs/core_catalog/bindings/os.lm2#L13112)

  Lock the given mutex. Blocks until the given mutex can be locked. If the mutex is non-recursive, and the calling thread already has a lock on the mutex, this call will block forever.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`mtx_lock`](../../docs/core_catalog/bindings/os.lm2#L13112):**

  ```lm2
  os.thread\tinycthread\mtx_lock(input_mtx)
  ```

  **C implementation:** [tinycthread.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-80)

  Source: [tinycthread.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-207) · [LMX adapter: os.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13104) · [tinycthread.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-215) · [LMX adapter: os.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13104)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_f53e11efe3b3d51e).

  <a id="reading-method-capi_f53e11efe3b3d51e"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\mtx_timedlock`](../../docs/core_catalog/bindings/os.lm2#L12979)

  NOT YET IMPLEMENTED.

  **Call shape [`mtx_timedlock`](../../docs/core_catalog/bindings/os.lm2#L12979):**

  ```lm2
  os.thread\tinycthread\mtx_timedlock(input_mtx input_ts)
  ```

  **C implementation:** [tinycthread.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-95)

  Source: [tinycthread.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-217) · [LMX adapter: os.lm2:12971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12971) · [tinycthread.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-219) · [LMX adapter: os.lm2:12971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12971)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_f2a12ebae9124e1f).

  <a id="reading-method-capi_f2a12ebae9124e1f"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\mtx_trylock`](../../docs/core_catalog/bindings/os.lm2#L13121)

  Try to lock the given mutex. The specified mutex shall support either test and return or timeout. If the mutex is already locked, the function returns without blocking.

  **Result:** `thrd_success` on success, or `thrd_busy` if the resource
  requested is already in use, or `thrd_error` if the request could not be
  honored.

  **Call shape [`mtx_trylock`](../../docs/core_catalog/bindings/os.lm2#L13121):**

  ```lm2
  os.thread\tinycthread\mtx_trylock(input_mtx)
  ```

  **C implementation:** [tinycthread.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-103)

  Source: [tinycthread.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-221) · [LMX adapter: os.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13104) · [tinycthread.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-229) · [LMX adapter: os.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13104)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_da17b18e1ba435d7).

  <a id="reading-method-capi_da17b18e1ba435d7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\mtx_unlock`](../../docs/core_catalog/bindings/os.lm2#L13128)

  Unlock the given mutex.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`mtx_unlock`](../../docs/core_catalog/bindings/os.lm2#L13128):**

  ```lm2
  os.thread\tinycthread\mtx_unlock(input_mtx)
  ```

  **C implementation:** [tinycthread.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-118)

  Source: [tinycthread.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-231) · [LMX adapter: os.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13104) · [tinycthread.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-236) · [LMX adapter: os.lm2:13104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13104)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_c4e904628b6bb302).

  <a id="reading-method-capi_c4e904628b6bb302"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic32_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11145)

  **Call shape [`gb_atomic32_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11145):**

  ```lm2
  os.thread\gb\atomic32_spin_lock(input_a input_time_out)
  ```

  **Implementation in header:** [gb.h:4422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4422) · [LMX adapter: os.lm2:11137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11137)

  Source: [gb.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-884) · [LMX adapter: os.lm2:11137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11137)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9c1ce246a009413f).

  <a id="reading-method-capi_9c1ce246a009413f"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic32_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11385)

  **Call shape [`gb_atomic32_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11385):**

  ```lm2
  os.thread\gb\atomic32_spin_unlock(input_a)
  ```

  **Implementation in header:** [gb.h:4432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4432) · [LMX adapter: os.lm2:11381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11381)

  Source: [gb.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-885) · [LMX adapter: os.lm2:11381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11381)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_cca08a858992820d).

  <a id="reading-method-capi_cca08a858992820d"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic64_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11216)

  **Call shape [`gb_atomic64_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11216):**

  ```lm2
  os.thread\gb\atomic64_spin_lock(input_a input_time_out)
  ```

  **Implementation in header:** [gb.h:4437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4437) · [LMX adapter: os.lm2:11208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11208)

  Source: [gb.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-896) · [LMX adapter: os.lm2:11208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11208)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8beaceeb143944d7).

  <a id="reading-method-capi_8beaceeb143944d7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic64_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11413)

  **Call shape [`gb_atomic64_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11413):**

  ```lm2
  os.thread\gb\atomic64_spin_unlock(input_a)
  ```

  **Implementation in header:** [gb.h:4448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4448) · [LMX adapter: os.lm2:11409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11409)

  Source: [gb.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-897) · [LMX adapter: os.lm2:11409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11409)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d4137e44e85e2ae6).

  <a id="reading-method-capi_d4137e44e85e2ae6"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_ptr_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11229)

  **Call shape [`gb_atomic_ptr_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L11229):**

  ```lm2
  os.thread\gb\atomic_ptr_spin_lock(input_a input_time_out)
  ```

  **Implementation in header — source variants:** [gb.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4494) · [LMX adapter: os.lm2:11221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11221) · [gb.h:4527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4527) · [LMX adapter: os.lm2:11221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11221)

  Source: [gb.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-908) · [LMX adapter: os.lm2:11221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11221)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_96894ad2f3b9357d).

  <a id="reading-method-capi_96894ad2f3b9357d"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_ptr_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11441)

  **Call shape [`gb_atomic_ptr_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L11441):**

  ```lm2
  os.thread\gb\atomic_ptr_spin_unlock(input_a)
  ```

  **Implementation in header — source variants:** [gb.h:4497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4497) · [LMX adapter: os.lm2:11437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11437) · [gb.h:4530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4530) · [LMX adapter: os.lm2:11437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11437)

  Source: [gb.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-909) · [LMX adapter: os.lm2:11437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11437)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3f97887e05c08afc).

  <a id="reading-method-capi_3f97887e05c08afc"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_lock`](../../docs/core_catalog/bindings/os.lm2#L10742)

  Returns 1 on success, zero otherwise.

  **Call shape [`cute_lock`](../../docs/core_catalog/bindings/os.lm2#L10742):**

  ```lm2
  os.thread\cute_sync\cute_lock(input_mutex)
  ```

  **Implementation in header — source variants:** [cute_sync.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-542) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736) · [cute_sync.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-690) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736) · [cute_sync.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-874) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736)

  Source: [cute_sync.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-82) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736) · [cute_sync.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-85) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_5f88c2dd009e6783).

  <a id="reading-method-capi_5f88c2dd009e6783"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_read_lock`](../../docs/core_catalog/bindings/os.lm2#L10772)

  Locks for reading. Many simultaneous readers are allowed.

  **Call shape [`cute_read_lock`](../../docs/core_catalog/bindings/os.lm2#L10772):**

  ```lm2
  os.thread\cute_sync\cute_read_lock(input_rw)
  ```

  **Implementation in header:** [cute_sync.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1155) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767)

  Source: [cute_sync.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-239) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767) · [cute_sync.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-242) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_2f396e4c4b5f2d11).

  <a id="reading-method-capi_2f396e4c4b5f2d11"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_read_unlock`](../../docs/core_catalog/bindings/os.lm2#L10778)

  Undoes a single call to `cute_read_lock`.

  **Call shape [`cute_read_unlock`](../../docs/core_catalog/bindings/os.lm2#L10778):**

  ```lm2
  os.thread\cute_sync\cute_read_unlock(input_rw)
  ```

  **Implementation in header:** [cute_sync.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1164) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767)

  Source: [cute_sync.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-244) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767) · [cute_sync.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-247) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_3e88166780ee8498).

  <a id="reading-method-capi_3e88166780ee8498"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_trylock`](../../docs/core_catalog/bindings/os.lm2#L10748)

  Attempts to lock the mutex without blocking. Returns one if lock was acquired, otherwise returns zero.

  **Call shape [`cute_trylock`](../../docs/core_catalog/bindings/os.lm2#L10748):**

  ```lm2
  os.thread\cute_sync\cute_trylock(input_mutex)
  ```

  **Implementation in header — source variants:** [cute_sync.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-556) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736) · [cute_sync.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-702) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736) · [cute_sync.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-886) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736)

  Source: [cute_sync.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-92) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736) · [cute_sync.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-96) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_54d4465b6ed2b8a7).

  <a id="reading-method-capi_54d4465b6ed2b8a7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_unlock`](../../docs/core_catalog/bindings/os.lm2#L10754)

  Returns 1 on success, zero otherwise.

  **Call shape [`cute_unlock`](../../docs/core_catalog/bindings/os.lm2#L10754):**

  ```lm2
  os.thread\cute_sync\cute_unlock(input_mutex)
  ```

  **Implementation in header — source variants:** [cute_sync.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-549) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736) · [cute_sync.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-696) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736) · [cute_sync.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-880) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736)

  Source: [cute_sync.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-87) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736) · [cute_sync.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-90) · [LMX adapter: os.lm2:10736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10736)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_8a6f831c599e07f8).

  <a id="reading-method-capi_8a6f831c599e07f8"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_write_lock`](../../docs/core_catalog/bindings/os.lm2#L10790)

  Locks for writing. When locked for writing, only one writer can be present, and no readers.

  **Call shape [`cute_write_lock`](../../docs/core_catalog/bindings/os.lm2#L10790):**

  ```lm2
  os.thread\cute_sync\cute_write_lock(input_rw)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Will wait for active readers to call `cute_read_unlock`, or for active writers to call
  `cute_write_unlock`.

  </details>

  **Implementation in header:** [cute_sync.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1175) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767)

  Source: [cute_sync.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-249) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767) · [cute_sync.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-255) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_daaa4b874469aac3).

  <a id="reading-method-capi_daaa4b874469aac3"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_write_unlock`](../../docs/core_catalog/bindings/os.lm2#L10796)

  Undoes a single call to `cute_write_lock`.

  **Call shape [`cute_write_unlock`](../../docs/core_catalog/bindings/os.lm2#L10796):**

  ```lm2
  os.thread\cute_sync\cute_write_unlock(input_rw)
  ```

  **Implementation in header:** [cute_sync.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1189) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767)

  Source: [cute_sync.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-257) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767) · [cute_sync.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-260) · [LMX adapter: os.lm2:10767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10767)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_99ea10d80d5e2f0a).

  <a id="reading-method-capi_99ea10d80d5e2f0a"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

#### State and parameter queries

`mutex` is an APR global mutex; the result names the mechanism it uses.

- [`os.thread\global_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L9664)

  Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

  **Call shape [`apr_global_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L9664):**

  ```lm2
  os.thread\apr\global_mutex_name(input_mutex)
  ```

  <a id="worked-capi_e700231df22454ca"></a>
  **LMX example · `apr_global_mutex_name`**

  Save the address returned by `global_mutex_name` and check it before accessing the data.

  ```lm2
  const: address :@char os.thread\apr\global_mutex_name(mutex)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [global_mutex.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-230)

  Source: [apr_global_mutex.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-149) · [LMX adapter: os.lm2:9650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9650) · [apr_global_mutex.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_global_mutex.h&lang=en#line-154) · [LMX adapter: os.lm2:9650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9650)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e700231df22454ca).

  <a id="reading-method-capi_e700231df22454ca"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

### One-time initialization

These operations coordinate shared initialization among participants.

`state` is an SDL_InitState shared between threads. ShouldInit/ShouldQuit selects a thread for the transition; SetInitialized records the outcome according to `initialized`.

- [`os.thread\SetInitialized`](../../docs/core_catalog/bindings/os.lm2#L12249)

  Finish an initialization state transition.

  **Call shape [`SDL_SetInitialized`](../../docs/core_catalog/bindings/os.lm2#L12249):**

  ```lm2
  os.thread\sdl\SetInitialized(input_state input_initialized)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function sets the status of the passed in state to
  `SDL_INIT_STATUS_INITIALIZED` or `SDL_INIT_STATUS_UNINITIALIZED` and allows
  any threads waiting for the status to proceed.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ShouldInit
  sa: SDL_ShouldQuit

  </details>

  **C implementation:** [SDL_thread.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-584)

  Source: [SDL_mutex.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-1090) · [LMX adapter: os.lm2:12242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12242) · [SDL_mutex.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-1107) · [LMX adapter: os.lm2:12242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12242)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0852243c4c3a0a5).

  <a id="reading-method-capi_b0852243c4c3a0a5"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\ShouldInit`](../../docs/core_catalog/bindings/os.lm2#L12502)

  Return whether initialization should be done.

  **Result:** true if initialization needs to be done, false otherwise.

  **Call shape [`SDL_ShouldInit`](../../docs/core_catalog/bindings/os.lm2#L12502):**

  ```lm2
  os.thread\sdl\ShouldInit(input_state)
  ```

  <a id="worked-capi_0afe37d6128027de"></a>
  **LMX example · `SDL_ShouldInit`**

  Record the answer from `ShouldInit` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool os.thread\sdl\ShouldInit(state)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This function checks the passed in state and if initialization should be
  done, sets the status to `SDL_INIT_STATUS_INITIALIZING` and returns true.
  If another thread is already modifying this state, it will wait until
  that's done before returning.

  If this function returns true, the calling code must call
  SDL_SetInitialized() to complete the initialization.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetInitialized
  sa: SDL_ShouldQuit

  </details>

  **C implementation:** [SDL_thread.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-556)

  Source: [SDL_mutex.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-1046) · [LMX adapter: os.lm2:12495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12495) · [SDL_mutex.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-1067) · [LMX adapter: os.lm2:12495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12495)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0afe37d6128027de).

  <a id="reading-method-capi_0afe37d6128027de"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\ShouldQuit`](../../docs/core_catalog/bindings/os.lm2#L12509)

  Return whether cleanup should be done.

  **Result:** true if cleanup needs to be done, false otherwise.

  **Call shape [`SDL_ShouldQuit`](../../docs/core_catalog/bindings/os.lm2#L12509):**

  ```lm2
  os.thread\sdl\ShouldQuit(input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function checks the passed in state and if cleanup should be done,
  sets the status to `SDL_INIT_STATUS_UNINITIALIZING` and returns true.

  If this function returns true, the calling code must call
  SDL_SetInitialized() to complete the cleanup.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetInitialized
  sa: SDL_ShouldInit

  </details>

  **C implementation:** [SDL_thread.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-570)

  Source: [SDL_mutex.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-1069) · [LMX adapter: os.lm2:12495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12495) · [SDL_mutex.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-1088) · [LMX adapter: os.lm2:12495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12495)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2466b8d0bd34e555).

  <a id="reading-method-capi_2466b8d0bd34e555"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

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

- [`os.thread\cute_semaphore_create`](../../docs/core_catalog/bindings/os.lm2#L10569)

  Creates a semaphore with an initial internal value of `initial_count`. Returns NULL on failure.

  **Call shape [`cute_semaphore_create`](../../docs/core_catalog/bindings/os.lm2#L10569):**

  ```lm2
  os.thread\cute_sync\cute_semaphore_create(input_initial_count)
  ```

  **Implementation in header — source variants:** [cute_sync.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-600) · [LMX adapter: os.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10563) · [cute_sync.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-744) · [LMX adapter: os.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10563) · [cute_sync.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-928) · [LMX adapter: os.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10563) · [cute_sync.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-977) · [LMX adapter: os.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10563)

  Source: [cute_sync.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-123) · [LMX adapter: os.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10563) · [cute_sync.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-127) · [LMX adapter: os.lm2:10563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10563)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_152910621df72896).

  <a id="reading-method-capi_152910621df72896"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

  <a id="scenario-more_systems_cute_semaphore"></a>
  **Track available slots with a semaphore**

  A semaphore counts available permits. Start with two permits and acquire them using the nonblocking try operation.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsCuteSemaphore:
      return: int
      run:
          slots :os.thread\cute_sync\cute_semaphore_t os.thread\cute_sync\cute_semaphore_create(2)
          standard.assert(os.thread\cute_sync\cute_semaphore_try(@slots))
          standard.assert(os.thread\cute_sync\cute_semaphore_try(@slots))
          standard.assert(os.thread\cute_sync\cute_semaphore_try(@slots) = 0)
          standard.assert(os.thread\cute_sync\cute_semaphore_post(@slots))
          standard.assert(os.thread\cute_sync\cute_semaphore_try(@slots))
          standard.assert(os.thread\cute_sync\cute_semaphore_try(@slots) = 0)
          os.thread\cute_sync\cute_semaphore_destroy(@slots)
          standard.puts("semaphore: 2 permits consumed, 1 returned and consumed")
          return: 0
  ```

  The first two attempts succeed and the third reports no available slot. Returning one permit lets the next attempt succeed.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_semaphore.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_semaphore.lm3&lang=en&ref=main#line-1)

- [`os.thread\cute_semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L10834)

  **Call shape [`cute_semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L10834):**

  ```lm2
  os.thread\cute_sync\cute_semaphore_destroy(input_semaphore)
  ```

  **Implementation in header — source variants:** [cute_sync.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-633) · [LMX adapter: os.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10830) · [cute_sync.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-787) · [LMX adapter: os.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10830) · [cute_sync.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-959) · [LMX adapter: os.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10830) · [cute_sync.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1043) · [LMX adapter: os.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10830)

  Source: [cute_sync.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-148) · [LMX adapter: os.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10830)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_68cf45f9d492a2f7).

  <a id="reading-method-capi_68cf45f9d492a2f7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L10808)

  Automically increments the semaphore's value and then wakes a sleeping thread. Returns 1 on success, zero otherwise.

  **Call shape [`cute_semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L10808):**

  ```lm2
  os.thread\cute_sync\cute_semaphore_post(input_semaphore)
  ```

  **Implementation in header — source variants:** [cute_sync.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-608) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-752) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-937) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-990) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801)

  Source: [cute_sync.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-129) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-133) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_2cbf2cb43b92c277).

  <a id="reading-method-capi_2cbf2cb43b92c277"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_semaphore_try`](../../docs/core_catalog/bindings/os.lm2#L10814)

  Non-blocking version of `cute_semaphore_wait`. Returns 1 on success, zero otherwise.

  **Call shape [`cute_semaphore_try`](../../docs/core_catalog/bindings/os.lm2#L10814):**

  ```lm2
  os.thread\cute_sync\cute_semaphore_try(input_semaphore)
  ```

  **Implementation in header — source variants:** [cute_sync.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-615) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-772) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-942) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1002) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801)

  Source: [cute_sync.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-135) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-139) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_324231e1dc372afe).

  <a id="reading-method-capi_324231e1dc372afe"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_semaphore_value`](../../docs/core_catalog/bindings/os.lm2#L10819)

  **Call shape [`cute_semaphore_value`](../../docs/core_catalog/bindings/os.lm2#L10819):**

  ```lm2
  os.thread\cute_sync\cute_semaphore_value(input_semaphore)
  ```

  **Implementation in header — source variants:** [cute_sync.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-628) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-782) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-952) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1033) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801)

  Source: [cute_sync.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-147) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_03970cc22bab7d03).

  <a id="reading-method-capi_03970cc22bab7d03"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L10826)

  Suspends the calling thread's execution unless the semaphore's value is positive. Will decrement the value atomically afterwards. Returns 1 on success, zero otherwise.

  **Call shape [`cute_semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L10826):**

  ```lm2
  os.thread\cute_sync\cute_semaphore_wait(input_semaphore)
  ```

  **Implementation in header — source variants:** [cute_sync.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-621) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-777) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-947) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1015) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801)

  Source: [cute_sync.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-141) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801) · [cute_sync.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-146) · [LMX adapter: os.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10801)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_f3cbf45c69d469f5).

  <a id="reading-method-capi_f3cbf45c69d469f5"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L11483)

  **Call shape [`gb_semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L11483):**

  ```lm2
  os.thread\gb\semaphore_destroy(input_s)
  ```

  **Implementation in header — source variants:** [gb.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4592) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11479) · [gb.h:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4598) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11479) · [gb.h:4604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4604) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11479)

  Source: [gb.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-931) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11479)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_6e4bce6607e93e86).

  <a id="reading-method-capi_6e4bce6607e93e86"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\semaphore_init`](../../docs/core_catalog/bindings/os.lm2#L11488)

  **Call shape [`gb_semaphore_init`](../../docs/core_catalog/bindings/os.lm2#L11488):**

  ```lm2
  os.thread\gb\semaphore_init(input_s)
  ```

  **Implementation in header — source variants:** [gb.h:4591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4591) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11479) · [gb.h:4597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4597) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11479) · [gb.h:4603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4603) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11479)

  Source: [gb.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-930) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11479)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_37afd6d717e2731f).

  <a id="reading-method-capi_37afd6d717e2731f"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L11298)

  **Call shape [`gb_semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L11298):**

  ```lm2
  os.thread\gb\semaphore_post(input_s input_count)
  ```

  **Implementation in header — source variants:** [gb.h:4593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4593) · [LMX adapter: os.lm2:11292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11292) · [gb.h:4599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4599) · [LMX adapter: os.lm2:11292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11292) · [gb.h:4605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4605) · [LMX adapter: os.lm2:11292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11292)

  Source: [gb.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-932) · [LMX adapter: os.lm2:11292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11292)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_dfc83f70788bb116).

  <a id="reading-method-capi_dfc83f70788bb116"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\semaphore_release`](../../docs/core_catalog/bindings/os.lm2#L11493)

  **Call shape [`gb_semaphore_release`](../../docs/core_catalog/bindings/os.lm2#L11493):**

  ```lm2
  os.thread\gb\semaphore_release(input_s)
  ```

  **Implementation in header:** [gb.h:4588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4588) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11479)

  Source: [gb.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-933) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11479)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8dd71df9615edfa2).

  <a id="reading-method-capi_8dd71df9615edfa2"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L11498)

  **Call shape [`gb_semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L11498):**

  ```lm2
  os.thread\gb\semaphore_wait(input_s)
  ```

  **Implementation in header — source variants:** [gb.h:4594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4594) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11479) · [gb.h:4600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4600) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11479) · [gb.h:4606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4606) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11479)

  Source: [gb.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-934) · [LMX adapter: os.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11479)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_06de2943195fe284).

  <a id="reading-method-capi_06de2943195fe284"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\CreateSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12061)

  Create a semaphore.

  **Result:** a new semaphore or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12061):**

  ```lm2
  os.thread\sdl\CreateSemaphore(input_initial_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function creates a new semaphore and initializes it with the value
  `initial_value`. Each wait operation on the semaphore will atomically
  decrement the semaphore value and potentially block if the semaphore value
  is 0. Each post operation will atomically increment the semaphore value and
  wake waiting threads and allow them to retry the wait operation.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DestroySemaphore
  sa: SDL_SignalSemaphore
  sa: SDL_TryWaitSemaphore
  sa: SDL_GetSemaphoreValue
  sa: SDL_WaitSemaphore
  sa: SDL_WaitSemaphoreTimeout

  </details>

  <details>
  <summary>C implementation — source variants (8)</summary>

  - [generic/SDL_syssem.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-29)
  - [generic/SDL_syssem.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-64)
  - [n3ds/SDL_syssem.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_syssem.c&lang=en#line-34)
  - [ps2/SDL_syssem.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_syssem.c&lang=en#line-39)
  - [psp/SDL_syssem.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_syssem.c&lang=en#line-39)
  - [pthread/SDL_syssem.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syssem.c&lang=en#line-48)
  - [vita/SDL_syssem.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_syssem.c&lang=en#line-40)
  - [windows/SDL_syssem.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syssem.c&lang=en#line-300)

  </details>

  Source: [SDL_mutex.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-686) · [LMX adapter: os.lm2:12054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12054) · [SDL_mutex.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-710) · [LMX adapter: os.lm2:12054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12054)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70673d9b11c5de0b).

  <a id="reading-method-capi_70673d9b11c5de0b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\DestroySemaphore`](../../docs/core_catalog/bindings/os.lm2#L12659)

  Destroy a semaphore.

  **Call shape [`SDL_DestroySemaphore`](../../docs/core_catalog/bindings/os.lm2#L12659):**

  ```lm2
  os.thread\sdl\DestroySemaphore(input_sem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is not safe to destroy a semaphore if there are threads currently
  waiting on it.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateSemaphore

  </details>

  <details>
  <summary>C implementation — source variants (8)</summary>

  - [generic/SDL_syssem.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-35)
  - [generic/SDL_syssem.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-88)
  - [n3ds/SDL_syssem.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_syssem.c&lang=en#line-56)
  - [ps2/SDL_syssem.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_syssem.c&lang=en#line-63)
  - [psp/SDL_syssem.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_syssem.c&lang=en#line-58)
  - [pthread/SDL_syssem.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syssem.c&lang=en#line-61)
  - [vita/SDL_syssem.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_syssem.c&lang=en#line-59)
  - [windows/SDL_syssem.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syssem.c&lang=en#line-331)

  </details>

  Source: [SDL_mutex.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-712) · [LMX adapter: os.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12654) · [SDL_mutex.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-726) · [LMX adapter: os.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12654)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_907a6d8ed3685f7d).

  <a id="reading-method-capi_907a6d8ed3685f7d"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\GetSemaphoreValue`](../../docs/core_catalog/bindings/os.lm2#L12639)

  Get the current value of a semaphore.

  **Result:** the current value of the semaphore.

  **Call shape [`SDL_GetSemaphoreValue`](../../docs/core_catalog/bindings/os.lm2#L12639):**

  ```lm2
  os.thread\sdl\GetSemaphoreValue(input_sem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the current count of the semaphore

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  <details>
  <summary>C implementation — source variants (8)</summary>

  - [generic/SDL_syssem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-44)
  - [generic/SDL_syssem.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-156)
  - [n3ds/SDL_syssem.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_syssem.c&lang=en#line-95)
  - [ps2/SDL_syssem.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_syssem.c&lang=en#line-99)
  - [psp/SDL_syssem.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_syssem.c&lang=en#line-96)
  - [pthread/SDL_syssem.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syssem.c&lang=en#line-141)
  - [vita/SDL_syssem.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_syssem.c&lang=en#line-97)
  - [windows/SDL_syssem.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syssem.c&lang=en#line-341)

  </details>

  Source: [SDL_syssem.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_syssem.c&lang=en#line-98) · [SDL_mutex.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-808) · [LMX adapter: os.lm2:12632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12632)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5b02904cbe3ee3f).

  <a id="reading-method-capi_e5b02904cbe3ee3f"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\SignalSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12665)

  Atomically increment a semaphore's value and wake waiting threads.

  **Call shape [`SDL_SignalSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12665):**

  ```lm2
  os.thread\sdl\SignalSemaphore(input_sem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_TryWaitSemaphore
  sa: SDL_WaitSemaphore
  sa: SDL_WaitSemaphoreTimeout

  </details>

  <details>
  <summary>C implementation — source variants (8)</summary>

  - [generic/SDL_syssem.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-49)
  - [generic/SDL_syssem.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fgeneric%2FSDL_syssem.c&lang=en#line-169)
  - [n3ds/SDL_syssem.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fn3ds%2FSDL_syssem.c&lang=en#line-103)
  - [ps2/SDL_syssem.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fps2%2FSDL_syssem.c&lang=en#line-113)
  - [psp/SDL_syssem.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpsp%2FSDL_syssem.c&lang=en#line-110)
  - [pthread/SDL_syssem.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syssem.c&lang=en#line-156)
  - [vita/SDL_syssem.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fvita%2FSDL_syssem.c&lang=en#line-113)
  - [windows/SDL_syssem.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syssem.c&lang=en#line-346)

  </details>

  Source: [SDL_mutex.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-793) · [LMX adapter: os.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12654) · [SDL_mutex.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-806) · [LMX adapter: os.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12654)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5a48287c1db4b1e).

  <a id="reading-method-capi_c5a48287c1db4b1e"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\TryWaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12650)

  See if a semaphore has a positive value and decrement it if it does.

  **Result:** true if the wait succeeds, false if the wait would block.

  **Call shape [`SDL_TryWaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12650):**

  ```lm2
  os.thread\sdl\TryWaitSemaphore(input_sem)
  ```

  <a id="worked-capi_8cfdb17f4d01142f"></a>
  **LMX example · `SDL_TryWaitSemaphore`**

  Record the answer from `TryWaitSemaphore` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool os.thread\sdl\TryWaitSemaphore(sem)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This function checks to see if the semaphore pointed to by `sem` has a
  positive value and atomically decrements the semaphore value if it does. If
  the semaphore doesn't have a positive value, the function immediately
  returns false.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SignalSemaphore
  sa: SDL_WaitSemaphore
  sa: SDL_WaitSemaphoreTimeout

  </details>

  **C implementation:** [SDL_thread.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-522)

  Source: [SDL_mutex.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-750) · [LMX adapter: os.lm2:12643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12643) · [SDL_mutex.h:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-769) · [LMX adapter: os.lm2:12643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12643)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cfdb17f4d01142f).

  <a id="reading-method-capi_8cfdb17f4d01142f"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\WaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12671)

  Wait until a semaphore has a positive value and then decrements it.

  **Call shape [`SDL_WaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L12671):**

  ```lm2
  os.thread\sdl\WaitSemaphore(input_sem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function suspends the calling thread until the semaphore pointed to by
  `sem` has a positive value, and then atomically decrement the semaphore
  value.

  This function is the equivalent of calling SDL_WaitSemaphoreTimeout() with
  a time length of -1.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SignalSemaphore
  sa: SDL_TryWaitSemaphore
  sa: SDL_WaitSemaphoreTimeout

  </details>

  **C implementation:** [SDL_thread.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-517)

  Source: [SDL_mutex.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-728) · [LMX adapter: os.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12654) · [SDL_mutex.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-748) · [LMX adapter: os.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12654)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22468c98da2017cd).

  <a id="reading-method-capi_22468c98da2017cd"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\WaitSemaphoreTimeout`](../../docs/core_catalog/bindings/os.lm2#L12311)

  Wait until a semaphore has a positive value and then decrements it.

  **Result:** true if the wait succeeds or false if the wait times out.

  **Call shape [`SDL_WaitSemaphoreTimeout`](../../docs/core_catalog/bindings/os.lm2#L12311):**

  ```lm2
  os.thread\sdl\WaitSemaphoreTimeout(input_sem input_timeoutMS)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function suspends the calling thread until either the semaphore
  pointed to by `sem` has a positive value or the specified time has elapsed.
  If the call is successful it will atomically decrement the semaphore value.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SignalSemaphore
  sa: SDL_TryWaitSemaphore
  sa: SDL_WaitSemaphore

  </details>

  **C implementation:** [SDL_thread.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-527)

  Source: [SDL_mutex.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-771) · [LMX adapter: os.lm2:12302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12302) · [SDL_mutex.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-791) · [LMX adapter: os.lm2:12302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12302)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_769c7b1d50571927).

  <a id="reading-method-capi_769c7b1d50571927"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

### Condition variables

Waiting is associated with a mutex and a predicate; signaling wakes waiting threads.

| Arguments | Purpose and use |
| --- | --- |
| `cond`, `cv`, `mutex`, `mtx` | A condition is associated with state protected by a mutex. Wait is called with the mutex locked, releases it while waiting and reacquires it before returning. |
| `timeout`, `timeoutMS`, `ts`, `pool` | APR timeout is relative microseconds; SDL timeoutMS is milliseconds (-1 for unlimited); cnd_timedwait ts is an absolute UTC deadline. A pool owns the APR condition. |

- [`os.thread\thread_cond_broadcast`](../../docs/core_catalog/bindings/os.lm2#L9759)

  Signals all threads blocking on the given condition variable. Each thread that was signaled is then scheduled to wake up and acquire the associated mutex. This will happen in a serialized manner. If no threads are waiting on the condition variable, nothing happens.

  **Call shape [`apr_thread_cond_broadcast`](../../docs/core_catalog/bindings/os.lm2#L9759):**

  ```lm2
  os.thread\apr\thread_cond_broadcast(input_cond)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread_cond.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=en#line-159)
  - [netware/thread_cond.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=en#line-94)
  - [os2/thread_cond.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=en#line-164)
  - [unix/thread_cond.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=en#line-125)
  - [win32/thread_cond.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=en#line-169)

  </details>

  Source: [apr_thread_cond.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=en#line-110) · [LMX adapter: os.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9751) · [apr_thread_cond.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=en#line-117) · [LMX adapter: os.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9751)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4a4f0d687a25bb69).

  <a id="reading-method-capi_4a4f0d687a25bb69"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_cond_create`](../../docs/core_catalog/bindings/os.lm2#L9278)

  Create and initialize a condition variable that can be used to signal and schedule threads in a single process.

  **Call shape [`apr_thread_cond_create`](../../docs/core_catalog/bindings/os.lm2#L9278):**

  ```lm2
  os.thread\apr\thread_cond_create(input_cond input_pool)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread_cond.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=en#line-49)
  - [netware/thread_cond.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=en#line-35)
  - [os2/thread_cond.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=en#line-47)
  - [unix/thread_cond.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=en#line-38)
  - [win32/thread_cond.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=en#line-35)

  </details>

  Source: [apr_thread_cond.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=en#line-52) · [LMX adapter: os.lm2:9270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9270) · [apr_thread_cond.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=en#line-59) · [LMX adapter: os.lm2:9270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9270)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_658f656c34840ce4).

  <a id="reading-method-capi_658f656c34840ce4"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_cond_destroy`](../../docs/core_catalog/bindings/os.lm2#L9765)

  Destroy the condition variable and free the associated memory.

  **Call shape [`apr_thread_cond_destroy`](../../docs/core_catalog/bindings/os.lm2#L9765):**

  ```lm2
  os.thread\apr\thread_cond_destroy(input_cond)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread_cond.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=en#line-175)
  - [netware/thread_cond.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=en#line-100)
  - [os2/thread_cond.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=en#line-187)
  - [unix/thread_cond.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=en#line-138)
  - [win32/thread_cond.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=en#line-59)

  </details>

  Source: [apr_thread_cond.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=en#line-119) · [LMX adapter: os.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9751) · [apr_thread_cond.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=en#line-123) · [LMX adapter: os.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9751)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9ad0c362b679e0a7).

  <a id="reading-method-capi_9ad0c362b679e0a7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_cond_signal`](../../docs/core_catalog/bindings/os.lm2#L9773)

  Signals a single thread, if one exists, that is blocking on the given condition variable. That thread is then scheduled to wake up and acquire the associated mutex. Although it is not required, if predictable scheduling is desired, that mutex must be locked while calling this function. If no threads are waiting on the condition variable, nothing happens.

  **Call shape [`apr_thread_cond_signal`](../../docs/core_catalog/bindings/os.lm2#L9773):**

  ```lm2
  os.thread\apr\thread_cond_signal(input_cond)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread_cond.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=en#line-143)
  - [netware/thread_cond.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=en#line-88)
  - [os2/thread_cond.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=en#line-141)
  - [unix/thread_cond.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=en#line-112)
  - [win32/thread_cond.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=en#line-150)

  </details>

  Source: [apr_thread_cond.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=en#line-100) · [LMX adapter: os.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9751) · [apr_thread_cond.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=en#line-108) · [LMX adapter: os.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9751)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5a0176a86e5dc358).

  <a id="reading-method-capi_5a0176a86e5dc358"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_cond_timedwait`](../../docs/core_catalog/bindings/os.lm2#L9051)

  Put the active calling thread to sleep until signaled to wake up or the timeout is reached. Each condition variable must be associated with a mutex, and that mutex must be locked before calling this function, or the behavior will be undefined. As the calling thread is put to sleep, the given mutex will be simultaneously released; and as this thread wakes up the lock is again simultaneously acquired.

  **Call shape [`apr_thread_cond_timedwait`](../../docs/core_catalog/bindings/os.lm2#L9051):**

  ```lm2
  os.thread\apr\thread_cond_timedwait(input_cond input_mutex input_timeout)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread_cond.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=en#line-136)
  - [netware/thread_cond.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=en#line-67)
  - [os2/thread_cond.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=en#line-130)
  - [unix/thread_cond.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=en#line-77)
  - [win32/thread_cond.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=en#line-143)

  </details>

  Source: [apr_thread_cond.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=en#line-80) · [LMX adapter: os.lm2:9036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9036) · [apr_thread_cond.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=en#line-96) · [LMX adapter: os.lm2:9036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9036)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8dee70d327cfd42e).

  <a id="reading-method-capi_8dee70d327cfd42e"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_cond_wait`](../../docs/core_catalog/bindings/os.lm2#L9031)

  Put the active calling thread to sleep until signaled to wake up. Each condition variable must be associated with a mutex, and that mutex must be locked before calling this function, or the behavior will be undefined. As the calling thread is put to sleep, the given mutex will be simultaneously released; and as this thread wakes up the lock is again simultaneously acquired. Spurious wakeups may occur. Before and after every call to wait on a condition variable, the caller should test whether the condition is already met.

  **Call shape [`apr_thread_cond_wait`](../../docs/core_catalog/bindings/os.lm2#L9031):**

  ```lm2
  os.thread\apr\thread_cond_wait(input_cond input_mutex)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread_cond.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fthread_cond.c&lang=en#line-130)
  - [netware/thread_cond.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fthread_cond.c&lang=en#line-59)
  - [os2/thread_cond.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fthread_cond.c&lang=en#line-122)
  - [unix/thread_cond.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fthread_cond.c&lang=en#line-63)
  - [win32/thread_cond.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fthread_cond.c&lang=en#line-137)

  </details>

  Source: [apr_thread_cond.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=en#line-62) · [LMX adapter: os.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9019) · [apr_thread_cond.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_cond.h&lang=en#line-77) · [LMX adapter: os.lm2:9019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9019)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bf894035f4d34ff3).

  <a id="reading-method-capi_bf894035f4d34ff3"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cnd_broadcast`](../../docs/core_catalog/bindings/os.lm2#L13074)

  Broadcast a condition variable. Unblocks all of the threads that are blocked on the given condition variable at the time of the call. If no threads are blocked on the condition variable at the time of the call, the function does nothing and return success.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`cnd_broadcast`](../../docs/core_catalog/bindings/os.lm2#L13074):**

  ```lm2
  os.thread\tinycthread\cnd_broadcast(input_cond)
  ```

  **C implementation:** [tinycthread.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-205)

  Source: [tinycthread.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-271) · [LMX adapter: os.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13065) · [tinycthread.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-279) · [LMX adapter: os.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13065)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_29328a620c741055).

  <a id="reading-method-capi_29328a620c741055"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cnd_destroy`](../../docs/core_catalog/bindings/os.lm2#L13099)

  Release any resources used by the given condition variable.

  **Call shape [`cnd_destroy`](../../docs/core_catalog/bindings/os.lm2#L13099):**

  ```lm2
  os.thread\tinycthread\cnd_destroy(input_cond)
  ```

  **C implementation:** [tinycthread.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-163)

  Source: [tinycthread.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-256) · [LMX adapter: os.lm2:13094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13094) · [tinycthread.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-259) · [LMX adapter: os.lm2:13094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13094)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_d840eefd9d5ec224).

  <a id="reading-method-capi_d840eefd9d5ec224"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cnd_init`](../../docs/core_catalog/bindings/os.lm2#L13081)

  Create a condition variable object.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`cnd_init`](../../docs/core_catalog/bindings/os.lm2#L13081):**

  ```lm2
  os.thread\tinycthread\cnd_init(input_cond)
  ```

  **C implementation:** [tinycthread.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-134)

  Source: [tinycthread.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-249) · [LMX adapter: os.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13065) · [tinycthread.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-254) · [LMX adapter: os.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13065)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_2276719ae21a476a).

  <a id="reading-method-capi_2276719ae21a476a"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cnd_signal`](../../docs/core_catalog/bindings/os.lm2#L13090)

  Signal a condition variable. Unblocks one of the threads that are blocked on the given condition variable at the time of the call. If no threads are blocked on the condition variable at the time of the call, the function does nothing and return success.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`cnd_signal`](../../docs/core_catalog/bindings/os.lm2#L13090):**

  ```lm2
  os.thread\tinycthread\cnd_signal(input_cond)
  ```

  **C implementation:** [tinycthread.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-180)

  Source: [tinycthread.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-261) · [LMX adapter: os.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13065) · [tinycthread.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-269) · [LMX adapter: os.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13065)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_f98b5b27791c87b1).

  <a id="reading-method-capi_f98b5b27791c87b1"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cnd_timedwait`](../../docs/core_catalog/bindings/os.lm2#L12934)

  Wait for a condition variable to become signaled. The function atomically unlocks the given mutex and endeavors to block until the given condition variable is signaled by a call to cnd_signal or to cnd_broadcast, or until after the specified time. When the calling thread becomes unblocked it locks the mutex before it returns. thrd_error if the request could not be honored.

  **Result:** `thrd_success` upon success, or `thrd_timeout` if the time
  specified in the call was reached without acquiring the requested resource, or

  **Call shape [`cnd_timedwait`](../../docs/core_catalog/bindings/os.lm2#L12934):**

  ```lm2
  os.thread\tinycthread\cnd_timedwait(input_cond input_mtx input_ts)
  ```

  **C implementation:** [tinycthread.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-288)

  Source: [tinycthread.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-293) · [LMX adapter: os.lm2:12920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12920) · [tinycthread.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-305) · [LMX adapter: os.lm2:12920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12920)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_6cd86149e05ecfa6).

  <a id="reading-method-capi_6cd86149e05ecfa6"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cnd_wait`](../../docs/core_catalog/bindings/os.lm2#L12915)

  Wait for a condition variable to become signaled. The function atomically unlocks the given mutex and endeavors to block until the given condition variable is signaled by a call to cnd_signal or to cnd_broadcast. When the calling thread becomes unblocked it locks the mutex before it returns.

  **Result:** `thrd_success` on success, or `thrd_error` if the request could
  not be honored.

  **Call shape [`cnd_wait`](../../docs/core_catalog/bindings/os.lm2#L12915):**

  ```lm2
  os.thread\tinycthread\cnd_wait(input_cond input_mtx)
  ```

  **C implementation:** [tinycthread.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-279)

  Source: [tinycthread.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-281) · [LMX adapter: os.lm2:12904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12904) · [tinycthread.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-291) · [LMX adapter: os.lm2:12904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12904)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinycthread.md#method-capi_7940997da910fc59).

  <a id="reading-method-capi_7940997da910fc59"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\BroadcastCondition`](../../docs/core_catalog/bindings/os.lm2#L12478)

  Restart all threads that are waiting on the condition variable.

  **Call shape [`SDL_BroadcastCondition`](../../docs/core_catalog/bindings/os.lm2#L12478):**

  ```lm2
  os.thread\sdl\BroadcastCondition(input_cond)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Restart all threads that are waiting on the condition variable

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SignalCondition
  sa: SDL_WaitCondition
  sa: SDL_WaitConditionTimeout

  </details>

  **C implementation — source variants:** [SDL_syscond.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=en#line-88) · [SDL_syscond_cv.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syscond_cv.c&lang=en#line-210)

  Source: [SDL_syscond.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=en#line-87) · [SDL_mutex.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-889) · [LMX adapter: os.lm2:12473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12473)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51d43ee2819bc7ea).

  <a id="reading-method-capi_51d43ee2819bc7ea"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\CreateCondition`](../../docs/core_catalog/bindings/os.lm2#L12392)

  Create a condition variable.

  **Result:** a new condition variable or NULL on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_CreateCondition`](../../docs/core_catalog/bindings/os.lm2#L12392):**

  ```lm2
  os.thread\sdl\CreateCondition()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a condition variable

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_BroadcastCondition
  sa: SDL_SignalCondition
  sa: SDL_WaitCondition
  sa: SDL_WaitConditionTimeout
  sa: SDL_DestroyCondition

  </details>

  **C implementation — source variants:** [SDL_syscond.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=en#line-43) · [SDL_syscond_cv.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syscond_cv.c&lang=en#line-157)

  Source: [SDL_syscond.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=en#line-42) · [SDL_mutex.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-843) · [LMX adapter: os.lm2:12385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12385)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90b9fa30a63ee1ff).

  <a id="reading-method-capi_90b9fa30a63ee1ff"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\DestroyCondition`](../../docs/core_catalog/bindings/os.lm2#L12484)

  Destroy a condition variable.

  **Call shape [`SDL_DestroyCondition`](../../docs/core_catalog/bindings/os.lm2#L12484):**

  ```lm2
  os.thread\sdl\DestroyCondition(input_cond)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Destroy a condition variable

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateCondition

  </details>

  **C implementation — source variants:** [SDL_syscond.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=en#line-69) · [SDL_syscond_cv.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syscond_cv.c&lang=en#line-194)

  Source: [SDL_syscond.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=en#line-68) · [SDL_mutex.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-861) · [LMX adapter: os.lm2:12473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12473)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c9d9f8443a7194c).

  <a id="reading-method-capi_2c9d9f8443a7194c"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\SignalCondition`](../../docs/core_catalog/bindings/os.lm2#L12490)

  Restart one of the threads that are waiting on the condition variable.

  **Call shape [`SDL_SignalCondition`](../../docs/core_catalog/bindings/os.lm2#L12490):**

  ```lm2
  os.thread\sdl\SignalCondition(input_cond)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Restart one of the threads that are waiting on the condition variable

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_BroadcastCondition
  sa: SDL_WaitCondition
  sa: SDL_WaitConditionTimeout

  </details>

  **C implementation — source variants:** [SDL_syscond.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=en#line-78) · [SDL_syscond_cv.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fwindows%2FSDL_syscond_cv.c&lang=en#line-201)

  Source: [SDL_syscond.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2Fpthread%2FSDL_syscond.c&lang=en#line-77) · [SDL_mutex.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-874) · [LMX adapter: os.lm2:12473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12473)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_290864872afa3197).

  <a id="reading-method-capi_290864872afa3197"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\WaitCondition`](../../docs/core_catalog/bindings/os.lm2#L12221)

  Wait until a condition variable is signaled.

  **Call shape [`SDL_WaitCondition`](../../docs/core_catalog/bindings/os.lm2#L12221):**

  ```lm2
  os.thread\sdl\WaitCondition(input_cond input_mutex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function unlocks the specified `mutex` and waits for another thread to
  call SDL_SignalCondition() or SDL_BroadcastCondition() on the condition
  variable `cond`. Once the condition variable is signaled, the mutex is
  re-locked and the function returns.

  The mutex must be locked before calling this function. Locking the mutex
  recursively (more than once) is not supported and leads to undefined
  behavior.

  This function is the equivalent of calling SDL_WaitConditionTimeout() with
  a time length of -1.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_BroadcastCondition
  sa: SDL_SignalCondition
  sa: SDL_WaitConditionTimeout

  </details>

  **C implementation:** [SDL_thread.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-539)

  Source: [SDL_mutex.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-904) · [LMX adapter: os.lm2:12214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12214) · [SDL_mutex.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-930) · [LMX adapter: os.lm2:12214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12214)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2445621af938320e).

  <a id="reading-method-capi_2445621af938320e"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\WaitConditionTimeout`](../../docs/core_catalog/bindings/os.lm2#L12237)

  Wait until a condition variable is signaled or a certain time has passed.

  **Result:** true if the condition variable is signaled, false if the condition
  is not signaled in the allotted time.

  **Call shape [`SDL_WaitConditionTimeout`](../../docs/core_catalog/bindings/os.lm2#L12237):**

  ```lm2
  os.thread\sdl\WaitConditionTimeout(input_cond input_mutex input_timeoutMS)
  ```

  <a id="worked-capi_6f804628e2256a20"></a>
  **LMX example · `SDL_WaitConditionTimeout`**

  Record the answer from `WaitConditionTimeout` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool os.thread\sdl\WaitConditionTimeout(cond mutex timeoutMS)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This function unlocks the specified `mutex` and waits for another thread to
  call SDL_SignalCondition() or SDL_BroadcastCondition() on the condition
  variable `cond`, or for the specified time to elapse. Once the condition
  variable is signaled or the time elapsed, the mutex is re-locked and the
  function returns.

  The mutex must be locked before calling this function. Locking the mutex
  recursively (more than once) is not supported and leads to undefined
  behavior.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_BroadcastCondition
  sa: SDL_SignalCondition
  sa: SDL_WaitCondition

  </details>

  **C implementation:** [SDL_thread.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fthread%2FSDL_thread.c&lang=en#line-544)

  Source: [SDL_mutex.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-932) · [LMX adapter: os.lm2:12226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12226) · [SDL_mutex.h:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mutex.h&lang=en#line-960) · [LMX adapter: os.lm2:12226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12226)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f804628e2256a20).

  <a id="reading-method-capi_6f804628e2256a20"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_cv_wait`](../../docs/core_catalog/bindings/os.lm2#L10651)

  Places a thread to wait on the condition variable. Returns 1 on success, zero otherwise.

  **Call shape [`cute_cv_wait`](../../docs/core_catalog/bindings/os.lm2#L10651):**

  ```lm2
  os.thread\cute_sync\cute_cv_wait(input_cv input_mutex)
  ```

  **Implementation in header — source variants:** [cute_sync.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-588) · [LMX adapter: os.lm2:10643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10643) · [cute_sync.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-733) · [LMX adapter: os.lm2:10643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10643) · [cute_sync.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-916) · [LMX adapter: os.lm2:10643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10643)

  Source: [cute_sync.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-116) · [LMX adapter: os.lm2:10643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10643) · [cute_sync.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-120) · [LMX adapter: os.lm2:10643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10643)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_56735de19e06366b).

  <a id="reading-method-capi_56735de19e06366b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_cv_create`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_4db5a852c15c5a59)

  Constructs a condition variable, used to sleep or wake threads.

  **Call form `cute_cv_create`:** C99 f() does not establish the argument contract

  **Implementation in header — source variants:** [cute_sync.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-567) · [LMX description: bundles_extra_cute_sync.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-60) · [cute_sync.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-713) · [LMX description: bundles_extra_cute_sync.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-60) · [cute_sync.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-896) · [LMX description: bundles_extra_cute_sync.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-60)

  Source: [cute_sync.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-99) · [LMX description: bundles_extra_cute_sync.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-60) · [cute_sync.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-102) · [LMX description: bundles_extra_cute_sync.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-60)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_4db5a852c15c5a59).

  <a id="reading-method-capi_4db5a852c15c5a59"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_cv_destroy`](../../docs/core_catalog/bindings/os.lm2#L10731)

  **Call shape [`cute_cv_destroy`](../../docs/core_catalog/bindings/os.lm2#L10731):**

  ```lm2
  os.thread\cute_sync\cute_cv_destroy(input_cv)
  ```

  **Implementation in header — source variants:** [cute_sync.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-595) · [LMX adapter: os.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10727) · [cute_sync.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-738) · [LMX adapter: os.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10727) · [cute_sync.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-921) · [LMX adapter: os.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10727)

  Source: [cute_sync.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-121) · [LMX adapter: os.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10727)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_463fce82a5ff5123).

  <a id="reading-method-capi_463fce82a5ff5123"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_cv_wake_all`](../../docs/core_catalog/bindings/os.lm2#L10716)

  Signals all sleeping threads to wake that are waiting on the condition variable. Returns 1 on success, zero otherwise.

  **Call shape [`cute_cv_wake_all`](../../docs/core_catalog/bindings/os.lm2#L10716):**

  ```lm2
  os.thread\cute_sync\cute_cv_wake_all(input_cv)
  ```

  **Implementation in header — source variants:** [cute_sync.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-574) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10709) · [cute_sync.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-721) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10709) · [cute_sync.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-904) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10709)

  Source: [cute_sync.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-104) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10709) · [cute_sync.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-108) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10709)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_bb4c907529177bf3).

  <a id="reading-method-capi_bb4c907529177bf3"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_cv_wake_one`](../../docs/core_catalog/bindings/os.lm2#L10723)

  Signals a single thread to wake that are waiting on the condition variable. Returns 1 on success, zero otherwise.

  **Call shape [`cute_cv_wake_one`](../../docs/core_catalog/bindings/os.lm2#L10723):**

  ```lm2
  os.thread\cute_sync\cute_cv_wake_one(input_cv)
  ```

  **Implementation in header — source variants:** [cute_sync.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-581) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10709) · [cute_sync.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-727) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10709) · [cute_sync.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-910) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10709)

  Source: [cute_sync.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-110) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10709) · [cute_sync.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-114) · [LMX adapter: os.lm2:10709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10709)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_8e73aebd5dcff0d1).

  <a id="reading-method-capi_8e73aebd5dcff0d1"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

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

- [`os.thread\AddAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12143)

  Add to an atomic variable.

  **Result:** the previous value of the atomic variable.

  **Call shape [`SDL_AddAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12143):**

  ```lm2
  os.thread\sdl\AddAtomicInt(input_a input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function also acts as a full memory barrier.

  ***Note: If you don't know what this function is for, you shouldn't use
  it!***

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AtomicDecRef
  sa: SDL_AtomicIncRef

  </details>

  **C implementation:** [SDL_atomic.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-254)

  Source: [SDL_atomic.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-464) · [LMX adapter: os.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12134) · [SDL_atomic.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-483) · [LMX adapter: os.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12134)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb97dedcb980c32f).

  <a id="reading-method-capi_cb97dedcb980c32f"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\AddAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12209)

  Add to an atomic variable.

  **Result:** the previous value of the atomic variable.

  **Call shape [`SDL_AddAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12209):**

  ```lm2
  os.thread\sdl\AddAtomicU32(input_a input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function also acts as a full memory barrier.

  ***Note: If you don't know what this function is for, you shouldn't use
  it!***

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_atomic.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-275)

  Source: [SDL_atomic.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-609) · [LMX adapter: os.lm2:12200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12200) · [SDL_atomic.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-625) · [LMX adapter: os.lm2:12200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12200)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56490eb1c5919abd).

  <a id="reading-method-capi_56490eb1c5919abd"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\CompareAndSwapAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12166)

  Set an atomic variable to a new value if it is currently an old value.

  **Result:** true if the atomic variable was set, false otherwise.

  **Call shape [`SDL_CompareAndSwapAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12166):**

  ```lm2
  os.thread\sdl\CompareAndSwapAtomicInt(input_a input_oldval input_newval)
  ```

  <a id="worked-capi_38e33d8ac808dfd2"></a>
  **LMX example · `SDL_CompareAndSwapAtomicInt`**

  Record the answer from `CompareAndSwapAtomicInt` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool os.thread\sdl\CompareAndSwapAtomicInt(a oldval newval)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  ***Note: If you don't know what this function is for, you shouldn't use
  it!***

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAtomicInt
  sa: SDL_SetAtomicInt

  </details>

  **C implementation:** [SDL_atomic.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-94)

  Source: [SDL_atomic.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-407) · [LMX adapter: os.lm2:12156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12156) · [SDL_atomic.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-425) · [LMX adapter: os.lm2:12156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12156)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38e33d8ac808dfd2).

  <a id="reading-method-capi_38e33d8ac808dfd2"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\CompareAndSwapAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12371)

  Set a pointer to a new value if it is currently an old value.

  **Result:** true if the pointer was set, false otherwise.

  **Call shape [`SDL_CompareAndSwapAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12371):**

  ```lm2
  os.thread\sdl\CompareAndSwapAtomicPointer(input_a input_oldval input_newval)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ***Note: If you don't know what this function is for, you shouldn't use
  it!***

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CompareAndSwapAtomicInt
  sa: SDL_GetAtomicPointer
  sa: SDL_SetAtomicPointer

  </details>

  **C implementation:** [SDL_atomic.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-150)

  Source: [SDL_atomic.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-627) · [LMX adapter: os.lm2:12361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12361) · [SDL_atomic.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-646) · [LMX adapter: os.lm2:12361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12361)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92aa93bb85b8e233).

  <a id="reading-method-capi_92aa93bb85b8e233"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\CompareAndSwapAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12195)

  Set an atomic variable to a new value if it is currently an old value.

  **Result:** true if the atomic variable was set, false otherwise.

  **Call shape [`SDL_CompareAndSwapAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12195):**

  ```lm2
  os.thread\sdl\CompareAndSwapAtomicU32(input_a input_oldval input_newval)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ***Note: If you don't know what this function is for, you shouldn't use
  it!***

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAtomicU32
  sa: SDL_SetAtomicU32

  </details>

  **C implementation:** [SDL_atomic.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-122)

  Source: [SDL_atomic.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-552) · [LMX adapter: os.lm2:12185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12185) · [SDL_atomic.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-570) · [LMX adapter: os.lm2:12185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12185)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42542b04429833fc).

  <a id="reading-method-capi_42542b04429833fc"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\GetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12456)

  Get the value of an atomic variable.

  **Result:** the current value of an atomic variable.

  **Call shape [`SDL_GetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12456):**

  ```lm2
  os.thread\sdl\GetAtomicInt(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ***Note: If you don't know what this function is for, you shouldn't use
  it!***

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAtomicInt

  </details>

  **C implementation:** [SDL_atomic.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-296)

  Source: [SDL_atomic.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-447) · [LMX adapter: os.lm2:12449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12449) · [SDL_atomic.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-462) · [LMX adapter: os.lm2:12449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12449)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b5ec763bd89dae5b).

  <a id="reading-method-capi_b5ec763bd89dae5b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\GetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12767)

  Get the value of a pointer atomically.

  **Result:** the current value of a pointer.

  **Call shape [`SDL_GetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12767):**

  ```lm2
  os.thread\sdl\GetAtomicPointer(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ***Note: If you don't know what this function is for, you shouldn't use
  it!***

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CompareAndSwapAtomicPointer
  sa: SDL_SetAtomicPointer

  </details>

  **C implementation:** [SDL_atomic.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-353)

  Source: [SDL_atomic.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-667) · [LMX adapter: os.lm2:12760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12760) · [SDL_atomic.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-683) · [LMX adapter: os.lm2:12760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12760)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bdff7beb77e687bf).

  <a id="reading-method-capi_bdff7beb77e687bf"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\GetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12468)

  Get the value of an atomic variable.

  **Result:** the current value of an atomic variable.

  **Call shape [`SDL_GetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12468):**

  ```lm2
  os.thread\sdl\GetAtomicU32(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ***Note: If you don't know what this function is for, you shouldn't use
  it!***

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAtomicU32

  </details>

  **C implementation:** [SDL_atomic.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-324)

  Source: [SDL_atomic.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-592) · [LMX adapter: os.lm2:12461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12461) · [SDL_atomic.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-607) · [LMX adapter: os.lm2:12461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12461)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c33266f88aa19205).

  <a id="reading-method-capi_c33266f88aa19205"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\SetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12151)

  Set an atomic variable to a value.

  **Result:** the previous value of the atomic variable.

  **Call shape [`SDL_SetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L12151):**

  ```lm2
  os.thread\sdl\SetAtomicInt(input_a input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function also acts as a full memory barrier.

  ***Note: If you don't know what this function is for, you shouldn't use
  it!***

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAtomicInt

  </details>

  **C implementation:** [SDL_atomic.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-178)

  Source: [SDL_atomic.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-427) · [LMX adapter: os.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12134) · [SDL_atomic.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-445) · [LMX adapter: os.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12134)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_561dae3913b891a4).

  <a id="reading-method-capi_561dae3913b891a4"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\SetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12356)

  Set a pointer to a value atomically.

  **Result:** the previous value of the pointer.

  **Call shape [`SDL_SetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L12356):**

  ```lm2
  os.thread\sdl\SetAtomicPointer(input_a input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ***Note: If you don't know what this function is for, you shouldn't use
  it!***

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CompareAndSwapAtomicPointer
  sa: SDL_GetAtomicPointer

  </details>

  **C implementation:** [SDL_atomic.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-230)

  Source: [SDL_atomic.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-648) · [LMX adapter: os.lm2:12347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12347) · [SDL_atomic.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-665) · [LMX adapter: os.lm2:12347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12347)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a28119b5d0cc3af).

  <a id="reading-method-capi_8a28119b5d0cc3af"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\SetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12180)

  Set an atomic variable to a value.

  **Result:** the previous value of the atomic variable.

  **Call shape [`SDL_SetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L12180):**

  ```lm2
  os.thread\sdl\SetAtomicU32(input_a input_v)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function also acts as a full memory barrier.

  ***Note: If you don't know what this function is for, you shouldn't use
  it!***

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAtomicU32

  </details>

  **C implementation:** [SDL_atomic.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-204)

  Source: [SDL_atomic.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-572) · [LMX adapter: os.lm2:12171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12171) · [SDL_atomic.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-590) · [LMX adapter: os.lm2:12171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12171)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5a52a5bf9d4c404).

  <a id="reading-method-capi_e5a52a5bf9d4c404"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_add32`](../../docs/core_catalog/bindings/os.lm2#L9431)

  atomically add 'val' to an apr_uint32_t

  **Result:** old value pointed to by mem

  **Call shape [`apr_atomic_add32`](../../docs/core_catalog/bindings/os.lm2#L9431):**

  ```lm2
  os.thread\apr\atomic_add32(input_mem input_val)
  ```

  <details>
  <summary>C implementation — source variants (9)</summary>

  - [netware/apr_atomic.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-30)
  - [atomic.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-30)
  - [builtins.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-62)
  - [ia32.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-40)
  - [mutex.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-111)
  - [ppc.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-59)
  - [s390.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-56)
  - [solaris.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-42)
  - [win32/apr_atomic.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-24)

  </details>

  Source: [apr_atomic.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-68) · [LMX adapter: os.lm2:9422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9422) · [apr_atomic.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-74) · [LMX adapter: os.lm2:9422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9422)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_77f1eca4c5ef643e).

  <a id="reading-method-capi_77f1eca4c5ef643e"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_add64`](../../docs/core_catalog/bindings/os.lm2#L9486)

  atomically add 'val' to an apr_uint64_t

  **Result:** old value pointed to by mem

  **Call shape [`apr_atomic_add64`](../../docs/core_catalog/bindings/os.lm2#L9486):**

  ```lm2
  os.thread\apr\atomic_add64(input_mem input_val)
  ```

  **C implementation — source variants:** [builtins64.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-53) · [mutex64.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-118) · [apr_atomic64.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-26)

  Source: [apr_atomic.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-135) · [LMX adapter: os.lm2:9477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9477) · [apr_atomic.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-141) · [LMX adapter: os.lm2:9477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9477)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3b69c55fe7ebdd1a).

  <a id="reading-method-capi_3b69c55fe7ebdd1a"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_cas32`](../../docs/core_catalog/bindings/os.lm2#L9472)

  compare an apr_uint32_t's value with 'cmp'. If they are the same swap the value with 'with'

  **Result:** the old value of *mem

  **Call shape [`apr_atomic_cas32`](../../docs/core_catalog/bindings/os.lm2#L9472):**

  ```lm2
  os.thread\apr\atomic_cas32(input_mem input_with input_cmp)
  ```

  <details>
  <summary>C implementation — source variants (9)</summary>

  - [netware/apr_atomic.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-55)
  - [atomic.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-78)
  - [builtins.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-98)
  - [ia32.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-74)
  - [mutex.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-149)
  - [ppc.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-134)
  - [s390.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-92)
  - [solaris.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-62)
  - [win32/apr_atomic.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-80)

  </details>

  Source: [apr_atomic.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-97) · [LMX adapter: os.lm2:9462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9462) · [apr_atomic.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-105) · [LMX adapter: os.lm2:9462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9462)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_12665e4fc12cd068).

  <a id="reading-method-capi_12665e4fc12cd068"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_cas64`](../../docs/core_catalog/bindings/os.lm2#L9527)

  compare an apr_uint64_t's value with 'cmp'. If they are the same swap the value with 'with'

  **Result:** the old value of *mem

  **Call shape [`apr_atomic_cas64`](../../docs/core_catalog/bindings/os.lm2#L9527):**

  ```lm2
  os.thread\apr\atomic_cas64(input_mem input_with input_cmp)
  ```

  **C implementation — source variants:** [builtins64.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-89) · [mutex64.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-156) · [apr_atomic64.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-73)

  Source: [apr_atomic.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-164) · [LMX adapter: os.lm2:9517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9517) · [apr_atomic.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-172) · [LMX adapter: os.lm2:9517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9517)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c1c7ee2bd6f657a8).

  <a id="reading-method-capi_c1c7ee2bd6f657a8"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_casptr`](../../docs/core_catalog/bindings/os.lm2#L9557)

  compare the pointer's value with cmp. If they are the same swap the value with 'with'

  **Result:** the old value of the pointer

  **Call shape [`apr_atomic_casptr`](../../docs/core_catalog/bindings/os.lm2#L9557):**

  ```lm2
  os.thread\apr\atomic_casptr(input_mem input_with input_cmp)
  ```

  <details>
  <summary>C implementation — source variants (10)</summary>

  - [netware/apr_atomic.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-70)
  - [atomic.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-88)
  - [atomic.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-98)
  - [builtins.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-119)
  - [ia32.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-96)
  - [mutex.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-178)
  - [ppc.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-174)
  - [s390.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-117)
  - [solaris.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-73)
  - [win32/apr_atomic.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-90)

  </details>

  Source: [apr_atomic.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-183) · [LMX adapter: os.lm2:9546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9546) · [apr_atomic.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-191) · [LMX adapter: os.lm2:9546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9546)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_87f87f4135af563a).

  <a id="reading-method-capi_87f87f4135af563a"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_dec32`](../../docs/core_catalog/bindings/os.lm2#L9919)

  atomically decrement an apr_uint32_t by 1

  **Result:** zero if the value becomes zero on decrement, otherwise non-zero

  **Call shape [`apr_atomic_dec32`](../../docs/core_catalog/bindings/os.lm2#L9919):**

  ```lm2
  os.thread\apr\atomic_dec32(input_mem)
  ```

  <details>
  <summary>C implementation — source variants (9)</summary>

  - [netware/apr_atomic.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-65)
  - [atomic.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-56)
  - [builtins.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-89)
  - [ia32.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-62)
  - [mutex.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-136)
  - [ppc.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-115)
  - [s390.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-87)
  - [solaris.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-57)
  - [win32/apr_atomic.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-57)

  </details>

  Source: [apr_atomic.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-90) · [LMX adapter: os.lm2:9912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9912) · [apr_atomic.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-95) · [LMX adapter: os.lm2:9912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9912)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_20ae26dad1f950e0).

  <a id="reading-method-capi_20ae26dad1f950e0"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_dec64`](../../docs/core_catalog/bindings/os.lm2#L9948)

  atomically decrement an apr_uint64_t by 1

  **Result:** zero if the value becomes zero on decrement, otherwise non-zero

  **Call shape [`apr_atomic_dec64`](../../docs/core_catalog/bindings/os.lm2#L9948):**

  ```lm2
  os.thread\apr\atomic_dec64(input_mem)
  ```

  **C implementation — source variants:** [builtins64.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-80) · [mutex64.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-143) · [apr_atomic64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-42)

  Source: [apr_atomic.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-157) · [LMX adapter: os.lm2:9941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9941) · [apr_atomic.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-162) · [LMX adapter: os.lm2:9941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9941)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cb0cbd1745c47af9).

  <a id="reading-method-capi_cb0cbd1745c47af9"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_inc32`](../../docs/core_catalog/bindings/os.lm2#L9902)

  atomically increment an apr_uint32_t by 1

  **Result:** old value pointed to by mem

  **Call shape [`apr_atomic_inc32`](../../docs/core_catalog/bindings/os.lm2#L9902):**

  ```lm2
  os.thread\apr\atomic_inc32(input_mem)
  ```

  <details>
  <summary>C implementation — source variants (9)</summary>

  - [netware/apr_atomic.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-40)
  - [atomic.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-51)
  - [builtins.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-80)
  - [ia32.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-57)
  - [mutex.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-131)
  - [ppc.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-95)
  - [s390.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-61)
  - [solaris.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-52)
  - [win32/apr_atomic.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-47)

  </details>

  Source: [apr_atomic.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-83) · [LMX adapter: os.lm2:9895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9895) · [apr_atomic.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-88) · [LMX adapter: os.lm2:9895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9895)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_87c940f161b9501b).

  <a id="reading-method-capi_87c940f161b9501b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_inc64`](../../docs/core_catalog/bindings/os.lm2#L9931)

  atomically increment an apr_uint64_t by 1

  **Result:** old value pointed to by mem

  **Call shape [`apr_atomic_inc64`](../../docs/core_catalog/bindings/os.lm2#L9931):**

  ```lm2
  os.thread\apr\atomic_inc64(input_mem)
  ```

  **C implementation — source variants:** [builtins64.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-71) · [mutex64.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-138) · [apr_atomic64.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-36)

  Source: [apr_atomic.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-150) · [LMX adapter: os.lm2:9924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9924) · [apr_atomic.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-155) · [LMX adapter: os.lm2:9924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9924)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_62b5b2b442cea557).

  <a id="reading-method-capi_62b5b2b442cea557"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_init`](../../docs/core_catalog/bindings/os.lm2#L9677)

  this function is required on some platforms to initialize the atomic operation's internal structures Programs do NOT need to call this directly. APR will call this automatically from apr_initialize().

  **Result:** APR_SUCCESS on successful completion

  **Call shape [`apr_atomic_init`](../../docs/core_catalog/bindings/os.lm2#L9677):**

  ```lm2
  os.thread\apr\atomic_init(input_p)
  ```

  <details>
  <summary>C implementation — source variants (10)</summary>

  - [netware/apr_atomic.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-21)
  - [atomic.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-21)
  - [builtins.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-28)
  - [ia32.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-21)
  - [mutex.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-54)
  - [mutex.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-90)
  - [ppc.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-27)
  - [s390.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-21)
  - [solaris.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-23)
  - [win32/apr_atomic.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-19)

  </details>

  Source: [apr_atomic.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-38) · [LMX adapter: os.lm2:9669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9669) · [apr_atomic.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-47) · [LMX adapter: os.lm2:9669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9669)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2404a740fc7b054d).

  <a id="reading-method-capi_2404a740fc7b054d"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_read32`](../../docs/core_catalog/bindings/os.lm2#L9908)

  atomically read an apr_uint32_t from memory

  **Call shape [`apr_atomic_read32`](../../docs/core_catalog/bindings/os.lm2#L9908):**

  ```lm2
  os.thread\apr\atomic_read32(input_mem)
  ```

  <details>
  <summary>C implementation — source variants (9)</summary>

  - [netware/apr_atomic.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-50)
  - [atomic.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-68)
  - [builtins.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-37)
  - [ia32.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-30)
  - [mutex.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-97)
  - [ppc.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-36)
  - [s390.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-30)
  - [solaris.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-32)
  - [win32/apr_atomic.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-75)

  </details>

  Source: [apr_atomic.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-55) · [LMX adapter: os.lm2:9895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9895) · [apr_atomic.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-59) · [LMX adapter: os.lm2:9895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9895)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_373b08403921b3b5).

  <a id="reading-method-capi_373b08403921b3b5"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_read64`](../../docs/core_catalog/bindings/os.lm2#L9937)

  atomically read an apr_uint64_t from memory

  **Call shape [`apr_atomic_read64`](../../docs/core_catalog/bindings/os.lm2#L9937):**

  ```lm2
  os.thread\apr\atomic_read64(input_mem)
  ```

  **C implementation — source variants:** [builtins64.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-28) · [mutex64.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-97) · [apr_atomic64.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-59)

  Source: [apr_atomic.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-122) · [LMX adapter: os.lm2:9924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9924) · [apr_atomic.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-126) · [LMX adapter: os.lm2:9924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9924)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_862ad80b30756355).

  <a id="reading-method-capi_862ad80b30756355"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_set32`](../../docs/core_catalog/bindings/os.lm2#L9450)

  atomically set an apr_uint32_t in memory

  **Call shape [`apr_atomic_set32`](../../docs/core_catalog/bindings/os.lm2#L9450):**

  ```lm2
  os.thread\apr\atomic_set32(input_mem input_val)
  ```

  <details>
  <summary>C implementation — source variants (9)</summary>

  - [netware/apr_atomic.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-45)
  - [atomic.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-73)
  - [builtins.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-49)
  - [ia32.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-35)
  - [mutex.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-102)
  - [ppc.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-50)
  - [s390.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-35)
  - [solaris.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-37)
  - [win32/apr_atomic.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-66)

  </details>

  Source: [apr_atomic.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-61) · [LMX adapter: os.lm2:9443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9443) · [apr_atomic.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-66) · [LMX adapter: os.lm2:9443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9443)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_39316844b3acdee7).

  <a id="reading-method-capi_39316844b3acdee7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_set64`](../../docs/core_catalog/bindings/os.lm2#L9505)

  atomically set an apr_uint64_t in memory

  **Call shape [`apr_atomic_set64`](../../docs/core_catalog/bindings/os.lm2#L9505):**

  ```lm2
  os.thread\apr\atomic_set64(input_mem input_val)
  ```

  **C implementation — source variants:** [builtins64.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-40) · [mutex64.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-109) · [apr_atomic64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-47)

  Source: [apr_atomic.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-128) · [LMX adapter: os.lm2:9498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9498) · [apr_atomic.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-133) · [LMX adapter: os.lm2:9498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9498)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0d093b8e71723400).

  <a id="reading-method-capi_0d093b8e71723400"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_sub32`](../../docs/core_catalog/bindings/os.lm2#L9457)

  atomically subtract 'val' from an apr_uint32_t

  **Call shape [`apr_atomic_sub32`](../../docs/core_catalog/bindings/os.lm2#L9457):**

  ```lm2
  os.thread\apr\atomic_sub32(input_mem input_val)
  ```

  <details>
  <summary>C implementation — source variants (9)</summary>

  - [netware/apr_atomic.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-35)
  - [atomic.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-41)
  - [builtins.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-71)
  - [ia32.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-49)
  - [mutex.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-124)
  - [ppc.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-78)
  - [s390.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-82)
  - [solaris.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-47)
  - [win32/apr_atomic.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-38)

  </details>

  Source: [apr_atomic.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-76) · [LMX adapter: os.lm2:9443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9443) · [apr_atomic.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-81) · [LMX adapter: os.lm2:9443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9443)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_00b136861fbc657a).

  <a id="reading-method-capi_00b136861fbc657a"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_sub64`](../../docs/core_catalog/bindings/os.lm2#L9512)

  atomically subtract 'val' from an apr_uint64_t

  **Call shape [`apr_atomic_sub64`](../../docs/core_catalog/bindings/os.lm2#L9512):**

  ```lm2
  os.thread\apr\atomic_sub64(input_mem input_val)
  ```

  **C implementation — source variants:** [builtins64.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-62) · [mutex64.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-131) · [apr_atomic64.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-31)

  Source: [apr_atomic.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-143) · [LMX adapter: os.lm2:9498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9498) · [apr_atomic.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-148) · [LMX adapter: os.lm2:9498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9498)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_953ee642f88ce588).

  <a id="reading-method-capi_953ee642f88ce588"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_xchg32`](../../docs/core_catalog/bindings/os.lm2#L9439)

  exchange an apr_uint32_t's value with 'val'.

  **Result:** the old value of *mem

  **Call shape [`apr_atomic_xchg32`](../../docs/core_catalog/bindings/os.lm2#L9439):**

  ```lm2
  os.thread\apr\atomic_xchg32(input_mem input_val)
  ```

  <details>
  <summary>C implementation — source variants (9)</summary>

  - [netware/apr_atomic.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-60)
  - [atomic.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-111)
  - [builtins.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-109)
  - [ia32.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-86)
  - [mutex.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-165)
  - [ppc.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-156)
  - [s390.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-103)
  - [solaris.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-68)
  - [win32/apr_atomic.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-99)

  </details>

  Source: [apr_atomic.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-108) · [LMX adapter: os.lm2:9422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9422) · [apr_atomic.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-114) · [LMX adapter: os.lm2:9422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9422)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4b2ccf03812ad8db).

  <a id="reading-method-capi_4b2ccf03812ad8db"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_xchg64`](../../docs/core_catalog/bindings/os.lm2#L9494)

  exchange an apr_uint64_t's value with 'val'.

  **Result:** the old value of *mem

  **Call shape [`apr_atomic_xchg64`](../../docs/core_catalog/bindings/os.lm2#L9494):**

  ```lm2
  os.thread\apr\atomic_xchg64(input_mem input_val)
  ```

  **C implementation — source variants:** [builtins64.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins64.c&lang=en#line-100) · [mutex64.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex64.c&lang=en#line-172) · [apr_atomic64.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic64.c&lang=en#line-79)

  Source: [apr_atomic.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-175) · [LMX adapter: os.lm2:9477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9477) · [apr_atomic.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-181) · [LMX adapter: os.lm2:9477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9477)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f12c4351973db402).

  <a id="reading-method-capi_f12c4351973db402"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_xchgptr`](../../docs/core_catalog/bindings/os.lm2#L9541)

  exchange a pair of pointer values

  **Result:** the old value of the pointer

  **Call shape [`apr_atomic_xchgptr`](../../docs/core_catalog/bindings/os.lm2#L9541):**

  ```lm2
  os.thread\apr\atomic_xchgptr(input_mem input_with)
  ```

  <details>
  <summary>C implementation — source variants (9)</summary>

  - [netware/apr_atomic.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fnetware%2Fapr_atomic.c&lang=en#line-75)
  - [atomic.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fos390%2Fatomic.c&lang=en#line-123)
  - [builtins.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fbuiltins.c&lang=en#line-129)
  - [ia32.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fia32.c&lang=en#line-114)
  - [mutex.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fmutex.c&lang=en#line-193)
  - [ppc.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fppc.c&lang=en#line-211)
  - [s390.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fs390.c&lang=en#line-136)
  - [solaris.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Funix%2Fsolaris.c&lang=en#line-78)
  - [win32/apr_atomic.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fatomic%2Fwin32%2Fapr_atomic.c&lang=en#line-108)

  </details>

  Source: [apr_atomic.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-193) · [LMX adapter: os.lm2:9532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9532) · [apr_atomic.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_atomic.h&lang=en#line-199) · [LMX adapter: os.lm2:9532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9532)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0cbd9ff42723f5c9).

  <a id="reading-method-capi_0cbd9ff42723f5c9"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_atomic_add`](../../docs/core_catalog/bindings/os.lm2#L10612)

  Atomics implementation. Use SDL3's implementation if available, otherwise WIN32 and GCC-like compilers are supported out-of-the-box.

  **Call shape [`cute_atomic_add`](../../docs/core_catalog/bindings/os.lm2#L10612):**

  ```lm2
  os.thread\cute_sync\cute_atomic_add(input_atomic input_addend)
  ```

  **Implementation in header — source variants:** [cute_sync.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-399) · [LMX adapter: os.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10603) · [cute_sync.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-436) · [LMX adapter: os.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10603) · [cute_sync.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-482) · [LMX adapter: os.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10603)

  Source: [cute_sync.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-395) · [LMX adapter: os.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10603) · [cute_sync.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-190) · [LMX adapter: os.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10603)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_3b197b4c8378747a).

  <a id="reading-method-capi_3b197b4c8378747a"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_atomic_cas`](../../docs/core_catalog/bindings/os.lm2#L10638)

  Atomically sets `atomic` to `value` if `expected` equals `atomic`. Returns 1 of the value was set, 0 otherwise.

  **Call shape [`cute_atomic_cas`](../../docs/core_catalog/bindings/os.lm2#L10638):**

  ```lm2
  os.thread\cute_sync\cute_atomic_cas(input_atomic input_expected input_value)
  ```

  **Implementation in header — source variants:** [cute_sync.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-414) · [LMX adapter: os.lm2:10629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10629) · [cute_sync.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-451) · [LMX adapter: os.lm2:10629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10629) · [cute_sync.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-504) · [LMX adapter: os.lm2:10629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10629)

  Source: [cute_sync.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-202) · [LMX adapter: os.lm2:10629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10629) · [cute_sync.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-206) · [LMX adapter: os.lm2:10629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10629)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_9b0f17d04a998de7).

  <a id="reading-method-capi_9b0f17d04a998de7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_atomic_get`](../../docs/core_catalog/bindings/os.lm2#L10704)

  Atomically fetches the value at `atomic`.

  **Call shape [`cute_atomic_get`](../../docs/core_catalog/bindings/os.lm2#L10704):**

  ```lm2
  os.thread\cute_sync\cute_atomic_get(input_atomic)
  ```

  **Implementation in header — source variants:** [cute_sync.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-409) · [LMX adapter: os.lm2:10698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10698) · [cute_sync.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-446) · [LMX adapter: os.lm2:10698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10698) · [cute_sync.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-499) · [LMX adapter: os.lm2:10698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10698)

  Source: [cute_sync.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-197) · [LMX adapter: os.lm2:10698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10698) · [cute_sync.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-200) · [LMX adapter: os.lm2:10698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10698)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_1485a27592554898).

  <a id="reading-method-capi_1485a27592554898"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_atomic_ptr_cas`](../../docs/core_catalog/bindings/os.lm2#L10693)

  Atomically sets `atomic` to `value` if `expected` equals `atomic`. Returns 1 of the value was set, 0 otherwise.

  **Call shape [`cute_atomic_ptr_cas`](../../docs/core_catalog/bindings/os.lm2#L10693):**

  ```lm2
  os.thread\cute_sync\cute_atomic_ptr_cas(input_atomic input_expected input_value)
  ```

  **Implementation in header — source variants:** [cute_sync.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-429) · [LMX adapter: os.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10684) · [cute_sync.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-468) · [LMX adapter: os.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10684) · [cute_sync.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-526) · [LMX adapter: os.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10684)

  Source: [cute_sync.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-218) · [LMX adapter: os.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10684) · [cute_sync.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-222) · [LMX adapter: os.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10684)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_9a15bfa1eda3f4fa).

  <a id="reading-method-capi_9a15bfa1eda3f4fa"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_atomic_ptr_get`](../../docs/core_catalog/bindings/os.lm2#L10904)

  Atomically fetches the value at `atomic`.

  **Call shape [`cute_atomic_ptr_get`](../../docs/core_catalog/bindings/os.lm2#L10904):**

  ```lm2
  os.thread\cute_sync\cute_atomic_ptr_get(input_atomic)
  ```

  **Implementation in header — source variants:** [cute_sync.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-424) · [LMX adapter: os.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10898) · [cute_sync.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-463) · [LMX adapter: os.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10898) · [cute_sync.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-521) · [LMX adapter: os.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10898)

  Source: [cute_sync.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-213) · [LMX adapter: os.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10898) · [cute_sync.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-216) · [LMX adapter: os.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10898)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_0e1dd35e3e87f689).

  <a id="reading-method-capi_0e1dd35e3e87f689"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_atomic_ptr_set`](../../docs/core_catalog/bindings/os.lm2#L10679)

  Atomically sets `value` at `atomic` and returns the old value at `atomic`.

  **Call shape [`cute_atomic_ptr_set`](../../docs/core_catalog/bindings/os.lm2#L10679):**

  ```lm2
  os.thread\cute_sync\cute_atomic_ptr_set(input_atomic input_value)
  ```

  **Implementation in header — source variants:** [cute_sync.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-419) · [LMX adapter: os.lm2:10671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10671) · [cute_sync.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-458) · [LMX adapter: os.lm2:10671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10671) · [cute_sync.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-509) · [LMX adapter: os.lm2:10671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10671)

  Source: [cute_sync.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-208) · [LMX adapter: os.lm2:10671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10671) · [cute_sync.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-211) · [LMX adapter: os.lm2:10671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10671)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_0110f724f313e669).

  <a id="reading-method-capi_0110f724f313e669"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_atomic_set`](../../docs/core_catalog/bindings/os.lm2#L10624)

  Atomically sets `value` at `atomic` and returns the old value at `atomic`.

  **Call shape [`cute_atomic_set`](../../docs/core_catalog/bindings/os.lm2#L10624):**

  ```lm2
  os.thread\cute_sync\cute_atomic_set(input_atomic input_value)
  ```

  **Implementation in header — source variants:** [cute_sync.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-404) · [LMX adapter: os.lm2:10616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10616) · [cute_sync.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-441) · [LMX adapter: os.lm2:10616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10616) · [cute_sync.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-487) · [LMX adapter: os.lm2:10616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10616)

  Source: [cute_sync.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-192) · [LMX adapter: os.lm2:10616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10616) · [cute_sync.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-195) · [LMX adapter: os.lm2:10616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10616)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_fb5c01c55b8ba325).

  <a id="reading-method-capi_fb5c01c55b8ba325"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic32_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11132)

  **Call shape [`gb_atomic32_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11132):**

  ```lm2
  os.thread\gb\atomic32_compare_exchange(input_a input_expected input_desired)
  ```

  **Implementation in header — source variants:** [gb.h:4093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4093) · [LMX adapter: os.lm2:11124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11124) · [gb.h:4222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4222) · [LMX adapter: os.lm2:11124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11124)

  Source: [gb.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-879) · [LMX adapter: os.lm2:11124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11124)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f54f4e32384c5fad).

  <a id="reading-method-capi_f54f4e32384c5fad"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic32_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11086)

  **Call shape [`gb_atomic32_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11086):**

  ```lm2
  os.thread\gb\atomic32_exchanged(input_a input_desired)
  ```

  **Implementation in header — source variants:** [gb.h:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4096) · [LMX adapter: os.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11079) · [gb.h:4232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4232) · [LMX adapter: os.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11079)

  Source: [gb.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-880) · [LMX adapter: os.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11079)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e5d351c0454c9e63).

  <a id="reading-method-capi_e5d351c0454c9e63"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic32_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11097)

  **Call shape [`gb_atomic32_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11097):**

  ```lm2
  os.thread\gb\atomic32_fetch_add(input_a input_operand)
  ```

  **Implementation in header — source variants:** [gb.h:4099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4099) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11090) · [gb.h:4243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4243) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11090)

  Source: [gb.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-881) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11090)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7f67492a8d992893).

  <a id="reading-method-capi_7f67492a8d992893"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic32_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11103)

  **Call shape [`gb_atomic32_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11103):**

  ```lm2
  os.thread\gb\atomic32_fetch_and(input_a input_operand)
  ```

  **Implementation in header — source variants:** [gb.h:4102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4102) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11090) · [gb.h:4253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4253) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11090)

  Source: [gb.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-882) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11090)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_273997d76ed17613).

  <a id="reading-method-capi_273997d76ed17613"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic32_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11109)

  **Call shape [`gb_atomic32_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11109):**

  ```lm2
  os.thread\gb\atomic32_fetch_or(input_a input_operand)
  ```

  **Implementation in header — source variants:** [gb.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4105) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11090) · [gb.h:4268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4268) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11090)

  Source: [gb.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-883) · [LMX adapter: os.lm2:11090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11090)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b567a624e913d51d).

  <a id="reading-method-capi_b567a624e913d51d"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic32_load`](../../docs/core_catalog/bindings/os.lm2#L11367)

  **Call shape [`gb_atomic32_load`](../../docs/core_catalog/bindings/os.lm2#L11367):**

  ```lm2
  os.thread\gb\atomic32_load(input_a)
  ```

  **Implementation in header — source variants:** [gb.h:4090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4090) · [LMX adapter: os.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11362) · [gb.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4219) · [LMX adapter: os.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11362)

  Source: [gb.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-877) · [LMX adapter: os.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11362)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_25b286ffc58179e9).

  <a id="reading-method-capi_25b286ffc58179e9"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic32_store`](../../docs/core_catalog/bindings/os.lm2#L11119)

  **Call shape [`gb_atomic32_store`](../../docs/core_catalog/bindings/os.lm2#L11119):**

  ```lm2
  os.thread\gb\atomic32_store(input_a input_value)
  ```

  **Implementation in header — source variants:** [gb.h:4091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4091) · [LMX adapter: os.lm2:11113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11113) · [gb.h:4220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4220) · [LMX adapter: os.lm2:11113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11113)

  Source: [gb.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-878) · [LMX adapter: os.lm2:11113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11113)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d4c1c8a57d9282ec).

  <a id="reading-method-capi_d4c1c8a57d9282ec"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic32_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11377)

  **Call shape [`gb_atomic32_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11377):**

  ```lm2
  os.thread\gb\atomic32_try_acquire_lock(input_a)
  ```

  **Implementation in header:** [gb.h:4453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4453) · [LMX adapter: os.lm2:11372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11372)

  Source: [gb.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-886) · [LMX adapter: os.lm2:11372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11372)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8314e52a83f37d04).

  <a id="reading-method-capi_8314e52a83f37d04"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic64_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11203)

  **Call shape [`gb_atomic64_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11203):**

  ```lm2
  os.thread\gb\atomic64_compare_exchange(input_a input_expected input_desired)
  ```

  **Implementation in header — source variants:** [gb.h:4147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4147) · [LMX adapter: os.lm2:11195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11195) · [gb.h:4314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4314) · [LMX adapter: os.lm2:11195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11195)

  Source: [gb.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-891) · [LMX adapter: os.lm2:11195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11195)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9c6312391a5cbaac).

  <a id="reading-method-capi_9c6312391a5cbaac"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic64_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11157)

  **Call shape [`gb_atomic64_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11157):**

  ```lm2
  os.thread\gb\atomic64_exchanged(input_a input_desired)
  ```

  **Implementation in header — source variants:** [gb.h:4151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4151) · [LMX adapter: os.lm2:11150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11150) · [gb.h:4334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4334) · [LMX adapter: os.lm2:11150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11150)

  Source: [gb.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-892) · [LMX adapter: os.lm2:11150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11150)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9bdbbb1686a1271b).

  <a id="reading-method-capi_9bdbbb1686a1271b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic64_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11168)

  **Call shape [`gb_atomic64_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11168):**

  ```lm2
  os.thread\gb\atomic64_fetch_add(input_a input_operand)
  ```

  **Implementation in header — source variants:** [gb.h:4167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4167) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11161) · [gb.h:4354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4354) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11161)

  Source: [gb.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-893) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11161)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_15bb78830ccc624b).

  <a id="reading-method-capi_15bb78830ccc624b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic64_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11174)

  **Call shape [`gb_atomic64_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11174):**

  ```lm2
  os.thread\gb\atomic64_fetch_and(input_a input_operand)
  ```

  **Implementation in header — source variants:** [gb.h:4183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4183) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11161) · [gb.h:4372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4372) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11161)

  Source: [gb.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-894) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11161)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d21104d9bec842c5).

  <a id="reading-method-capi_d21104d9bec842c5"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic64_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11180)

  **Call shape [`gb_atomic64_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11180):**

  ```lm2
  os.thread\gb\atomic64_fetch_or(input_a input_operand)
  ```

  **Implementation in header — source variants:** [gb.h:4199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4199) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11161) · [gb.h:4395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4395) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11161)

  Source: [gb.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-895) · [LMX adapter: os.lm2:11161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11161)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_cd623e8bffdeb63b).

  <a id="reading-method-capi_cd623e8bffdeb63b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic64_load`](../../docs/core_catalog/bindings/os.lm2#L11395)

  **Call shape [`gb_atomic64_load`](../../docs/core_catalog/bindings/os.lm2#L11395):**

  ```lm2
  os.thread\gb\atomic64_load(input_a)
  ```

  **Implementation in header — source variants:** [gb.h:4109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4109) · [LMX adapter: os.lm2:11390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11390) · [gb.h:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4284) · [LMX adapter: os.lm2:11390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11390)

  Source: [gb.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-889) · [LMX adapter: os.lm2:11390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11390)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9056b3ea06998072).

  <a id="reading-method-capi_9056b3ea06998072"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic64_store`](../../docs/core_catalog/bindings/os.lm2#L11190)

  **Call shape [`gb_atomic64_store`](../../docs/core_catalog/bindings/os.lm2#L11190):**

  ```lm2
  os.thread\gb\atomic64_store(input_a input_value)
  ```

  **Implementation in header — source variants:** [gb.h:4129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4129) · [LMX adapter: os.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11184) · [gb.h:4300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4300) · [LMX adapter: os.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11184)

  Source: [gb.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-890) · [LMX adapter: os.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11184)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_5aee15c9092c7c95).

  <a id="reading-method-capi_5aee15c9092c7c95"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic64_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11405)

  **Call shape [`gb_atomic64_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11405):**

  ```lm2
  os.thread\gb\atomic64_try_acquire_lock(input_a)
  ```

  **Implementation in header:** [gb.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4461) · [LMX adapter: os.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11400)

  Source: [gb.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-898) · [LMX adapter: os.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11400)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2898191b2cc70826).

  <a id="reading-method-capi_2898191b2cc70826"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_ptr_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11287)

  **Call shape [`gb_atomic_ptr_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L11287):**

  ```lm2
  os.thread\gb\atomic_ptr_compare_exchange(input_a input_expected input_desired)
  ```

  **Implementation in header — source variants:** [gb.h:4479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4479) · [LMX adapter: os.lm2:11279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11279) · [gb.h:4512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4512) · [LMX adapter: os.lm2:11279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11279)

  Source: [gb.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-903) · [LMX adapter: os.lm2:11279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11279)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d78092521ca9d8c8).

  <a id="reading-method-capi_d78092521ca9d8c8"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_ptr_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11241)

  **Call shape [`gb_atomic_ptr_exchanged`](../../docs/core_catalog/bindings/os.lm2#L11241):**

  ```lm2
  os.thread\gb\atomic_ptr_exchanged(input_a input_desired)
  ```

  **Implementation in header — source variants:** [gb.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4482) · [LMX adapter: os.lm2:11234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11234) · [gb.h:4515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4515) · [LMX adapter: os.lm2:11234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11234)

  Source: [gb.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-904) · [LMX adapter: os.lm2:11234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11234)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_48d13eb9b1d236d8).

  <a id="reading-method-capi_48d13eb9b1d236d8"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_ptr_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11252)

  **Call shape [`gb_atomic_ptr_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L11252):**

  ```lm2
  os.thread\gb\atomic_ptr_fetch_add(input_a input_operand)
  ```

  **Implementation in header — source variants:** [gb.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4485) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11245) · [gb.h:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4518) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11245)

  Source: [gb.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-905) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11245)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_5df121df5b3b34af).

  <a id="reading-method-capi_5df121df5b3b34af"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_ptr_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11258)

  **Call shape [`gb_atomic_ptr_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L11258):**

  ```lm2
  os.thread\gb\atomic_ptr_fetch_and(input_a input_operand)
  ```

  **Implementation in header — source variants:** [gb.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4488) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11245) · [gb.h:4521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4521) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11245)

  Source: [gb.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-906) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11245)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_49f377f870e73f01).

  <a id="reading-method-capi_49f377f870e73f01"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_ptr_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11264)

  **Call shape [`gb_atomic_ptr_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L11264):**

  ```lm2
  os.thread\gb\atomic_ptr_fetch_or(input_a input_operand)
  ```

  **Implementation in header — source variants:** [gb.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4491) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11245) · [gb.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4524) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11245)

  Source: [gb.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-907) · [LMX adapter: os.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11245)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_954be83385c5ec5e).

  <a id="reading-method-capi_954be83385c5ec5e"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_ptr_load`](../../docs/core_catalog/bindings/os.lm2#L11423)

  **Call shape [`gb_atomic_ptr_load`](../../docs/core_catalog/bindings/os.lm2#L11423):**

  ```lm2
  os.thread\gb\atomic_ptr_load(input_a)
  ```

  **Implementation in header — source variants:** [gb.h:4473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4473) · [LMX adapter: os.lm2:11418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11418) · [gb.h:4506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4506) · [LMX adapter: os.lm2:11418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11418)

  Source: [gb.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-901) · [LMX adapter: os.lm2:11418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11418)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d5a0368b58d59949).

  <a id="reading-method-capi_d5a0368b58d59949"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_ptr_store`](../../docs/core_catalog/bindings/os.lm2#L11274)

  **Call shape [`gb_atomic_ptr_store`](../../docs/core_catalog/bindings/os.lm2#L11274):**

  ```lm2
  os.thread\gb\atomic_ptr_store(input_a input_value)
  ```

  **Implementation in header — source variants:** [gb.h:4476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4476) · [LMX adapter: os.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11268) · [gb.h:4509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4509) · [LMX adapter: os.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11268)

  Source: [gb.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-902) · [LMX adapter: os.lm2:11268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11268)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_317b9eb67565626b).

  <a id="reading-method-capi_317b9eb67565626b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\atomic_ptr_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11433)

  **Call shape [`gb_atomic_ptr_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L11433):**

  ```lm2
  os.thread\gb\atomic_ptr_try_acquire_lock(input_a)
  ```

  **Implementation in header — source variants:** [gb.h:4500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4500) · [LMX adapter: os.lm2:11428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11428) · [gb.h:4533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4533) · [LMX adapter: os.lm2:11428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11428)

  Source: [gb.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-910) · [LMX adapter: os.lm2:11428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11428)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2855f56f3e3b4fa7).

  <a id="reading-method-capi_2855f56f3e3b4fa7"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

<a id="example-capi_1485a27592554898"></a>
#### LMX example · `cute_atomic_get`

An atomic counter tracks how many of 50 jobs have finished. Suppose `cute_atomic_set` stored 42.

```lm2
JobsLeft:
    completed :@os.thread\cute_sync\cute_atomic_int_t
    return: int
    run:
        finished :int os.thread\cute_sync\cute_atomic_get(completed)
        return: 50 - finished
```

Eight jobs remain at the time of the read. Another thread may change the count before the next read.

[`cute_atomic_get`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_1485a27592554898) · [Reference inputs](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lm2#L60)

**Practical examples**

- [Track available slots with a semaphore](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#scenario-more_systems_cute_semaphore)

### Memory and synchronization barriers

Barriers define operation-observation order or coordinate participant progress according to their contract.

There are no explicit arguments. Compiler/acquire/release barriers impose their respective memory-access ordering; CPU pause supplies a wait instruction for a spin loop.

- [`os.thread\CPUPauseInstruction`](../../docs/core_catalog/bindings/os.lm2#L12420)

  **Call shape [`SDL_CPUPauseInstruction`](../../docs/core_catalog/bindings/os.lm2#L12420):**

  ```lm2
  os.thread\sdl\CPUPauseInstruction()
  ```

  Source: [SDL_atomic.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-371) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12416)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a21640f0170a488d).

  <a id="reading-method-capi_a21640f0170a488d"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\CompilerBarrier`](../../docs/core_catalog/bindings/os.lm2#L12432)

  This is correct for all CPUs when using GCC or Solaris Studio 12.1+.

  **Call shape [`SDL_CompilerBarrier`](../../docs/core_catalog/bindings/os.lm2#L12432):**

  ```lm2
  os.thread\sdl\CompilerBarrier()
  ```

  <a id="worked-capi_d7513c337714ce3d"></a>
  **LMX example · `SDL_CompilerBarrier`**

  Count calls to `CompilerBarrier` while processing the next item.

  ```lm2
  if: hasItem
      os.thread\sdl\CompilerBarrier()
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_atomic.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-166) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12416) · [SDL_atomic.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-169) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12416)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7513c337714ce3d).

  <a id="reading-method-capi_d7513c337714ce3d"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\MemoryBarrierAcquireFunction`](../../docs/core_catalog/bindings/os.lm2#L12438)

  Insert a memory acquire barrier (function version).

  **Call shape [`SDL_MemoryBarrierAcquireFunction`](../../docs/core_catalog/bindings/os.lm2#L12438):**

  ```lm2
  os.thread\sdl\MemoryBarrierAcquireFunction()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Please refer to SDL_MemoryBarrierRelease for details. This is a function
  version, which might be useful if you need to use this functionality from a
  scripting language, etc. Also, some of the macro versions call this
  function behind the scenes, where more heavy lifting can happen inside of
  SDL. Generally, though, an app written in C/C++/etc should use the macro
  version, as it will be more efficient.

  threadsafety: Obviously this function is safe to use from any thread at any
  time, but if you find yourself needing this, you are probably
  dealing with some very sensitive code; be careful!

  since: This function is available since SDL 3.2.0.

  sa: SDL_MemoryBarrierAcquire

  </details>

  **C implementation:** [SDL_atomic.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-387)

  Source: [SDL_atomic.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-197) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12416) · [SDL_atomic.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-215) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12416)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9adfa9dc19610e4a).

  <a id="reading-method-capi_9adfa9dc19610e4a"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\MemoryBarrierReleaseFunction`](../../docs/core_catalog/bindings/os.lm2#L12444)

  Insert a memory release barrier (function version).

  **Call shape [`SDL_MemoryBarrierReleaseFunction`](../../docs/core_catalog/bindings/os.lm2#L12444):**

  ```lm2
  os.thread\sdl\MemoryBarrierReleaseFunction()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Please refer to SDL_MemoryBarrierRelease for details. This is a function
  version, which might be useful if you need to use this functionality from a
  scripting language, etc. Also, some of the macro versions call this
  function behind the scenes, where more heavy lifting can happen inside of
  SDL. Generally, though, an app written in C/C++/etc should use the macro
  version, as it will be more efficient.

  threadsafety: Obviously this function is safe to use from any thread at any
  time, but if you find yourself needing this, you are probably
  dealing with some very sensitive code; be careful!

  since: This function is available since SDL 3.2.0.

  sa: SDL_MemoryBarrierRelease

  </details>

  **C implementation:** [SDL_atomic.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fatomic%2FSDL_atomic.c&lang=en#line-382)

  Source: [SDL_atomic.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-177) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12416) · [SDL_atomic.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_atomic.h&lang=en#line-195) · [LMX adapter: os.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12416)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd7683a52daafdda).

  <a id="reading-method-capi_fd7683a52daafdda"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

<a id="purpose-workers"></a>
## Work queues and pools

A queue retains jobs that worker threads fetch and execute.

### Coordinating work phases

A synchronization object tracks participants and completion of the current phase.

`s` is a gbSync coordinating threads reaching a stage; `count` sets the number of participants needed to complete the stage.

- [`os.thread\sync_reach_and_wait`](../../docs/core_catalog/bindings/os.lm2#L11526)

  **Call shape [`gb_sync_reach_and_wait`](../../docs/core_catalog/bindings/os.lm2#L11526):**

  ```lm2
  os.thread\gb\sync_reach_and_wait(input_s)
  ```

  **Implementation in header:** [gb.h:4851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4851) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11512)

  Source: [gb.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1015) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11512)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_10442620d7714b1f).

  <a id="reading-method-capi_10442620d7714b1f"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\sync_destroy`](../../docs/core_catalog/bindings/os.lm2#L11516)

  **Call shape [`gb_sync_destroy`](../../docs/core_catalog/bindings/os.lm2#L11516):**

  ```lm2
  os.thread\gb\sync_destroy(input_s)
  ```

  **Implementation in header:** [gb.h:4811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4811) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11512)

  Source: [gb.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1011) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11512)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8068f30f748b3db7).

  <a id="reading-method-capi_8068f30f748b3db7"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`os.thread\sync_init`](../../docs/core_catalog/bindings/os.lm2#L11521)

  **Call shape [`gb_sync_init`](../../docs/core_catalog/bindings/os.lm2#L11521):**

  ```lm2
  os.thread\gb\sync_init(input_s)
  ```

  **Implementation in header:** [gb.h:4804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4804) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11512)

  Source: [gb.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1010) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11512)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_68cfc9028daf6365).

  <a id="reading-method-capi_68cfc9028daf6365"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\sync_reach`](../../docs/core_catalog/bindings/os.lm2#L11508)

  **Call shape [`gb_sync_reach`](../../docs/core_catalog/bindings/os.lm2#L11508):**

  ```lm2
  os.thread\gb\sync_reach(input_s)
  ```

  <a id="worked-capi_d2e04f9d115524eb"></a>
  **LMX example · `gb_sync_reach`**

  Collect the inputs of `sync_reach` in one method description.

  ```lm2
  ReadSyncReach:
      s :@os.thread\gb\gbSync
      return: os.thread\gb\i32
      run:
          return: os.thread\gb\sync_reach(s)
  ```

  Calling `run` yields a `i32` value that another method of the same input type can receive.

  **Implementation in header:** [gb.h:4840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4840) · [LMX adapter: os.lm2:11503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11503)

  Source: [gb.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1014) · [LMX adapter: os.lm2:11503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11503)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d2e04f9d115524eb).

  <a id="reading-method-capi_d2e04f9d115524eb"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\sync_release`](../../docs/core_catalog/bindings/os.lm2#L11531)

  **Call shape [`gb_sync_release`](../../docs/core_catalog/bindings/os.lm2#L11531):**

  ```lm2
  os.thread\gb\sync_release(input_s)
  ```

  **Implementation in header:** [gb.h:4831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4831) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11512)

  Source: [gb.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1013) · [LMX adapter: os.lm2:11512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11512)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e4758038f1c0727a).

  <a id="reading-method-capi_e4758038f1c0727a"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\sync_set_target`](../../docs/core_catalog/bindings/os.lm2#L11309)

  **Call shape [`gb_sync_set_target`](../../docs/core_catalog/bindings/os.lm2#L11309):**

  ```lm2
  os.thread\gb\sync_set_target(input_s input_count)
  ```

  **Implementation in header:** [gb.h:4820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4820) · [LMX adapter: os.lm2:11303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11303)

  Source: [gb.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1012) · [LMX adapter: os.lm2:11303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11303)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ce319e7fecf193c8).

  <a id="reading-method-capi_ce319e7fecf193c8"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

### Work queues

Work is queued and executed by worker threads; completion is coordinated with remaining jobs.

| Arguments | Purpose and use |
| --- | --- |
| `me`, `pool`, `init_threads`, `max_threads`, `thread_count`, `cnt`, `mem_ctx` | The pool selects a work queue; init/max/thread_count specifies worker counts, and an APR pool or mem_ctx owns its storage. |
| `func`, `param`, `priority`, `owner`, `time` | A task is callback func with param; priority selects order, and owner tags tasks for grouped cancellation. APR schedule time is a delay in microseconds. |
| `timeout`, `thd`, `val` | APR `timeout` is idle-thread wait time in microseconds. `thd` selects the thread whose task owner is written through `owner`. `val` is the queued-task threshold for creating another worker. |

- [`os.thread\thread_pool_busy_count`](../../docs/core_catalog/bindings/os.lm2#L10441)

  Get the current number of busy threads

  **Result:** Number of busy threads

  **Call shape [`apr_thread_pool_busy_count`](../../docs/core_catalog/bindings/os.lm2#L10441):**

  ```lm2
  os.thread\apr_util\thread_pool_busy_count(input_me)
  ```

  <a id="worked-capi_204596c318ad5316"></a>
  **LMX example · `apr_thread_pool_busy_count`**

  Collect the inputs of `thread_pool_busy_count` in one method description.

  ```lm2
  ReadThreadPoolBusyCount:
      me :@os.thread\apr_util\apr_thread_pool_t
      return: os.thread\apr_util\apr_size_t
      run:
          return: os.thread\apr_util\thread_pool_busy_count(me)
  ```

  Calling `run` yields a `apr_size_t` value that another method of the same input type can receive.

  **C implementation:** [apr_thread_pool.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-821)

  Source: [apr_thread_pool.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-165) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434) · [apr_thread_pool.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-170) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_204596c318ad5316).

  <a id="reading-method-capi_204596c318ad5316"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_create`](../../docs/core_catalog/bindings/os.lm2#L10420)

  Create a thread pool

  **Result:** APR_SUCCESS if the thread pool was created successfully. Otherwise,
  the error code.

  **Call shape [`apr_thread_pool_create`](../../docs/core_catalog/bindings/os.lm2#L10420):**

  ```lm2
  os.thread\apr_util\thread_pool_create(input_me input_init_threads input_max_threads input_pool)
  ```

  **C implementation:** [apr_thread_pool.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-413)

  Source: [apr_thread_pool.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-66) · [LMX adapter: os.lm2:10406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10406) · [apr_thread_pool.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-77) · [LMX adapter: os.lm2:10406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10406)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_bfd9d89b0197d32c).

  <a id="reading-method-capi_bfd9d89b0197d32c"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L10521)

  Destroy the thread pool and stop all the threads

  **Result:** APR_SUCCESS if all threads are stopped.

  **Call shape [`apr_thread_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L10521):**

  ```lm2
  os.thread\apr_util\thread_pool_destroy(input_me)
  ```

  **C implementation:** [apr_thread_pool.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-453)

  Source: [apr_thread_pool.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-82) · [LMX adapter: os.lm2:10514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10514) · [apr_thread_pool.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-86) · [LMX adapter: os.lm2:10514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10514)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_88df12da0f7d12c4).

  <a id="reading-method-capi_88df12da0f7d12c4"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_idle_count`](../../docs/core_catalog/bindings/os.lm2#L10448)

  Get the current number of idle threads

  **Result:** Number of idle threads

  **Call shape [`apr_thread_pool_idle_count`](../../docs/core_catalog/bindings/os.lm2#L10448):**

  ```lm2
  os.thread\apr_util\thread_pool_idle_count(input_me)
  ```

  **C implementation:** [apr_thread_pool.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-826)

  Source: [apr_thread_pool.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-172) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434) · [apr_thread_pool.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-177) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7fdc8f58edf28c2f).

  <a id="reading-method-capi_7fdc8f58edf28c2f"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_idle_max_get`](../../docs/core_catalog/bindings/os.lm2#L10455)

  Access function for the maximum number of idle threads

  **Result:** The current maximum number

  **Call shape [`apr_thread_pool_idle_max_get`](../../docs/core_catalog/bindings/os.lm2#L10455):**

  ```lm2
  os.thread\apr_util\thread_pool_idle_max_get(input_me)
  ```

  **C implementation:** [apr_thread_pool.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-856)

  Source: [apr_thread_pool.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-221) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434) · [apr_thread_pool.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-226) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c0124367dbcfa6ba).

  <a id="reading-method-capi_c0124367dbcfa6ba"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_idle_max_set`](../../docs/core_catalog/bindings/os.lm2#L10300)

  Access function for the maximum number of idle threads. Number of current idle threads will be reduced to the new limit.

  **Result:** The number of threads that were stopped.

  **Call shape [`apr_thread_pool_idle_max_set`](../../docs/core_catalog/bindings/os.lm2#L10300):**

  ```lm2
  os.thread\apr_util\thread_pool_idle_max_set(input_me input_cnt)
  ```

  **C implementation:** [apr_thread_pool.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-930)

  Source: [apr_thread_pool.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-179) · [LMX adapter: os.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10290) · [apr_thread_pool.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-186) · [LMX adapter: os.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7dbe38e14bd04a33).

  <a id="reading-method-capi_7dbe38e14bd04a33"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_idle_wait_get`](../../docs/core_catalog/bindings/os.lm2#L10430)

  **Call shape [`apr_thread_pool_idle_wait_get`](../../docs/core_catalog/bindings/os.lm2#L10430):**

  ```lm2
  os.thread\apr_util\thread_pool_idle_wait_get(input_me)
  ```

  **C implementation:** [apr_thread_pool.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-862)

  Source: [apr_thread_pool.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-258) · [LMX adapter: os.lm2:10425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10425) · [apr_thread_pool.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-254) · [LMX adapter: os.lm2:10425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10425)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_711e0dafd1334b8d).

  <a id="reading-method-capi_711e0dafd1334b8d"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_idle_wait_set`](../../docs/core_catalog/bindings/os.lm2#L10285)

  **Call shape [`apr_thread_pool_idle_wait_set`](../../docs/core_catalog/bindings/os.lm2#L10285):**

  ```lm2
  os.thread\apr_util\thread_pool_idle_wait_set(input_me input_timeout)
  ```

  **C implementation:** [apr_thread_pool.c:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-938)

  Source: [apr_thread_pool.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-248) · [LMX adapter: os.lm2:10278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10278) · [apr_thread_pool.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-242) · [LMX adapter: os.lm2:10278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10278)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_63de5dbbfd2ba162).

  <a id="reading-method-capi_63de5dbbfd2ba162"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_push`](../../docs/core_catalog/bindings/os.lm2#L10341)

  Schedule a task to the bottom of the tasks of same priority.

  **Result:** APR_SUCCESS if the task had been scheduled successfully

  **Call shape [`apr_thread_pool_push`](../../docs/core_catalog/bindings/os.lm2#L10341):**

  ```lm2
  os.thread\apr_util\thread_pool_push(input_me input_func input_param input_priority input_owner)
  ```

  **C implementation:** [apr_thread_pool.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-671)

  Source: [apr_thread_pool.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-88) · [LMX adapter: os.lm2:10326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10326) · [apr_thread_pool.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-97) · [LMX adapter: os.lm2:10326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10326)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d53e43e5987cda07).

  <a id="reading-method-capi_d53e43e5987cda07"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_schedule`](../../docs/core_catalog/bindings/os.lm2#L10372)

  Schedule a task to be run after a delay

  **Result:** APR_SUCCESS if the task had been scheduled successfully

  **Call shape [`apr_thread_pool_schedule`](../../docs/core_catalog/bindings/os.lm2#L10372):**

  ```lm2
  os.thread\apr_util\thread_pool_schedule(input_me input_func input_param input_time input_owner)
  ```

  **C implementation:** [apr_thread_pool.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-680)

  Source: [apr_thread_pool.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-102) · [LMX adapter: os.lm2:10357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10357) · [apr_thread_pool.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-111) · [LMX adapter: os.lm2:10357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10357)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b8f8bbae54ccd615).

  <a id="reading-method-capi_b8f8bbae54ccd615"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_scheduled_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L10462)

  Get the current number of scheduled tasks waiting in the queue

  **Result:** Number of scheduled tasks in the queue

  **Call shape [`apr_thread_pool_scheduled_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L10462):**

  ```lm2
  os.thread\apr_util\thread_pool_scheduled_tasks_count(input_me)
  ```

  **C implementation:** [apr_thread_pool.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-811)

  Source: [apr_thread_pool.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-151) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434) · [apr_thread_pool.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-156) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_509f92dc1b8e975e).

  <a id="reading-method-capi_509f92dc1b8e975e"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_task_owner_get`](../../docs/core_catalog/bindings/os.lm2#L10401)

  Get owner of the task currently been executed by the thread.

  **Result:** APR_SUCCESS if the owner is retrieved successfully

  **Call shape [`apr_thread_pool_task_owner_get`](../../docs/core_catalog/bindings/os.lm2#L10401):**

  ```lm2
  os.thread\apr_util\thread_pool_task_owner_get(input_thd input_owner)
  ```

  **C implementation:** [apr_thread_pool.c:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-995)

  Source: [apr_thread_pool.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-283) · [LMX adapter: os.lm2:10392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10392) · [apr_thread_pool.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-289) · [LMX adapter: os.lm2:10392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10392)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5cefbb7a8cf8eed5).

  <a id="reading-method-capi_5cefbb7a8cf8eed5"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_tasks_cancel`](../../docs/core_catalog/bindings/os.lm2#L10387)

  Cancel tasks submitted by the owner. If there is any task from the owner that is currently running, the function will spin until the task finished.

  **Result:** APR_SUCCESS if the task has been cancelled successfully

  **Call shape [`apr_thread_pool_tasks_cancel`](../../docs/core_catalog/bindings/os.lm2#L10387):**

  ```lm2
  os.thread\apr_util\thread_pool_tasks_cancel(input_me input_owner)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The task function should not be calling cancel, otherwise the function
  may get stuck forever. The function assert if it detect such a case.

  </details>

  **C implementation:** [apr_thread_pool.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-784)

  Source: [apr_thread_pool.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-132) · [LMX adapter: os.lm2:10377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10377) · [apr_thread_pool.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-141) · [LMX adapter: os.lm2:10377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10377)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_35a5859698f17857).

  <a id="reading-method-capi_35a5859698f17857"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L10469)

  Get the current number of tasks waiting in the queue

  **Result:** Number of tasks in the queue

  **Call shape [`apr_thread_pool_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L10469):**

  ```lm2
  os.thread\apr_util\thread_pool_tasks_count(input_me)
  ```

  **C implementation:** [apr_thread_pool.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-805)

  Source: [apr_thread_pool.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-144) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434) · [apr_thread_pool.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-149) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f2c3ffecdf6cda05).

  <a id="reading-method-capi_f2c3ffecdf6cda05"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_tasks_high_count`](../../docs/core_catalog/bindings/os.lm2#L10474)

  **Call shape [`apr_thread_pool_tasks_high_count`](../../docs/core_catalog/bindings/os.lm2#L10474):**

  ```lm2
  os.thread\apr_util\thread_pool_tasks_high_count(input_me)
  ```

  **C implementation:** [apr_thread_pool.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-838)

  Source: [apr_thread_pool.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-203) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434) · [apr_thread_pool.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-199) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b97b7bdca6125821).

  <a id="reading-method-capi_b97b7bdca6125821"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_tasks_run_count`](../../docs/core_catalog/bindings/os.lm2#L10479)

  **Call shape [`apr_thread_pool_tasks_run_count`](../../docs/core_catalog/bindings/os.lm2#L10479):**

  ```lm2
  os.thread\apr_util\thread_pool_tasks_run_count(input_me)
  ```

  **C implementation:** [apr_thread_pool.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-832)

  Source: [apr_thread_pool.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-195) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434) · [apr_thread_pool.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-191) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3c84192d1f572ae8).

  <a id="reading-method-capi_3c84192d1f572ae8"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_thread_max_get`](../../docs/core_catalog/bindings/os.lm2#L10486)

  Access function for the maximum number of threads

  **Result:** The current maximum number

  **Call shape [`apr_thread_pool_thread_max_get`](../../docs/core_catalog/bindings/os.lm2#L10486):**

  ```lm2
  os.thread\apr_util\thread_pool_thread_max_get(input_me)
  ```

  **C implementation:** [apr_thread_pool.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-949)

  Source: [apr_thread_pool.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-260) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434) · [apr_thread_pool.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-265) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e23172f7a633e45b).

  <a id="reading-method-capi_e23172f7a633e45b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_thread_max_set`](../../docs/core_catalog/bindings/os.lm2#L10308)

  Access function for the maximum number of threads.

  **Result:** The original maximum number of threads

  **Call shape [`apr_thread_pool_thread_max_set`](../../docs/core_catalog/bindings/os.lm2#L10308):**

  ```lm2
  os.thread\apr_util\thread_pool_thread_max_set(input_me input_cnt)
  ```

  **C implementation:** [apr_thread_pool.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-958)

  Source: [apr_thread_pool.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-228) · [LMX adapter: os.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10290) · [apr_thread_pool.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-234) · [LMX adapter: os.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2d3832a4be273cb2).

  <a id="reading-method-capi_2d3832a4be273cb2"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_threads_count`](../../docs/core_catalog/bindings/os.lm2#L10493)

  Get the current number of threads

  **Result:** Total number of threads

  **Call shape [`apr_thread_pool_threads_count`](../../docs/core_catalog/bindings/os.lm2#L10493):**

  ```lm2
  os.thread\apr_util\thread_pool_threads_count(input_me)
  ```

  **C implementation:** [apr_thread_pool.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-816)

  Source: [apr_thread_pool.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-158) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434) · [apr_thread_pool.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-163) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d8f0aadb4c652ec3).

  <a id="reading-method-capi_d8f0aadb4c652ec3"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_threads_high_count`](../../docs/core_catalog/bindings/os.lm2#L10498)

  **Call shape [`apr_thread_pool_threads_high_count`](../../docs/core_catalog/bindings/os.lm2#L10498):**

  ```lm2
  os.thread\apr_util\thread_pool_threads_high_count(input_me)
  ```

  **C implementation:** [apr_thread_pool.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-844)

  Source: [apr_thread_pool.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-211) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434) · [apr_thread_pool.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-207) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_419298c4e0b7c3a6).

  <a id="reading-method-capi_419298c4e0b7c3a6"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_threads_idle_timeout_count`](../../docs/core_catalog/bindings/os.lm2#L10503)

  **Call shape [`apr_thread_pool_threads_idle_timeout_count`](../../docs/core_catalog/bindings/os.lm2#L10503):**

  ```lm2
  os.thread\apr_util\thread_pool_threads_idle_timeout_count(input_me)
  ```

  **C implementation:** [apr_thread_pool.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-850)

  Source: [apr_thread_pool.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-219) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434) · [apr_thread_pool.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-215) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5265a2d5e74dc28a).

  <a id="reading-method-capi_5265a2d5e74dc28a"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_threshold_get`](../../docs/core_catalog/bindings/os.lm2#L10510)

  Access function for the threshold of tasks in queue to trigger a new thread.

  **Result:** The current threshold

  **Call shape [`apr_thread_pool_threshold_get`](../../docs/core_catalog/bindings/os.lm2#L10510):**

  ```lm2
  os.thread\apr_util\thread_pool_threshold_get(input_me)
  ```

  **C implementation:** [apr_thread_pool.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-980)

  Source: [apr_thread_pool.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-276) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434) · [apr_thread_pool.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-281) · [LMX adapter: os.lm2:10434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_63c46f447c13c4e3).

  <a id="reading-method-capi_63c46f447c13c4e3"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_threshold_set`](../../docs/core_catalog/bindings/os.lm2#L10321)

  Access function for the threshold of tasks in queue to trigger a new thread.

  **Result:** The original threshold

  **Call shape [`apr_thread_pool_threshold_set`](../../docs/core_catalog/bindings/os.lm2#L10321):**

  ```lm2
  os.thread\apr_util\thread_pool_threshold_set(input_me input_val)
  ```

  **C implementation:** [apr_thread_pool.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-985)

  Source: [apr_thread_pool.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-267) · [LMX adapter: os.lm2:10312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10312) · [apr_thread_pool.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-273) · [LMX adapter: os.lm2:10312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10312)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0b4b73150f470152).

  <a id="reading-method-capi_0b4b73150f470152"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\thread_pool_top`](../../docs/core_catalog/bindings/os.lm2#L10352)

  Schedule a task to the top of the tasks of same priority.

  **Result:** APR_SUCCESS if the task had been scheduled successfully

  **Call shape [`apr_thread_pool_top`](../../docs/core_catalog/bindings/os.lm2#L10352):**

  ```lm2
  os.thread\apr_util\thread_pool_top(input_me input_func input_param input_priority input_owner)
  ```

  **C implementation:** [apr_thread_pool.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-689)

  Source: [apr_thread_pool.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-117) · [LMX adapter: os.lm2:10326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10326) · [apr_thread_pool.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-126) · [LMX adapter: os.lm2:10326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10326)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9af599ef291c5f7b).

  <a id="reading-method-capi_9af599ef291c5f7b"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_threadpool_add_task`](../../docs/core_catalog/bindings/os.lm2#L10666)

  Atomically adds a single task to the internal task stack (FIFO order). The task is represented as a function pointer `func`, which does work. The `param` is passed to the `func` when the task is started.

  **Call shape [`cute_threadpool_add_task`](../../docs/core_catalog/bindings/os.lm2#L10666):**

  ```lm2
  os.thread\cute_sync\cute_threadpool_add_task(input_pool input_func input_param)
  ```

  **Implementation in header:** [cute_sync.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1307) · [LMX adapter: os.lm2:10656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10656)

  Source: [cute_sync.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-281) · [LMX adapter: os.lm2:10656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10656) · [cute_sync.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-286) · [LMX adapter: os.lm2:10656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10656)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_5309bdba957c9aad).

  <a id="reading-method-capi_5309bdba957c9aad"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_threadpool_create`](../../docs/core_catalog/bindings/os.lm2#L10598)

  Constructs a threadpool containing `thread_count`, useful for implementing job/task systems. `mem_ctx` can be NULL, and is used for custom allocation purposes.

  **Call shape [`cute_threadpool_create`](../../docs/core_catalog/bindings/os.lm2#L10598):**

  ```lm2
  os.thread\cute_sync\cute_threadpool_create(input_thread_count input_mem_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns NULL on error. Will return NULL if `CUTE_SYNC_CACHELINE_SIZE` is less than the actual
  cache line size on a given machine. `CUTE_SYNC_CACHELINE_SIZE` defaults to 128 bytes, and can
  be overidden by defining CUTE_SYNC_CACHELINE_SIZE before including cute_sync.h

  Makes a modest attempt at memory aligning to avoid false sharing, as an optimization.

  </details>

  **Implementation in header:** [cute_sync.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1285) · [LMX adapter: os.lm2:10588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10588)

  Source: [cute_sync.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-269) · [LMX adapter: os.lm2:10588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10588) · [cute_sync.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-279) · [LMX adapter: os.lm2:10588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10588)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_0f6eb245efb585b9).

  <a id="reading-method-capi_0f6eb245efb585b9"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_threadpool_destroy`](../../docs/core_catalog/bindings/os.lm2#L10880)

  Cleans up all resources created from `cute_threadpool_create`.

  **Call shape [`cute_threadpool_destroy`](../../docs/core_catalog/bindings/os.lm2#L10880):**

  ```lm2
  os.thread\cute_sync\cute_threadpool_destroy(input_pool)
  ```

  **Implementation in header:** [cute_sync.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1363) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10875)

  Source: [cute_sync.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-299) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10875) · [cute_sync.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-302) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10875)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_c826adbcc3ff62e6).

  <a id="reading-method-capi_c826adbcc3ff62e6"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_threadpool_kick`](../../docs/core_catalog/bindings/os.lm2#L10886)

  Wakes internal threads to perform tasks and immediately returns.

  **Call shape [`cute_threadpool_kick`](../../docs/core_catalog/bindings/os.lm2#L10886):**

  ```lm2
  os.thread\cute_sync\cute_threadpool_kick(input_pool)
  ```

  **Implementation in header:** [cute_sync.h:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1348) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10875)

  Source: [cute_sync.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-294) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10875) · [cute_sync.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-297) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10875)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_7ca1d6785cfa4b14).

  <a id="reading-method-capi_7ca1d6785cfa4b14"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_threadpool_kick_and_wait`](../../docs/core_catalog/bindings/os.lm2#L10893)

  Wakes internal threads to perform tasks, and waits for all tasks to complete before returning. The calling thread will help perform available tasks while waiting.

  **Call shape [`cute_threadpool_kick_and_wait`](../../docs/core_catalog/bindings/os.lm2#L10893):**

  ```lm2
  os.thread\cute_sync\cute_threadpool_kick_and_wait(input_pool)
  ```

  **Implementation in header:** [cute_sync.h:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1328) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10875)

  Source: [cute_sync.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-288) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10875) · [cute_sync.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-292) · [LMX adapter: os.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10875)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_892a8321564b6f4c).

  <a id="reading-method-capi_892a8321564b6f4c"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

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

- [`os.thread\CreateProcess`](../../docs/core_catalog/bindings/os.lm2#L12129)

  Create a new process.

  **Result:** the newly created and running process, or NULL if the process
  couldn't be created.

  **Call shape [`SDL_CreateProcess`](../../docs/core_catalog/bindings/os.lm2#L12129):**

  ```lm2
  os.thread\sdl\CreateProcess(input_args input_pipe_stdio)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The path to the executable is supplied in args[0]. args[1..N] are
  additional arguments passed on the command line of the new process, and the
  argument list should be terminated with a NULL, e.g.:

  ```c
  const char *args[] = { "myprogram", "argument", NULL };
  ```

  Setting pipe_stdio to true is equivalent to setting
  `SDL_PROP_PROCESS_CREATE_STDIN_NUMBER` and
  `SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER` to `SDL_PROCESS_STDIO_APP`, and
  will allow the use of SDL_ReadProcess() or SDL_GetProcessInput() and
  SDL_GetProcessOutput().

  See SDL_CreateProcessWithProperties() for more details.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateProcessWithProperties
  sa: SDL_GetProcessProperties
  sa: SDL_ReadProcess
  sa: SDL_GetProcessInput
  sa: SDL_GetProcessOutput
  sa: SDL_KillProcess
  sa: SDL_WaitProcess
  sa: SDL_DestroyProcess

  </details>

  **C implementation:** [SDL_process.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-26)

  Source: [SDL_process.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-66) · [LMX adapter: os.lm2:12119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12119) · [SDL_process.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-106) · [LMX adapter: os.lm2:12119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12119)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd0bfabb5834d5df).

  <a id="reading-method-capi_fd0bfabb5834d5df"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\CreateProcessWithProperties`](../../docs/core_catalog/bindings/os.lm2#L12025)

  Create a new process with the specified properties.

  **Result:** the newly created and running process, or NULL if the process
  couldn't be created.

  **Call shape [`SDL_CreateProcessWithProperties`](../../docs/core_catalog/bindings/os.lm2#L12025):**

  ```lm2
  os.thread\sdl\CreateProcessWithProperties(input_props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These are the supported properties:

  - `SDL_PROP_PROCESS_CREATE_ARGS_POINTER`: an array of strings containing
  the program to run, any arguments, and a NULL pointer, e.g. const char
  *args[] = { "myprogram", "argument", NULL }. This is a required property.
  - `SDL_PROP_PROCESS_CREATE_ENVIRONMENT_POINTER`: an SDL_Environment
  pointer. If this property is set, it will be the entire environment for
  the process, otherwise the current environment is used.
  - `SDL_PROP_PROCESS_CREATE_WORKING_DIRECTORY_STRING`: a UTF-8 encoded
  string representing the working directory for the process, defaults to
  the current working directory.
  - `SDL_PROP_PROCESS_CREATE_STDIN_NUMBER`: an SDL_ProcessIO value describing
  where standard input for the process comes from, defaults to
  `SDL_PROCESS_STDIO_NULL`.
  - `SDL_PROP_PROCESS_CREATE_STDIN_POINTER`: an SDL_IOStream pointer used for
  standard input when `SDL_PROP_PROCESS_CREATE_STDIN_NUMBER` is set to
  `SDL_PROCESS_STDIO_REDIRECT`.
  - `SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER`: an SDL_ProcessIO value
  describing where standard output for the process goes to, defaults to
  `SDL_PROCESS_STDIO_INHERITED`.
  - `SDL_PROP_PROCESS_CREATE_STDOUT_POINTER`: an SDL_IOStream pointer used
  for standard output when `SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER` is set
  to `SDL_PROCESS_STDIO_REDIRECT`.
  - `SDL_PROP_PROCESS_CREATE_STDERR_NUMBER`: an SDL_ProcessIO value
  describing where standard error for the process goes to, defaults to
  `SDL_PROCESS_STDIO_INHERITED`.
  - `SDL_PROP_PROCESS_CREATE_STDERR_POINTER`: an SDL_IOStream pointer used
  for standard error when `SDL_PROP_PROCESS_CREATE_STDERR_NUMBER` is set to
  `SDL_PROCESS_STDIO_REDIRECT`.
  - `SDL_PROP_PROCESS_CREATE_STDERR_TO_STDOUT_BOOLEAN`: true if the error
  output of the process should be redirected into the standard output of
  the process. This property has no effect if
  `SDL_PROP_PROCESS_CREATE_STDERR_NUMBER` is set.
  - `SDL_PROP_PROCESS_CREATE_BACKGROUND_BOOLEAN`: true if the process should
  run in the background. In this case the default input and output is
  `SDL_PROCESS_STDIO_NULL` and the exitcode of the process is not
  available, and will always be 0.
  - `SDL_PROP_PROCESS_CREATE_CMDLINE_STRING`: a string containing the program
  to run and any parameters. This string is passed directly to
  `CreateProcess` on Windows, and does nothing on other platforms. This
  property is only important if you want to start programs that does
  non-standard command-line processing, and in most cases using
  `SDL_PROP_PROCESS_CREATE_ARGS_POINTER` is sufficient.

  On POSIX platforms, wait() and waitpid(-1, ...) should not be called, and
  SIGCHLD should not be ignored or handled because those would prevent SDL
  from properly tracking the lifetime of the underlying process. You should
  use SDL_WaitProcess() instead.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateProcess
  sa: SDL_GetProcessProperties
  sa: SDL_ReadProcess
  sa: SDL_GetProcessInput
  sa: SDL_GetProcessOutput
  sa: SDL_KillProcess
  sa: SDL_WaitProcess
  sa: SDL_DestroyProcess

  </details>

  **C implementation:** [SDL_process.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-45)

  Source: [SDL_process.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-158) · [LMX adapter: os.lm2:12018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12018) · [SDL_process.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-227) · [LMX adapter: os.lm2:12018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12018)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_385ed41e633741d3).

  <a id="reading-method-capi_385ed41e633741d3"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\DestroyProcess`](../../docs/core_catalog/bindings/os.lm2#L12581)

  Destroy a previously created process object.

  **Call shape [`SDL_DestroyProcess`](../../docs/core_catalog/bindings/os.lm2#L12581):**

  ```lm2
  os.thread\sdl\DestroyProcess(input_process)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that this does not stop the process, just destroys the SDL object used
  to track it. If you want to stop the process you should use
  SDL_KillProcess().

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateProcess
  sa: SDL_CreateProcessWithProperties
  sa: SDL_KillProcess

  </details>

  **C implementation:** [SDL_process.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-190)

  Source: [SDL_process.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-416) · [LMX adapter: os.lm2:12576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12576) · [SDL_process.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-433) · [LMX adapter: os.lm2:12576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12576)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9d41927ec4d19a4).

  <a id="reading-method-capi_d9d41927ec4d19a4"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\GetProcessInput`](../../docs/core_catalog/bindings/os.lm2#L12565)

  Get the SDL_IOStream associated with process standard input.

  **Result:** the input stream or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetProcessInput`](../../docs/core_catalog/bindings/os.lm2#L12565):**

  ```lm2
  os.thread\sdl\GetProcessInput(input_process)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The process must have been created with SDL_CreateProcess() and pipe_stdio
  set to true, or with SDL_CreateProcessWithProperties() and
  `SDL_PROP_PROCESS_CREATE_STDIN_NUMBER` set to `SDL_PROCESS_STDIO_APP`.

  Writing to this stream can return less data than expected if the process
  hasn't read its input. It may be blocked waiting for its output to be read,
  if so you may need to call SDL_GetProcessOutput() and read the output in
  parallel with writing input.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateProcess
  sa: SDL_CreateProcessWithProperties
  sa: SDL_GetProcessOutput

  </details>

  **C implementation:** [SDL_process.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-119)

  Source: [SDL_process.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-310) · [LMX adapter: os.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12558) · [SDL_process.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-334) · [LMX adapter: os.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12558)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb04d02478c31de2).

  <a id="reading-method-capi_fb04d02478c31de2"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\GetProcessOutput`](../../docs/core_catalog/bindings/os.lm2#L12572)

  Get the SDL_IOStream associated with process standard output.

  **Result:** the output stream or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetProcessOutput`](../../docs/core_catalog/bindings/os.lm2#L12572):**

  ```lm2
  os.thread\sdl\GetProcessOutput(input_process)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The process must have been created with SDL_CreateProcess() and pipe_stdio
  set to true, or with SDL_CreateProcessWithProperties() and
  `SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER` set to `SDL_PROCESS_STDIO_APP`.

  Reading from this stream can return 0 with SDL_GetIOStatus() returning
  SDL_IO_STATUS_NOT_READY if no output is available yet.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateProcess
  sa: SDL_CreateProcessWithProperties
  sa: SDL_GetProcessInput

  </details>

  **C implementation:** [SDL_process.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-135)

  Source: [SDL_process.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-336) · [LMX adapter: os.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12558) · [SDL_process.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-358) · [LMX adapter: os.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12558)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c62d9bd4545cea2).

  <a id="reading-method-capi_2c62d9bd4545cea2"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\GetProcessProperties`](../../docs/core_catalog/bindings/os.lm2#L12554)

  Get the properties associated with a process.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetProcessProperties`](../../docs/core_catalog/bindings/os.lm2#L12554):**

  ```lm2
  os.thread\sdl\GetProcessProperties(input_process)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The following read-only properties are provided by SDL:

  - `SDL_PROP_PROCESS_PID_NUMBER`: the process ID of the process.
  - `SDL_PROP_PROCESS_STDIN_POINTER`: an SDL_IOStream that can be used to
  write input to the process, if it was created with
  `SDL_PROP_PROCESS_CREATE_STDIN_NUMBER` set to `SDL_PROCESS_STDIO_APP`.
  - `SDL_PROP_PROCESS_STDOUT_POINTER`: a non-blocking SDL_IOStream that can
  be used to read output from the process, if it was created with
  `SDL_PROP_PROCESS_CREATE_STDOUT_NUMBER` set to `SDL_PROCESS_STDIO_APP`.
  - `SDL_PROP_PROCESS_STDERR_POINTER`: a non-blocking SDL_IOStream that can
  be used to read error output from the process, if it was created with
  `SDL_PROP_PROCESS_CREATE_STDERR_NUMBER` set to `SDL_PROCESS_STDIO_APP`.
  - `SDL_PROP_PROCESS_BACKGROUND_BOOLEAN`: true if the process is running in
  the background.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateProcess
  sa: SDL_CreateProcessWithProperties

  </details>

  **C implementation:** [SDL_process.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-82)

  Source: [SDL_process.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-242) · [LMX adapter: os.lm2:12547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12547) · [SDL_process.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-271) · [LMX adapter: os.lm2:12547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12547)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd088d382b32750b).

  <a id="reading-method-capi_cd088d382b32750b"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\KillProcess`](../../docs/core_catalog/bindings/os.lm2#L12265)

  Stop a process.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_KillProcess`](../../docs/core_catalog/bindings/os.lm2#L12265):**

  ```lm2
  os.thread\sdl\KillProcess(input_process input_force)
  ```

  <a id="worked-capi_3e3ff47f2a17bf3c"></a>
  **LMX example · `SDL_KillProcess`**

  Record the answer from `KillProcess` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool os.thread\sdl\KillProcess(process force)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateProcess
  sa: SDL_CreateProcessWithProperties
  sa: SDL_WaitProcess
  sa: SDL_DestroyProcess

  </details>

  **C implementation:** [SDL_process.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-151)

  Source: [SDL_process.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-360) · [LMX adapter: os.lm2:12254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12254) · [SDL_process.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-381) · [LMX adapter: os.lm2:12254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12254)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3e3ff47f2a17bf3c).

  <a id="reading-method-capi_3e3ff47f2a17bf3c"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\ReadProcess`](../../docs/core_catalog/bindings/os.lm2#L12297)

  Read all the output from a process.

  **Result:** the data or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ReadProcess`](../../docs/core_catalog/bindings/os.lm2#L12297):**

  ```lm2
  os.thread\sdl\ReadProcess(input_process input_datasize input_exitcode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If a process was created with I/O enabled, you can use this function to
  read the output. This function blocks until the process is complete,
  capturing all output, and providing the process exit code.

  The data is allocated with a zero byte at the end (null terminated) for
  convenience. This extra byte is not included in the value reported via
  `datasize`.

  The data should be freed with SDL_free().

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateProcess
  sa: SDL_CreateProcessWithProperties
  sa: SDL_DestroyProcess

  </details>

  **C implementation:** [SDL_process.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-90)

  Source: [SDL_process.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-279) · [LMX adapter: os.lm2:12286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12286) · [SDL_process.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-308) · [LMX adapter: os.lm2:12286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12286)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d762e8cbef3fd974).

  <a id="reading-method-capi_d762e8cbef3fd974"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`os.thread\pool_note_subprocess`](../../docs/core_catalog/bindings/os.lm2#L8691)

  Register a process to be killed when a pool dies.

  **Call shape [`apr_pool_note_subprocess`](../../docs/core_catalog/bindings/os.lm2#L8691):**

  ```lm2
  os.thread\apr\pool_note_subprocess(input_a input_proc input_how)
  ```

  **C implementation:** [apr_pools.c:2729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2729)

  Source: [apr_thread_proc.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-787) · [LMX adapter: os.lm2:8679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8679) · [apr_thread_proc.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-800) · [LMX adapter: os.lm2:8679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8679)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_64768c8245805e25).

  <a id="reading-method-capi_64768c8245805e25"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`os.thread\proc_create`](../../docs/core_catalog/bindings/os.lm2#L8751)

  Create a new process and execute a new program within that process.

  **Call shape [`apr_proc_create`](../../docs/core_catalog/bindings/os.lm2#L8751):**

  ```lm2
  os.thread\apr\proc_create(input_new_proc input_progname input_args input_env input_attr input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function returns without waiting for the new process to terminate;
  use apr_proc_wait for that.

  </details>

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-207)
  - [netware/proc.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-309)
  - [os2/proc.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-298)
  - [unix/proc.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-344)
  - [win32/proc.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-448)

  </details>

  Source: [apr_thread_proc.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-607) · [LMX adapter: os.lm2:8733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8733) · [apr_thread_proc.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-623) · [LMX adapter: os.lm2:8733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8733)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8082b29d759e385d).

  <a id="reading-method-capi_8082b29d759e385d"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\proc_detach`](../../docs/core_catalog/bindings/os.lm2#L8548)

  Detach the process from the controlling terminal.

  **Call shape [`apr_proc_detach`](../../docs/core_catalog/bindings/os.lm2#L8548):**

  ```lm2
  os.thread\apr\proc_detach(input_daemonize)
  ```

  **C implementation — source variants:** [netware/procsup.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fprocsup.c&lang=en#line-19) · [os2/proc.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-648) · [unix/procsup.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fprocsup.c&lang=en#line-19) · [win32/proc.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-1147)

  Source: [apr_thread_proc.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-695) · [LMX adapter: os.lm2:8541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8541) · [apr_thread_proc.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-701) · [LMX adapter: os.lm2:8541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8541)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6393b7e1c6aa72b4).

  <a id="reading-method-capi_6393b7e1c6aa72b4"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\proc_fork`](../../docs/core_catalog/bindings/os.lm2#L8793)

  This is currently the only non-portable call in APR. This executes a standard unix fork. returns APR_INCHILD for the child, and APR_INPARENT for the parent or an error.

  **Call shape [`apr_proc_fork`](../../docs/core_catalog/bindings/os.lm2#L8793):**

  ```lm2
  os.thread\apr\proc_fork(input_proc input_cont)
  ```

  **C implementation — source variants:** [beos/proc.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-133) · [netware/proc.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-221) · [os2/proc.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-222) · [unix/proc.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-219)

  Source: [apr_thread_proc.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-596) · [LMX adapter: os.lm2:8784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8784) · [apr_thread_proc.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-604) · [LMX adapter: os.lm2:8784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_abfc3e230f98aaba).

  <a id="reading-method-capi_abfc3e230f98aaba"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\proc_kill`](../../docs/core_catalog/bindings/os.lm2#L8764)

  Terminate a process.

  **Call shape [`apr_proc_kill`](../../docs/core_catalog/bindings/os.lm2#L8764):**

  ```lm2
  os.thread\apr\proc_kill(input_proc input_sig)
  ```

  **C implementation — source variants:** [netware/signals.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=en#line-28) · [unix/signals.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-35) · [win32/signals.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=en#line-36)

  Source: [apr_thread_proc.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-780) · [LMX adapter: os.lm2:8756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8756) · [apr_thread_proc.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-785) · [LMX adapter: os.lm2:8756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8756)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2bdce5611f79d8a4).

  <a id="reading-method-capi_2bdce5611f79d8a4"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\proc_other_child_alert`](../../docs/core_catalog/bindings/os.lm2#L8779)

  Notify the maintenance callback of a registered other child process that application has detected an event, such as death. An example of code using this behavior;

  **Call shape [`apr_proc_other_child_alert`](../../docs/core_catalog/bindings/os.lm2#L8779):**

  ```lm2
  os.thread\apr\proc_other_child_alert(input_proc input_reason input_status)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  rv = apr_proc_wait_all_procs(&proc, &exitcode, &status, APR_WAIT, p);
  if (APR_STATUS_IS_CHILD_DONE(rv)) {
  \#if APR_HAS_OTHER_CHILD
  if (apr_proc_other_child_alert(&proc, APR_OC_REASON_DEATH, status)
  == APR_SUCCESS) {
  ;  (already handled)
  }
  else
  \#endif
  [... handling non-otherchild processes death ...]

  </details>

  **C implementation — source variants:** [otherchild.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-103) · [otherchild.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-203)

  Source: [apr_thread_proc.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-738) · [LMX adapter: os.lm2:8769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8769) · [apr_thread_proc.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-758) · [LMX adapter: os.lm2:8769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8769)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a0f99c20c20ebb3f).

  <a id="reading-method-capi_a0f99c20c20ebb3f"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\proc_other_child_refresh`](../../docs/core_catalog/bindings/os.lm2#L8674)

  Test one specific other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.

  **Call shape [`apr_proc_other_child_refresh`](../../docs/core_catalog/bindings/os.lm2#L8674):**

  ```lm2
  os.thread\apr\proc_other_child_refresh(input_ocr input_reason)
  ```

  **C implementation — source variants:** [otherchild.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-121) · [otherchild.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-210)

  Source: [apr_thread_proc.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-762) · [LMX adapter: os.lm2:8666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8666) · [apr_thread_proc.h:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-769) · [LMX adapter: os.lm2:8666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b8a86d42524ca2eb).

  <a id="reading-method-capi_b8a86d42524ca2eb"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\proc_other_child_refresh_all`](../../docs/core_catalog/bindings/os.lm2#L8558)

  Test all registered other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.

  **Call shape [`apr_proc_other_child_refresh_all`](../../docs/core_catalog/bindings/os.lm2#L8558):**

  ```lm2
  os.thread\apr\proc_other_child_refresh_all(input_reason)
  ```

  **C implementation — source variants:** [otherchild.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-179) · [otherchild.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-216)

  Source: [apr_thread_proc.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-772) · [LMX adapter: os.lm2:8552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8552) · [apr_thread_proc.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-778) · [LMX adapter: os.lm2:8552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8552)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2bdb404b47081028).

  <a id="reading-method-capi_2bdb404b47081028"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\proc_other_child_register`](../../docs/core_catalog/bindings/os.lm2#L8728)

  Register an other_child -- a child associated to its registered maintence callback. This callback is invoked when the process dies, is disconnected or disappears. write_fd duplicates the proc->out stream, it's really redundant and should be replaced in the APR 1.0 API with a bitflag of which proc->in/out/err handles should be health checked. no platform currently tests the pipes health.

  **Call shape [`apr_proc_other_child_register`](../../docs/core_catalog/bindings/os.lm2#L8728):**

  ```lm2
  os.thread\apr\proc_other_child_register(input_proc input_maintenance input_data input_write_fd input_p)
  ```

  **C implementation — source variants:** [otherchild.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-55) · [otherchild.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-191)

  Source: [apr_thread_proc.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-703) · [LMX adapter: os.lm2:8710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8710) · [apr_thread_proc.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-720) · [LMX adapter: os.lm2:8710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8710)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9e25d0cf0feb594e).

  <a id="reading-method-capi_9e25d0cf0feb594e"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\proc_other_child_unregister`](../../docs/core_catalog/bindings/os.lm2#L9594)

  Stop watching the specified other child.

  **Call shape [`apr_proc_other_child_unregister`](../../docs/core_catalog/bindings/os.lm2#L9594):**

  ```lm2
  os.thread\apr\proc_other_child_unregister(input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Since this can be called by a maintenance function while we're
  scanning the other_children list, all scanners should protect
  themself by loading ocr->next before calling any maintenance
  function.

  </details>

  **C implementation — source variants:** [otherchild.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-86) · [otherchild.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fotherchild.c&lang=en#line-198)

  Source: [apr_thread_proc.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-727) · [LMX adapter: os.lm2:9589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9589) · [apr_thread_proc.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-736) · [LMX adapter: os.lm2:9589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9589)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6e5a622c84fbf213).

  <a id="reading-method-capi_6e5a622c84fbf213"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\proc_wait`](../../docs/core_catalog/bindings/os.lm2#L8815)

  Wait for a child process to die The child's status is in the return code to this process. It is one of:

  **Call shape [`apr_proc_wait`](../../docs/core_catalog/bindings/os.lm2#L8815):**

  ```lm2
  os.thread\apr\proc_wait(input_proc input_exitcode input_exitwhy input_waithow)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  APR_CHILD_DONE     -- child is no longer running.
  APR_CHILD_NOTDONE  -- child is still running.

  </details>

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-299)
  - [netware/proc.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-390)
  - [os2/proc.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-627)
  - [unix/proc.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-622)
  - [win32/proc.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-1118)

  </details>

  Source: [apr_thread_proc.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-630) · [LMX adapter: os.lm2:8798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8798) · [apr_thread_proc.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-656) · [LMX adapter: os.lm2:8798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8798)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d68365ba7ac6d9cc).

  <a id="reading-method-capi_d68365ba7ac6d9cc"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\proc_wait_all_procs`](../../docs/core_catalog/bindings/os.lm2#L8840)

  Wait for any current child process to die and return information about that child. Passing proc as a *proc rather than **proc was an odd choice for some platforms... this should be revisited in 1.0

  **Call shape [`apr_proc_wait_all_procs`](../../docs/core_catalog/bindings/os.lm2#L8840):**

  ```lm2
  os.thread\apr\proc_wait_all_procs(input_proc input_exitcode input_exitwhy input_waithow input_p)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-289)
  - [netware/proc.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-380)
  - [os2/proc.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-602)
  - [unix/proc.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-612)
  - [win32/proc.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-992)

  </details>

  Source: [apr_thread_proc.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-660) · [LMX adapter: os.lm2:8820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8820) · [apr_thread_proc.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-686) · [LMX adapter: os.lm2:8820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8820)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_98595f99f92a2c81).

  <a id="reading-method-capi_98595f99f92a2c81"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\procattr_addrspace_set`](../../docs/core_catalog/bindings/os.lm2#L8869)

  Determine if the child should start in its own address space or using the current one from its parent

  **Call shape [`apr_procattr_addrspace_set`](../../docs/core_catalog/bindings/os.lm2#L8869):**

  ```lm2
  os.thread\apr\procattr_addrspace_set(input_attr input_addrspace)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-200)
  - [netware/proc.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-302)
  - [os2/proc.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-289)
  - [unix/proc.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-307)
  - [win32/proc.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-400)

  </details>

  Source: [apr_thread_proc.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-552) · [LMX adapter: os.lm2:8860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8860) · [apr_thread_proc.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-559) · [LMX adapter: os.lm2:8860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8860)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c5a55bd9366b6a6a).

  <a id="reading-method-capi_c5a55bd9366b6a6a"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\procattr_child_err_set`](../../docs/core_catalog/bindings/os.lm2#L9385)

  Set the child_err and parent_err values to existing apr_file_t values. This is NOT a required initializer function. This is useful if you have already opened a pipe (or multiple files) that you wish to use, perhaps persistently across multiple process invocations - such as a log file. Note that calling this function with two NULL files on some platforms creates an APR_FULL_BLOCK pipe, but this behavior is neither portable nor is it supported. @see apr_procattr_io_set instead for simple pipes.

  **Call shape [`apr_procattr_child_err_set`](../../docs/core_catalog/bindings/os.lm2#L9385):**

  ```lm2
  os.thread\apr\procattr_child_err_set(input_attr input_child_err input_parent_err)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-401)
  - [netware/proc.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-170)
  - [os2/proc.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-171)
  - [unix/proc.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-161)
  - [win32/proc.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-179)

  </details>

  Source: [apr_thread_proc.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-456) · [LMX adapter: os.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9373) · [apr_thread_proc.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-469) · [LMX adapter: os.lm2:9373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9373)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_74302cb3fcc9cad2).

  <a id="reading-method-capi_74302cb3fcc9cad2"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\procattr_child_errfn_set`](../../docs/core_catalog/bindings/os.lm2#L8984)

  Specify an error function to be called in the child process if APR encounters an error in the child prior to running the specified program. At the present time, it will only be called from apr_proc_create() on platforms where fork() is used. It will never be called on other platforms, on those platforms apr_proc_create() will return the error in the parent process rather than invoke the callback in the now-forked child process.

  **Call shape [`apr_procattr_child_errfn_set`](../../docs/core_catalog/bindings/os.lm2#L8984):**

  ```lm2
  os.thread\apr\procattr_child_errfn_set(input_attr input_errfn)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-186)
  - [netware/proc.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-288)
  - [os2/proc.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-273)
  - [unix/proc.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-293)
  - [win32/proc.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-386)

  </details>

  Source: [apr_thread_proc.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-523) · [LMX adapter: os.lm2:8973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8973) · [apr_thread_proc.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-534) · [LMX adapter: os.lm2:8973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8973)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_49dc93b444814606).

  <a id="reading-method-capi_49dc93b444814606"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\procattr_child_in_set`](../../docs/core_catalog/bindings/os.lm2#L9401)

  Set the child_in and/or parent_in values to existing apr_file_t values.

  **Call shape [`apr_procattr_child_in_set`](../../docs/core_catalog/bindings/os.lm2#L9401):**

  ```lm2
  os.thread\apr\procattr_child_in_set(input_attr input_child_in input_parent_in)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the child_in and/or parent_in values to existing apr_file_t values. This is NOT a required initializer function. This is useful if you have already opened a pipe (or multiple files) that you wish to use, perhaps persistently across multiple process invocations - such as a log file. You can save some extra function calls by not creating your own pipe since this creates one in the process space for you. Note that calling this function with two NULL files on some platforms creates an APR_FULL_BLOCK pipe, but this behavior is neither portable nor is it supported. @see apr_procattr_io_set instead for simple pipes.

  </details>

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-345)
  - [netware/proc.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-110)
  - [os2/proc.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-113)
  - [unix/proc.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-93)
  - [win32/proc.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-127)

  </details>

  Source: [apr_thread_proc.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-420) · [LMX adapter: os.lm2:9389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9389) · [apr_thread_proc.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-435) · [LMX adapter: os.lm2:9389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9389)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_aaa739b070aad5d0).

  <a id="reading-method-capi_aaa739b070aad5d0"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\procattr_child_out_set`](../../docs/core_catalog/bindings/os.lm2#L9417)

  Set the child_out and parent_out values to existing apr_file_t values. This is NOT a required initializer function. This is useful if you have already opened a pipe (or multiple files) that you wish to use, perhaps persistently across multiple process invocations - such as a log file. Note that calling this function with two NULL files on some platforms creates an APR_FULL_BLOCK pipe, but this behavior is neither portable nor is it supported. @see apr_procattr_io_set instead for simple pipes.

  **Call shape [`apr_procattr_child_out_set`](../../docs/core_catalog/bindings/os.lm2#L9417):**

  ```lm2
  os.thread\apr\procattr_child_out_set(input_attr input_child_out input_parent_out)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-373)
  - [netware/proc.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-140)
  - [os2/proc.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-142)
  - [unix/proc.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-127)
  - [win32/proc.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-153)

  </details>

  Source: [apr_thread_proc.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-439) · [LMX adapter: os.lm2:9405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9405) · [apr_thread_proc.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-452) · [LMX adapter: os.lm2:9405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9405)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0a5385c48d26640d).

  <a id="reading-method-capi_0a5385c48d26640d"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\procattr_cmdtype_set`](../../docs/core_catalog/bindings/os.lm2#L8855)

  Set what type of command the child process will call.

  **Call shape [`apr_procattr_cmdtype_set`](../../docs/core_catalog/bindings/os.lm2#L8855):**

  ```lm2
  os.thread\apr\procattr_cmdtype_set(input_attr input_cmd)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-120)
  - [netware/proc.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-207)
  - [os2/proc.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-209)
  - [unix/proc.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-205)
  - [win32/proc.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-215)

  </details>

  Source: [apr_thread_proc.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-483) · [LMX adapter: os.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8845) · [apr_thread_proc.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-494) · [LMX adapter: os.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8845)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_269e91fef18b4dbb).

  <a id="reading-method-capi_269e91fef18b4dbb"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\procattr_create`](../../docs/core_catalog/bindings/os.lm2#L9265)

  Create and initialize a new procattr variable

  **Call shape [`apr_procattr_create`](../../docs/core_catalog/bindings/os.lm2#L9265):**

  ```lm2
  os.thread\apr\procattr_create(input_new_attr input_cont)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-31)
  - [netware/proc.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-43)
  - [os2/proc.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-42)
  - [unix/proc.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-28)
  - [win32/proc.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-68)

  </details>

  Source: [apr_thread_proc.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-394) · [LMX adapter: os.lm2:9257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9257) · [apr_thread_proc.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-399) · [LMX adapter: os.lm2:9257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9257)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_73c23d7931ea7f08).

  <a id="reading-method-capi_73c23d7931ea7f08"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\procattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L8897)

  Determine if the child should start in detached state.

  **Call shape [`apr_procattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L8897):**

  ```lm2
  os.thread\apr\procattr_detach_set(input_attr input_detach)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-127)
  - [netware/proc.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-214)
  - [os2/proc.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-216)
  - [unix/proc.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-212)
  - [win32/proc.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-222)

  </details>

  Source: [apr_thread_proc.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-497) · [LMX adapter: os.lm2:8889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8889) · [apr_thread_proc.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-502) · [LMX adapter: os.lm2:8889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8889)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_04d669c849cce5ce).

  <a id="reading-method-capi_04d669c849cce5ce"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\procattr_dir_set`](../../docs/core_catalog/bindings/os.lm2#L8941)

  Set which directory the child process should start executing in.

  **Call shape [`apr_procattr_dir_set`](../../docs/core_catalog/bindings/os.lm2#L8941):**

  ```lm2
  os.thread\apr\procattr_dir_set(input_attr input_dir)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-102)
  - [netware/proc.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-200)
  - [os2/proc.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-200)
  - [unix/proc.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-194)
  - [win32/proc.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-205)

  </details>

  Source: [apr_thread_proc.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-473) · [LMX adapter: os.lm2:8932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8932) · [apr_thread_proc.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-480) · [LMX adapter: os.lm2:8932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8932)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a599a995339db2c0).

  <a id="reading-method-capi_a599a995339db2c0"></a>

  [Explore: How files, directories and storage media preserve program data](../read.html?doc=html/reading/files-paths.en.md&lang=en)

- [`os.thread\procattr_error_check_set`](../../docs/core_catalog/bindings/os.lm2#L8885)

  Specify that apr_proc_create() should do whatever it can to report failures to the caller of apr_proc_create(), rather than find out in the child. This flag only affects apr_proc_create() on platforms where fork() is used. This leads to extra overhead in the calling process, but that may help the application handle such errors more gracefully.

  **Call shape [`apr_procattr_error_check_set`](../../docs/core_catalog/bindings/os.lm2#L8885):**

  ```lm2
  os.thread\apr\procattr_error_check_set(input_attr input_chk)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-193)
  - [netware/proc.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-295)
  - [os2/proc.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-282)
  - [unix/proc.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-300)
  - [win32/proc.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-393)

  </details>

  Source: [apr_thread_proc.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-537) · [LMX adapter: os.lm2:8873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8873) · [apr_thread_proc.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-549) · [LMX adapter: os.lm2:8873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8873)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5f97ecd763560aac).

  <a id="reading-method-capi_5f97ecd763560aac"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\procattr_group_set`](../../docs/core_catalog/bindings/os.lm2#L8953)

  Set the group used for running process

  **Call shape [`apr_procattr_group_set`](../../docs/core_catalog/bindings/os.lm2#L8953):**

  ```lm2
  os.thread\apr\procattr_group_set(input_attr input_groupname)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-442)
  - [netware/proc.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-502)
  - [os2/proc.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-660)
  - [unix/proc.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-334)
  - [win32/proc.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-337)

  </details>

  Source: [apr_thread_proc.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-574) · [LMX adapter: os.lm2:8945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8945) · [apr_thread_proc.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-579) · [LMX adapter: os.lm2:8945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8945)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_929599908ab0d436).

  <a id="reading-method-capi_929599908ab0d436"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\procattr_io_set`](../../docs/core_catalog/bindings/os.lm2#L8912)

  Determine if any of stdin, stdout, or stderr should be linked to pipes when starting a child process.

  **Call shape [`apr_procattr_io_set`](../../docs/core_catalog/bindings/os.lm2#L8912):**

  ```lm2
  os.thread\apr\procattr_io_set(input_attr input_in input_out input_err)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If APR_NO_PIPE, there will be no special channel, the child
  inherits the parent's corresponding stdio stream.  If APR_NO_FILE is
  specified, that corresponding stream is closed in the child (and will
  be INVALID_HANDLE_VALUE when inspected on Win32). This can have ugly
  side effects, as the next file opened in the child on Unix will fall
  into the stdio stream fd slot!

  </details>

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-52)
  - [netware/proc.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-59)
  - [os2/proc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-63)
  - [unix/proc.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-42)
  - [win32/proc.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-77)

  </details>

  Source: [apr_thread_proc.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-402) · [LMX adapter: os.lm2:8902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8902) · [apr_thread_proc.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-416) · [LMX adapter: os.lm2:8902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8902)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2aca5ad89811b014).

  <a id="reading-method-capi_2aca5ad89811b014"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\procattr_limit_set`](../../docs/core_catalog/bindings/os.lm2#L8927)

  Set the Resource Utilization limits when starting a new process.

  **Call shape [`apr_procattr_limit_set`](../../docs/core_catalog/bindings/os.lm2#L8927):**

  ```lm2
  os.thread\apr\procattr_limit_set(input_attr input_what input_limit)
  ```

  **C implementation — source variants:** [beos/proc.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-429) · [netware/proc.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-452) · [unix/proc.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-681)

  Source: [apr_thread_proc.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-506) · [LMX adapter: os.lm2:8917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8917) · [apr_thread_proc.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-518) · [LMX adapter: os.lm2:8917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8917)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7dfe5d7c867548fd).

  <a id="reading-method-capi_7dfe5d7c867548fd"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\procattr_perms_set_register`](../../docs/core_catalog/bindings/os.lm2#L9001)

  Register permission set function

  **Call shape [`apr_procattr_perms_set_register`](../../docs/core_catalog/bindings/os.lm2#L9001):**

  ```lm2
  os.thread\apr\procattr_perms_set_register(input_attr input_perms_set_fn input_data input_perms)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-448)
  - [netware/proc.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-509)
  - [os2/proc.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-666)
  - [unix/proc.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-724)
  - [win32/proc.c:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-1152)

  </details>

  Source: [apr_thread_proc.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-583) · [LMX adapter: os.lm2:8989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8989) · [apr_thread_proc.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-590) · [LMX adapter: os.lm2:8989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8989)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fdfc8af80a29aed3).

  <a id="reading-method-capi_fdfc8af80a29aed3"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\procattr_user_set`](../../docs/core_catalog/bindings/os.lm2#L8968)

  Set the username used for running process

  **Call shape [`apr_procattr_user_set`](../../docs/core_catalog/bindings/os.lm2#L8968):**

  ```lm2
  os.thread\apr\procattr_user_set(input_attr input_username input_password)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fproc.c&lang=en#line-435)
  - [netware/proc.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fproc.c&lang=en#line-494)
  - [os2/proc.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fproc.c&lang=en#line-653)
  - [unix/proc.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fproc.c&lang=en#line-314)
  - [win32/proc.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fproc.c&lang=en#line-240)

  </details>

  Source: [apr_thread_proc.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-562) · [LMX adapter: os.lm2:8958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8958) · [apr_thread_proc.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_thread_proc.h&lang=en#line-570) · [LMX adapter: os.lm2:8958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8958)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6b2dc9fc33ec48df).

  <a id="reading-method-capi_6b2dc9fc33ec48df"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\proc_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L9252)

  Re-open a mutex in a child process. This function must be called to maintain portability, even if the underlying lock mechanism does not require it.

  **Call shape [`apr_proc_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L9252):**

  ```lm2
  os.thread\apr\proc_mutex_child_init(input_mutex input_fname input_pool)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-74)
  - [netware/proc_mutex.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-54)
  - [os2/proc_mutex.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-110)
  - [unix/proc_mutex.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1568)
  - [win32/proc_mutex.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-87)

  </details>

  Source: [apr_proc_mutex.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-87) · [LMX adapter: os.lm2:9239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9239) · [apr_proc_mutex.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-98) · [LMX adapter: os.lm2:9239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9239)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a228df205062c310).

  <a id="reading-method-capi_a228df205062c310"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\proc_mutex_cleanup`](../../docs/core_catalog/bindings/os.lm2#L9604)

  Destroy the mutex and free the memory associated with the lock.

  **Call shape [`apr_proc_mutex_cleanup`](../../docs/core_catalog/bindings/os.lm2#L9604):**

  ```lm2
  os.thread\apr\proc_mutex_cleanup(input_mutex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function is generally used to kill a cleanup on an already
  created mutex

  </details>

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-158)
  - [netware/proc_mutex.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-90)
  - [os2/proc_mutex.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-52)
  - [unix/proc_mutex.c:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1600)
  - [win32/proc_mutex.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-219)

  </details>

  Source: [apr_proc_mutex.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-141) · [LMX adapter: os.lm2:9598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9598) · [apr_proc_mutex.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-147) · [LMX adapter: os.lm2:9598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9598)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4dac23351169cce9).

  <a id="reading-method-capi_4dac23351169cce9"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\proc_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9234)

  Create and initialize a mutex that can be used to synchronize processes.

  **Call shape [`apr_proc_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9234):**

  ```lm2
  os.thread\apr\proc_mutex_create(input_mutex input_fname input_mech input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: apr_lockmech_e
  warning: Check APR_HAS_foo_SERIALIZE defines to see if the platform supports
  APR_LOCK_foo.  Only APR_LOCK_DEFAULT is portable.

  </details>

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-42)
  - [netware/proc_mutex.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-23)
  - [os2/proc_mutex.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-79)
  - [unix/proc_mutex.c:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1550)
  - [win32/proc_mutex.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-38)

  </details>

  Source: [apr_proc_mutex.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-61) · [LMX adapter: os.lm2:9219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9219) · [apr_proc_mutex.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-82) · [LMX adapter: os.lm2:9219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9219)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c08bfc73b1d4dd26).

  <a id="reading-method-capi_c08bfc73b1d4dd26"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\proc_mutex_defname`](../../docs/core_catalog/bindings/os.lm2#L9576)

  Display the name of the default mutex: APR_LOCK_DEFAULT

  **Call shape [`apr_proc_mutex_defname`](../../docs/core_catalog/bindings/os.lm2#L9576):**

  ```lm2
  os.thread\apr\proc_mutex_defname()
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-179)
  - [netware/proc_mutex.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-117)
  - [os2/proc_mutex.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-73)
  - [unix/proc_mutex.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1522)
  - [win32/proc_mutex.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-239)

  </details>

  Source: [apr_proc_mutex.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-170) · [LMX adapter: os.lm2:9570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9570) · [apr_proc_mutex.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-173) · [LMX adapter: os.lm2:9570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9570)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0d736cb8fc874bcc).

  <a id="reading-method-capi_0d736cb8fc874bcc"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\proc_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9707)

  Destroy the mutex and free the memory associated with the lock.

  **Call shape [`apr_proc_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L9707):**

  ```lm2
  os.thread\apr\proc_mutex_destroy(input_mutex)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-148)
  - [netware/proc_mutex.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-95)
  - [os2/proc_mutex.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-201)
  - [unix/proc_mutex.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-24)
  - [win32/proc_mutex.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-208)

  </details>

  Source: [apr_proc_mutex.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-135) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9701) · [apr_proc_mutex.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-139) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5183c36b875fc808).

  <a id="reading-method-capi_5183c36b875fc808"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\proc_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9714)

  Acquire the lock for the given mutex. If the mutex is already locked, the current thread will be put to sleep until the lock becomes available.

  **Call shape [`apr_proc_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L9714):**

  ```lm2
  os.thread\apr\proc_mutex_lock(input_mutex)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-81)
  - [netware/proc_mutex.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-61)
  - [os2/proc_mutex.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-136)
  - [unix/proc_mutex.c:1575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1575)
  - [win32/proc_mutex.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-140)

  </details>

  Source: [apr_proc_mutex.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-102) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9701) · [apr_proc_mutex.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-107) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f3b484c45f5f183c).

  <a id="reading-method-capi_f3b484c45f5f183c"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\proc_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L9739)

  Return the name of the lockfile for the mutex, or NULL if the mutex doesn't use a lock file

  **Call shape [`apr_proc_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L9739):**

  ```lm2
  os.thread\apr\proc_mutex_lockfile(input_mutex)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-164)
  - [netware/proc_mutex.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-102)
  - [os2/proc_mutex.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-58)
  - [unix/proc_mutex.c:1615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1615)
  - [win32/proc_mutex.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-224)

  </details>

  Source: [apr_proc_mutex.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-149) · [LMX adapter: os.lm2:9732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9732) · [apr_proc_mutex.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-154) · [LMX adapter: os.lm2:9732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9732)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e0bacd822e283019).

  <a id="reading-method-capi_e0bacd822e283019"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\proc_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L9697)

  Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

  **Call shape [`apr_proc_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L9697):**

  ```lm2
  os.thread\apr\proc_mutex_mech(input_mutex)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-169)
  - [netware/proc_mutex.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-107)
  - [os2/proc_mutex.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-63)
  - [unix/proc_mutex.c:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1605)
  - [win32/proc_mutex.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-229)

  </details>

  Source: [apr_proc_mutex.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-156) · [LMX adapter: os.lm2:9691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9691) · [apr_proc_mutex.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-161) · [LMX adapter: os.lm2:9691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9691)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c87de296cd827bea).

  <a id="reading-method-capi_c87de296cd827bea"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\proc_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L9746)

  Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

  **Call shape [`apr_proc_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L9746):**

  ```lm2
  os.thread\apr\proc_mutex_name(input_mutex)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-174)
  - [netware/proc_mutex.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-112)
  - [os2/proc_mutex.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-68)
  - [unix/proc_mutex.c:1610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1610)
  - [win32/proc_mutex.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-234)

  </details>

  Source: [apr_proc_mutex.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-163) · [LMX adapter: os.lm2:9732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9732) · [apr_proc_mutex.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-168) · [LMX adapter: os.lm2:9732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9732)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7def6ba9a5a09d98).

  <a id="reading-method-capi_7def6ba9a5a09d98"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\proc_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L8705)

  Attempt to acquire the lock for the given mutex until timeout expires. If the acquisition time outs, the call returns with APR_TIMEUP.

  **Call shape [`apr_proc_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L8705):**

  ```lm2
  os.thread\apr\proc_mutex_timedlock(input_mutex input_timeout)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: A negative or nul timeout means immediate attempt, returning
  APR_TIMEUP without blocking if it the lock is already acquired.

  </details>

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-111)
  - [netware/proc_mutex.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-75)
  - [os2/proc_mutex.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-164)
  - [unix/proc_mutex.c:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1585)
  - [win32/proc_mutex.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-167)

  </details>

  Source: [apr_proc_mutex.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-118) · [LMX adapter: os.lm2:8696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8696) · [apr_proc_mutex.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-126) · [LMX adapter: os.lm2:8696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8696)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5fc86599d92fc5ca).

  <a id="reading-method-capi_5fc86599d92fc5ca"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\proc_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9722)

  Attempt to acquire the lock for the given mutex. If the mutex has already been acquired, the call returns immediately with APR_EBUSY.

  **Call shape [`apr_proc_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L9722):**

  ```lm2
  os.thread\apr\proc_mutex_trylock(input_mutex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Attempt to acquire the lock for the given mutex. If the mutex has already been acquired, the call returns immediately with APR_EBUSY.

  Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

  </details>

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-94)
  - [netware/proc_mutex.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-68)
  - [os2/proc_mutex.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-150)
  - [unix/proc_mutex.c:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1580)
  - [win32/proc_mutex.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-152)

  </details>

  Source: [apr_proc_mutex.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-109) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9701) · [apr_proc_mutex.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-116) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a1299c8ead96ee28).

  <a id="reading-method-capi_a1299c8ead96ee28"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\proc_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9728)

  Release the lock for the given mutex.

  **Call shape [`apr_proc_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L9728):**

  ```lm2
  os.thread\apr\proc_mutex_unlock(input_mutex)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-135)
  - [netware/proc_mutex.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-83)
  - [os2/proc_mutex.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-186)
  - [unix/proc_mutex.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1595)
  - [win32/proc_mutex.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-200)

  </details>

  Source: [apr_proc_mutex.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-129) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9701) · [apr_proc_mutex.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_proc_mutex.h&lang=en#line-133) · [LMX adapter: os.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_96be46d91cb2f282).

  <a id="reading-method-capi_96be46d91cb2f282"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\WaitProcess`](../../docs/core_catalog/bindings/os.lm2#L12281)

  Wait for a process to finish.

  **Result:** true if the process exited, false otherwise.

  **Call shape [`SDL_WaitProcess`](../../docs/core_catalog/bindings/os.lm2#L12281):**

  ```lm2
  os.thread\sdl\WaitProcess(input_process input_block input_exitcode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called multiple times to get the status of a process.

  The exit code will be the exit code of the process if it terminates
  normally, a negative signal if it terminated due to a signal, or -255
  otherwise. It will not be changed if the process is still running.

  If you create a process with standard output piped to the application
  (`pipe_stdio` being true) then you should read all of the process output
  before calling SDL_WaitProcess(). If you don't do this the process might be
  blocked indefinitely waiting for output to be read and SDL_WaitProcess()
  will never return true;

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateProcess
  sa: SDL_CreateProcessWithProperties
  sa: SDL_KillProcess
  sa: SDL_DestroyProcess

  </details>

  **C implementation:** [SDL_process.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fprocess%2FSDL_process.c&lang=en#line-164)

  Source: [SDL_process.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-383) · [LMX adapter: os.lm2:12270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12270) · [SDL_process.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_process.h&lang=en#line-414) · [LMX adapter: os.lm2:12270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12270)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed478c7ff5a671ff).

  <a id="reading-method-capi_ed478c7ff5a671ff"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

### Signals and handlers

A signal can be routed to a handler or have its blocking changed in the current context.

`signo`/`signum` selects a signal; `func` is its handler. Block/unblock changes the signal mask, description_get returns its description, and init takes pool `pglobal`.

- [`os.thread\signal`](../../docs/core_catalog/bindings/os.lm2#L8600)

  Set the signal handler function for a given signal

  **Call shape [`apr_signal`](../../docs/core_catalog/bindings/os.lm2#L8600):**

  ```lm2
  os.thread\apr\signal(input_signo input_func)
  ```

  **C implementation:** [signals.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-74)

  Source: [apr_signal.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=en#line-59) · [LMX adapter: os.lm2:8592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8592) · [apr_signal.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=en#line-64) · [LMX adapter: os.lm2:8592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8592)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4f0e92b8d9167b02).

  <a id="reading-method-capi_4f0e92b8d9167b02"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\signal_block`](../../docs/core_catalog/bindings/os.lm2#L8569)

  Block the delivery of a particular signal

  **Result:** status

  **Call shape [`apr_signal_block`](../../docs/core_catalog/bindings/os.lm2#L8569):**

  ```lm2
  os.thread\apr\signal_block(input_signum)
  ```

  **C implementation — source variants:** [netware/signals.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=en#line-73) · [unix/signals.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-429) · [win32/signals.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=en#line-59)

  Source: [apr_signal.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=en#line-89) · [LMX adapter: os.lm2:8562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8562) · [apr_signal.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=en#line-94) · [LMX adapter: os.lm2:8562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7c2f7cddeb7efffa).

  <a id="reading-method-capi_7c2f7cddeb7efffa"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\signal_description_get`](../../docs/core_catalog/bindings/os.lm2#L8587)

  Get the description for a specific signal number

  **Result:** The description of the signal

  **Call shape [`apr_signal_description_get`](../../docs/core_catalog/bindings/os.lm2#L8587):**

  ```lm2
  os.thread\apr\signal_description_get(input_signum)
  ```

  <a id="worked-capi_d40215d10b5e8da7"></a>
  **LMX example · `apr_signal_description_get`**

  Save the address returned by `signal_description_get` and check it before accessing the data.

  ```lm2
  const: address :@char os.thread\apr\signal_description_get(signum)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation — source variants:** [netware/signals.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=en#line-38) · [unix/signals.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-117) · [unix/signals.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-262) · [win32/signals.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=en#line-54)

  Source: [apr_signal.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=en#line-75) · [LMX adapter: os.lm2:8580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8580) · [apr_signal.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=en#line-80) · [LMX adapter: os.lm2:8580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8580)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d40215d10b5e8da7).

  <a id="reading-method-capi_d40215d10b5e8da7"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\signal_init`](../../docs/core_catalog/bindings/os.lm2#L9686)

  APR-private function for initializing the signal package

  **Call shape [`apr_signal_init`](../../docs/core_catalog/bindings/os.lm2#L9686):**

  ```lm2
  os.thread\apr\signal_init(input_pglobal)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  AC_DECL_SYS_SIGLIST defines either of these symbols depending
  on the version of autoconf used.

  </details>

  **C implementation — source variants:** [netware/signals.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=en#line-34) · [unix/signals.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-114) · [unix/signals.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-148) · [win32/signals.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=en#line-50)

  Source: [signals.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-110) · [apr_signal.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=en#line-82) · [LMX adapter: os.lm2:9681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-9681)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3353b4a9098d206f).

  <a id="reading-method-capi_3353b4a9098d206f"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`os.thread\signal_unblock`](../../docs/core_catalog/bindings/os.lm2#L8576)

  Enable the delivery of a particular signal

  **Result:** status

  **Call shape [`apr_signal_unblock`](../../docs/core_catalog/bindings/os.lm2#L8576):**

  ```lm2
  os.thread\apr\signal_unblock(input_signum)
  ```

  **C implementation — source variants:** [netware/signals.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fsignals.c&lang=en#line-78) · [unix/signals.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fsignals.c&lang=en#line-456) · [win32/signals.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fsignals.c&lang=en#line-64)

  Source: [apr_signal.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=en#line-96) · [LMX adapter: os.lm2:8562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8562) · [apr_signal.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_signal.h&lang=en#line-101) · [LMX adapter: os.lm2:8562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_78d2cfce5229a4ab).

  <a id="reading-method-capi_78d2cfce5229a4ab"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

### System resources

The number of logical processors can help you choose a worker count. When distributing data among workers, consider the cache line size and total physical memory as well. All three queries take no arguments.

- [`os.thread\cute_sync\cute_cacheline_size`](../../docs/core_catalog/bindings/typed/os.lm2#L136)

  Returns the size of a level-one cache line in bytes.

  **Call shape [`cute_cacheline_size`](../../docs/core_catalog/bindings/typed/os.lm2#L136):**

  ```lm2
  os.thread\cute_sync\cute_cacheline_size()
  ```

  <a id="worked-capi_093da2395376c214"></a>
  **LMX example · `cute_cacheline_size`**

  Place counters on separate cache lines. Find the fourth counter’s offset from the start of an aligned buffer.

  ```lm2
  int:
      lineBytes := os.thread\cute_sync\cute_cacheline_size()
      offset := lineBytes > 0 ? 3 * lineBytes : 0
  ```

  A 64-byte line yields an offset of 192 bytes. Zero signals that the cache line size was unavailable.

  **C implementation** [cute_sync.h:1121 (cute_cacheline_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1121) · [LMX adapter: os.lm2:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fos.lm2&lang=en#line-132)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_093da2395376c214).

  <a id="reading-method-capi_093da2395376c214"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_sync\cute_core_count`](../../docs/core_catalog/bindings/typed/os.lm2#L140)

  Returns the number of logical processors visible to the system.

  **Call shape [`cute_core_count`](../../docs/core_catalog/bindings/typed/os.lm2#L140):**

  ```lm2
  os.thread\cute_sync\cute_core_count()
  ```

  <a id="worked-capi_1e5cf3e629de3a08"></a>
  **LMX example · `cute_core_count`**

  Leave one logical processor for the user interface and use the rest for worker threads.

  ```lm2
  int:
      cores := os.thread\cute_sync\cute_core_count(), workers := cores > 1 ? cores - 1 : 1
  ```

  Eight processors give seven workers. If only one is available or the count is unknown, use one worker.

  **C implementation** [cute_sync.h:1116 (cute_core_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1116) · [LMX adapter: os.lm2:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fos.lm2&lang=en#line-132)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_1e5cf3e629de3a08).

  <a id="reading-method-capi_1e5cf3e629de3a08"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

- [`os.thread\cute_sync\cute_ram_size`](../../docs/core_catalog/bindings/typed/os.lm2#L144)

  Returns the system’s total physical memory in megabytes.

  **Call shape [`cute_ram_size`](../../docs/core_catalog/bindings/typed/os.lm2#L144):**

  ```lm2
  os.thread\cute_sync\cute_ram_size()
  ```

  <a id="worked-capi_60b26145a6d4b5f6"></a>
  **LMX example · `cute_ram_size`**

  Limit an image cache to one sixteenth of total physical memory.

  ```lm2
  int:
      memoryMB := os.thread\cute_sync\cute_ram_size()
      cacheMB := memoryMB > 0 ? memoryMB / 16 : 0
  ```

  A report of 8192 MB yields a 512 MB limit. The amount currently free may be smaller.

  **C implementation** [cute_sync.h:1133 (cute_ram_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1133) · [LMX adapter: os.lm2:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fos.lm2&lang=en#line-132)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#method-capi_60b26145a6d4b5f6).

  <a id="reading-method-capi_60b26145a6d4b5f6"></a>

  [Explore: How threads share work and coordinate access to data](../read.html?doc=html/reading/threads-locks.en.md&lang=en)

<a id="base-synchronized"></a>
## L2 structural synchronization

| Form | Action |
| --- | --- |
| `synchronized: lock code` | Execute a mutual-exclusion region and release the monitor on exit. |

[Synchronized](../../docs/spec/L2_spec_en.md#lowlevel-sync)

[All operator groups](../operators.en.md)
