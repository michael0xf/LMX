# systems:tinycthread — method reference

Pinned source version: `v1.1`. License: Zlib.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_29328a620c741055"></a>
## `cnd_broadcast`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@cnd_t` | A condition variable object. |

**LMX result type:** `int`.

```c
int cnd_broadcast ( cnd_t * cond )
```

Broadcast a condition variable. Unblocks all of the threads that are blocked on the given condition variable at the time of the call. If no threads are blocked on the condition variable at the time of the call, the function does nothing and return success.

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`cnd_broadcast`](../os.lm2#L13214):**

```lm2
os\thread\tinycthread\cnd_broadcast(input_cond)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-205)

Source: [tinycthread.h:271](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L271) · [tinycthread.h:279](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L279)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: cnd_broadcast](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L279)


<a id="method-capi_d840eefd9d5ec224"></a>
## `cnd_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@cnd_t` | A condition variable object. |

```c
void cnd_destroy ( cnd_t * cond )
```

Release any resources used by the given condition variable.

**Native result:** `void`.

**Call shape [`cnd_destroy`](../os.lm2#L13239):**

```lm2
os\thread\tinycthread\cnd_destroy(input_cond)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-163)

Source: [tinycthread.h:256](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L256) · [tinycthread.h:259](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L259)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: cnd_destroy](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L259)


<a id="method-capi_2276719ae21a476a"></a>
## `cnd_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@cnd_t` | A condition variable object. |

**LMX result type:** `int`.

```c
int cnd_init ( cnd_t * cond )
```

Create a condition variable object.

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`cnd_init`](../os.lm2#L13221):**

```lm2
os\thread\tinycthread\cnd_init(input_cond)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-134)

Source: [tinycthread.h:249](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L249) · [tinycthread.h:254](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L254)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: cnd_init](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L254)


<a id="method-capi_f98b5b27791c87b1"></a>
## `cnd_signal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@cnd_t` | A condition variable object. |

**LMX result type:** `int`.

```c
int cnd_signal ( cnd_t * cond )
```

Signal a condition variable. Unblocks one of the threads that are blocked on the given condition variable at the time of the call. If no threads are blocked on the condition variable at the time of the call, the function does nothing and return success.

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`cnd_signal`](../os.lm2#L13230):**

```lm2
os\thread\tinycthread\cnd_signal(input_cond)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-180)

Source: [tinycthread.h:261](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L261) · [tinycthread.h:269](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L269)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: cnd_signal](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L269)


<a id="method-capi_6cd86149e05ecfa6"></a>
## `cnd_timedwait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@cnd_t` | A condition variable object. |
| `mtx` | `@mtx_t` | A mutex object. |
| `ts` | `@const_struct_timespec` | Absolute UTC deadline expressed in seconds and nanoseconds for the timed wait. † |

**LMX result type:** `int`.

```c
int cnd_timedwait ( cnd_t * cond , mtx_t * mtx , const struct timespec * ts )
```

Wait for a condition variable to become signaled. The function atomically unlocks the given mutex and endeavors to block until the given condition variable is signaled by a call to cnd_signal or to cnd_broadcast, or until after the specified time. When the calling thread becomes unblocked it locks the mutex before it returns. thrd_error if the request could not be honored.

**Result:** `thrd_success` upon success, or `thrd_timeout` if the time
specified in the call was reached without acquiring the requested resource, or

**Call shape [`cnd_timedwait`](../os.lm2#L13064):**

```lm2
os\thread\tinycthread\cnd_timedwait(input_cond input_mtx input_ts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-288)

Source: [tinycthread.h:293](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L293) · [tinycthread.h:305](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L305)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: cnd_timedwait](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L305)


<a id="method-capi_7940997da910fc59"></a>
## `cnd_wait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@cnd_t` | A condition variable object. |
| `mtx` | `@mtx_t` | A mutex object. |

**LMX result type:** `int`.

```c
int cnd_wait ( cnd_t * cond , mtx_t * mtx )
```

Wait for a condition variable to become signaled. The function atomically unlocks the given mutex and endeavors to block until the given condition variable is signaled by a call to cnd_signal or to cnd_broadcast. When the calling thread becomes unblocked it locks the mutex before it returns.

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`cnd_wait`](../os.lm2#L13045):**

```lm2
os\thread\tinycthread\cnd_wait(input_cond input_mtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-279)

Source: [tinycthread.h:281](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L281) · [tinycthread.h:291](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L291)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: cnd_wait](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L291)


<a id="method-capi_119d50abe17cb7d6"></a>
## `mtx_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mtx` | `@mtx_t` | A mutex object. |

```c
void mtx_destroy ( mtx_t * mtx )
```

Release any resources used by the given mutex.

**Native result:** `void`.

**Call shape [`mtx_destroy`](../os.lm2#L13277):**

```lm2
os\thread\tinycthread\mtx_destroy(input_mtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-71)

Source: [tinycthread.h:202](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L202) · [tinycthread.h:205](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L205)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: mtx_destroy](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L205)


<a id="method-capi_c9ec46b33ddf0e4d"></a>
## `mtx_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mtx` | `@mtx_t` | A mutex object. |
| `type` | `int` | Bit-mask that must have one of the following six values: |

**LMX result type:** `int`.

```c
int mtx_init ( mtx_t * mtx , int type )
```

Create a mutex object. `mtx_plain` for a simple non-recursive mutex `mtx_timed` for a non-recursive mutex that supports timeout `mtx_try` for a non-recursive mutex that supports test and return `mtx_plain` | `mtx_recursive` (same as `mtx_plain`, but recursive) `mtx_timed` | `mtx_recursive` (same as `mtx_timed`, but recursive) `mtx_try` | `mtx_recursive` (same as `mtx_try`, but recursive)

Standard, good-to-have defines

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`mtx_init`](../os.lm2#L13096):**

```lm2
os\thread\tinycthread\mtx_init(input_mtx input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-50)

Source: [tinycthread.c:39](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.c#L39) · [tinycthread.h:188](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L188) · [tinycthread.h:200](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L200)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: mtx_init](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L200)


<a id="method-capi_f53e11efe3b3d51e"></a>
## `mtx_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mtx` | `@mtx_t` | A mutex object. |

**LMX result type:** `int`.

```c
int mtx_lock ( mtx_t * mtx )
```

Lock the given mutex. Blocks until the given mutex can be locked. If the mutex is non-recursive, and the calling thread already has a lock on the mutex, this call will block forever.

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`mtx_lock`](../os.lm2#L13252):**

```lm2
os\thread\tinycthread\mtx_lock(input_mtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-80)

Source: [tinycthread.h:207](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L207) · [tinycthread.h:215](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L215)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: mtx_lock](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L215)


<a id="method-capi_f2a12ebae9124e1f"></a>
## `mtx_timedlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mtx` | `@mtx_t` | Mutex to acquire before the specified absolute deadline. † |
| `ts` | `@const_struct_timespec` | Absolute UTC deadline expressed in seconds and nanoseconds for the timed wait. † |

**LMX result type:** `int`.

```c
int mtx_timedlock ( mtx_t * mtx , const struct timespec * ts )
```

NOT YET IMPLEMENTED.

**Native result:** `int`.

**Call shape [`mtx_timedlock`](../os.lm2#L13109):**

```lm2
os\thread\tinycthread\mtx_timedlock(input_mtx input_ts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-95)

Source: [tinycthread.h:217](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L217) · [tinycthread.h:219](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L219)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: mtx_timedlock](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L219)


<a id="method-capi_da17b18e1ba435d7"></a>
## `mtx_trylock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mtx` | `@mtx_t` | A mutex object. |

**LMX result type:** `int`.

```c
int mtx_trylock ( mtx_t * mtx )
```

Try to lock the given mutex. The specified mutex shall support either test and return or timeout. If the mutex is already locked, the function returns without blocking.

**Result:** `thrd_success` on success, or `thrd_busy` if the resource
requested is already in use, or `thrd_error` if the request could not be
honored.

**Call shape [`mtx_trylock`](../os.lm2#L13261):**

```lm2
os\thread\tinycthread\mtx_trylock(input_mtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-103)

Source: [tinycthread.h:221](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L221) · [tinycthread.h:229](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L229)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: mtx_trylock](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L229)


<a id="method-capi_c4e904628b6bb302"></a>
## `mtx_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mtx` | `@mtx_t` | A mutex object. |

**LMX result type:** `int`.

```c
int mtx_unlock ( mtx_t * mtx )
```

Unlock the given mutex.

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`mtx_unlock`](../os.lm2#L13268):**

```lm2
os\thread\tinycthread\mtx_unlock(input_mtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-118)

Source: [tinycthread.h:231](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L231) · [tinycthread.h:236](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L236)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: mtx_unlock](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L236)


<a id="method-capi_2c3107e411f68857"></a>
## `thrd_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thr` | `@thrd_t` | Identifier of the newly created thread. |
| `func` | `thrd_start_t` | A function pointer to the function that will be executed in the new thread. |
| `arg` | `@` | An argument to the thread function. |

**LMX result type:** `int`.

```c
int thrd_create ( thrd_t * thr , thrd_start_t func , void * arg )
```

Create a new thread.

**Result:** `thrd_success` on success, or `thrd_nomem` if no memory could
be allocated for the thread requested, or `thrd_error` if the request
could not be honored.

note: A thread’s identifier may be reused for a different thread once the
original thread has exited and either been detached or joined to another
thread.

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

**Call shape [`thrd_create`](../os.lm2#L13126):**

```lm2
os\thread\tinycthread\thrd_create(input_thr input_func input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-355)

Source: [tinycthread.h:324](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L324) · [tinycthread.h:336](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L336) · [hello.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinycthread/test/hello.c#L39)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_create](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L336)


<a id="method-capi_0fb1f069aa7ff255"></a>
## `thrd_current`

### Arguments

No arguments.

**LMX result type:** `thrd_t`.

```c
thrd_t thrd_current ( void )
```

Identify the calling thread.

**Result:** The identifier of the calling thread.

**Call shape [`thrd_current`](../os.lm2#L13191):**

```lm2
os\thread\tinycthread\thrd_current()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [tinycthread.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-387)

Source: [tinycthread.h:338](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L338) · [tinycthread.h:341](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L341)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_current](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L341)


<a id="method-capi_55d276627c6d821b"></a>
## `thrd_detach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thr` | `thrd_t` | Thread identifier whose resources are to be released automatically when it terminates. † |

**LMX result type:** `int`.

```c
int thrd_detach ( thrd_t thr )
```

NOT YET IMPLEMENTED.

**Native result:** `int`.

**Call shape [`thrd_detach`](../os.lm2#L13321):**

```lm2
os\thread\tinycthread\thrd_detach(input_thr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-396)

Source: [tinycthread.h:343](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L343) · [tinycthread.h:345](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L345)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_detach](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L345)


<a id="method-capi_dd46ba538bf8ad27"></a>
## `thrd_equal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thr0` | `thrd_t` | One of the two thread identifiers compared for referring to the same thread. † |
| `thr1` | `thrd_t` | One of the two thread identifiers compared for referring to the same thread. † |

**LMX result type:** `int`.

```c
int thrd_equal ( thrd_t thr0 , thrd_t thr1 )
```

Compare two thread identifiers. The function determines if two thread identifiers refer to the same thread.

**Result:** Zero if the two thread identifiers refer to different threads.
Otherwise a nonzero value is returned.

**Call shape [`thrd_equal`](../os.lm2#L13311):**

```lm2
os\thread\tinycthread\thrd_equal(input_thr0 input_thr1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-403)

Source: [tinycthread.h:347](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L347) · [tinycthread.h:352](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L352)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_equal](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L352)


<a id="method-capi_04aa9365a56af247"></a>
## `thrd_exit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | Result code of the calling thread. |

```c
void thrd_exit ( int res )
```

Terminate execution of the calling thread.

**Native result:** `void`.

**Call shape [`thrd_exit`](../os.lm2#L13029):**

```lm2
os\thread\tinycthread\thrd_exit(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-412)

Source: [tinycthread.h:354](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L354) · [tinycthread.h:357](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L357)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_exit](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L357)


<a id="method-capi_2f84f25e3140cbce"></a>
## `thrd_join`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thr` | `thrd_t` | The thread to join with. |
| `res` | `@int` | If this pointer is not NULL, the function will store the result code of the given thread in the integer pointed to by `res.` |

**LMX result type:** `int`.

```c
int thrd_join ( thrd_t thr , int * res )
```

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

**Call shape [`thrd_join`](../os.lm2#L13156):**

```lm2
os\thread\tinycthread\thrd_join(input_thr input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-426)

Source: [tinycthread.h:359](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L359) · [tinycthread.h:368](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L368) · [hello.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinycthread/test/hello.c#L42)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_join](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L368)


<a id="method-capi_eda223a0470adaa0"></a>
## `thrd_sleep`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `time_point` | `@const_struct_timespec` | A point in time at which the thread will resume (absolute time). |
| `remaining` | `@timespec` | If non-NULL, this parameter will hold the remaining time until time_point upon return. This will typically be zero, but if the thread was woken up by a signal that is not ignored before time_point was reached `remaining` will hold a positive time. |

**LMX result type:** `int`.

```c
int thrd_sleep ( const struct timespec * time_point , struct timespec * remaining )
```

Put the calling thread to sleep. Suspend execution of the calling thread.

**Result:** 0 (zero) on successful sleep, or -1 if an interrupt occurred.

**Call shape [`thrd_sleep`](../os.lm2#L13080):**

```lm2
os\thread\tinycthread\thrd_sleep(input_time_point input_remaining)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-459)

Source: [tinycthread.h:370](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L370) · [tinycthread.h:380](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L380)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_sleep](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L380)


<a id="method-capi_79b424762d76bcdc"></a>
## `thrd_yield`

### Arguments

No arguments.

```c
void thrd_yield ( void )
```

Yield execution to another thread. Permit other threads to run, even if the current thread would ordinarily continue to run.

**Native result:** `void`.

**Call shape [`thrd_yield`](../os.lm2#L13200):**

```lm2
os\thread\tinycthread\thrd_yield()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [tinycthread.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-506)

Source: [tinycthread.h:382](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L382) · [tinycthread.h:386](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L386)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: thrd_yield](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L386)


<a id="method-capi_f5f067a9a75ec3c2"></a>
## `tss_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `@tss_t` | The unique key identifier that will be set if the function is successful. |
| `dtor` | `tss_dtor_t` | Destructor function. This can be NULL. |

**LMX result type:** `int`.

```c
int tss_create ( tss_t * key , tss_dtor_t dtor )
```

Create a thread-specific storage.

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

note: The destructor function is not supported under Windows. If `dtor` is
not NULL when calling this function under Windows, the function will fail
and return `thrd_error`.

**Call shape [`tss_create`](../os.lm2#L13140):**

```lm2
os\thread\tinycthread\tss_create(input_key input_dtor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-515)

Source: [tinycthread.h:400](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L400) · [tinycthread.h:410](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L410)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: tss_create](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L410)


<a id="method-capi_3dc0631076aa5509"></a>
## `tss_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `tss_t` | The key that shall be deleted. |

```c
void tss_delete ( tss_t key )
```

Delete a thread-specific storage. The function releases any resources used by the given thread-specific storage.

**Native result:** `void`.

**Call shape [`tss_delete`](../os.lm2#L13362):**

```lm2
os\thread\tinycthread\tss_delete(input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-537)

Source: [tinycthread.h:412](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L412) · [tinycthread.h:417](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L417)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: tss_delete](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L417)


<a id="method-capi_93e89d85a219885b"></a>
## `tss_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `tss_t` | The thread-specific storage identifier. |

**LMX result type:** `@`.

```c
void * tss_get ( tss_t key )
```

Get the value for a thread-specific storage.

**Result:** The value for the current thread held in the given thread-specific
storage.

**Call shape [`tss_get`](../os.lm2#L13353):**

```lm2
os\thread\tinycthread\tss_get(input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-546)

Source: [tinycthread.h:419](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L419) · [tinycthread.h:424](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L424)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: tss_get](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L424)


<a id="method-capi_1647d13164c4813b"></a>
## `tss_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `tss_t` | The thread-specific storage identifier. |
| `val` | `@` | The value of the thread-specific storage to set for the current thread. |

**LMX result type:** `int`.

```c
int tss_set ( tss_t key , void * val )
```

Set the value for a thread-specific storage.

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`tss_set`](../os.lm2#L13170):**

```lm2
os\thread\tinycthread\tss_set(input_key input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tinycthread.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-555)

Source: [tinycthread.h:426](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L426) · [tinycthread.h:433](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L433)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [Repository: tinycthread: tss_set](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L433)
