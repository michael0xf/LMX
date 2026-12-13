# systems:tinycthread — method reference

Pinned source version: `v1.1`. License: Zlib.

<a id="example"></a>
## LMX example · `thrd_equal`

Compare the identities of a running owner thread and its worker using TinyCThread’s dedicated operation.

```lm2
SameThread:
    os\thread\tinycthread\thrd_t: owner
    os\thread\tinycthread\thrd_t: worker
    return: int
    run:
        return: os\thread\tinycthread\thrd_equal(owner worker)
```

Result 0 indicates distinct threads, regardless of the representation of their identifiers.

[`thrd_equal`](#method-capi_dd46ba538bf8ad27)

## Practical examples

- [Keep context in a thread-local slot](#scenario-more_systems_thread_local_slot)

## Function examples

[`thrd_sleep`](#worked-capi_eda223a0470adaa0)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_29328a620c741055"></a>
## `cnd_broadcast`

Broadcast a condition variable. Unblocks all of the threads that are blocked on the given condition variable at the time of the call. If no threads are blocked on the condition variable at the time of the call, the function does nothing and return success.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@cnd_t` | A condition variable object. |

**LMX result type:** `int`.

```c
int cnd_broadcast ( cnd_t * cond )
```

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`cnd_broadcast`](../os.lm2#L13649):**

```lm2
os\thread\tinycthread\cnd_broadcast(input_cond)
```

**C implementation:** [tinycthread.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-205)

Source: [tinycthread.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-271) · [LMX adapter: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13640) · [tinycthread.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-279) · [LMX adapter: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13640)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:279 (tinycthread: cnd_broadcast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-279) · [LMX adapter: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13640)


<a id="method-capi_d840eefd9d5ec224"></a>
## `cnd_destroy`

Release any resources used by the given condition variable.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@cnd_t` | A condition variable object. |

```c
void cnd_destroy ( cnd_t * cond )
```

**Native result:** `void`.

**Call shape [`cnd_destroy`](../os.lm2#L13674):**

```lm2
os\thread\tinycthread\cnd_destroy(input_cond)
```

**C implementation:** [tinycthread.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-163)

Source: [tinycthread.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-256) · [LMX adapter: os.lm2:13669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13669) · [tinycthread.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-259) · [LMX adapter: os.lm2:13669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13669)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:259 (tinycthread: cnd_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-259) · [LMX adapter: os.lm2:13669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13669)


<a id="method-capi_2276719ae21a476a"></a>
## `cnd_init`

Create a condition variable object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@cnd_t` | A condition variable object. |

**LMX result type:** `int`.

```c
int cnd_init ( cnd_t * cond )
```

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`cnd_init`](../os.lm2#L13656):**

```lm2
os\thread\tinycthread\cnd_init(input_cond)
```

**C implementation:** [tinycthread.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-134)

Source: [tinycthread.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-249) · [LMX adapter: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13640) · [tinycthread.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-254) · [LMX adapter: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13640)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:254 (tinycthread: cnd_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-254) · [LMX adapter: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13640)


<a id="method-capi_f98b5b27791c87b1"></a>
## `cnd_signal`

Signal a condition variable. Unblocks one of the threads that are blocked on the given condition variable at the time of the call. If no threads are blocked on the condition variable at the time of the call, the function does nothing and return success.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@cnd_t` | A condition variable object. |

**LMX result type:** `int`.

```c
int cnd_signal ( cnd_t * cond )
```

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`cnd_signal`](../os.lm2#L13665):**

```lm2
os\thread\tinycthread\cnd_signal(input_cond)
```

**C implementation:** [tinycthread.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-180)

Source: [tinycthread.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-261) · [LMX adapter: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13640) · [tinycthread.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-269) · [LMX adapter: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13640)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:269 (tinycthread: cnd_signal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-269) · [LMX adapter: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13640)


<a id="method-capi_6cd86149e05ecfa6"></a>
## `cnd_timedwait`

Wait for a condition variable to become signaled. The function atomically unlocks the given mutex and endeavors to block until the given condition variable is signaled by a call to cnd_signal or to cnd_broadcast, or until after the specified time. When the calling thread becomes unblocked it locks the mutex before it returns. thrd_error if the request could not be honored.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@cnd_t` | A condition variable object. |
| `mtx` | `@mtx_t` | A mutex object. |
| `ts` | `const: @timespec` | Absolute UTC deadline expressed in seconds and nanoseconds for the timed wait. † |

**LMX result type:** `int`.

```c
int cnd_timedwait ( cnd_t * cond , mtx_t * mtx , const struct timespec * ts )
```

**Result:** `thrd_success` upon success, or `thrd_timeout` if the time
specified in the call was reached without acquiring the requested resource, or

**Call shape [`cnd_timedwait`](../os.lm2#L13497):**

```lm2
os\thread\tinycthread\cnd_timedwait(input_cond input_mtx input_ts)
```

**C implementation:** [tinycthread.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-288)

Source: [tinycthread.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-293) · [LMX adapter: os.lm2:13483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13483) · [tinycthread.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-305) · [LMX adapter: os.lm2:13483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13483)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:305 (tinycthread: cnd_timedwait)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-305) · [LMX adapter: os.lm2:13483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13483)


<a id="method-capi_7940997da910fc59"></a>
## `cnd_wait`

Wait for a condition variable to become signaled. The function atomically unlocks the given mutex and endeavors to block until the given condition variable is signaled by a call to cnd_signal or to cnd_broadcast. When the calling thread becomes unblocked it locks the mutex before it returns.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@cnd_t` | A condition variable object. |
| `mtx` | `@mtx_t` | A mutex object. |

**LMX result type:** `int`.

```c
int cnd_wait ( cnd_t * cond , mtx_t * mtx )
```

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`cnd_wait`](../os.lm2#L13478):**

```lm2
os\thread\tinycthread\cnd_wait(input_cond input_mtx)
```

**C implementation:** [tinycthread.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-279)

Source: [tinycthread.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-281) · [LMX adapter: os.lm2:13467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13467) · [tinycthread.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-291) · [LMX adapter: os.lm2:13467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13467)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:291 (tinycthread: cnd_wait)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-291) · [LMX adapter: os.lm2:13467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13467)


<a id="method-capi_119d50abe17cb7d6"></a>
## `mtx_destroy`

Release any resources used by the given mutex.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mtx` | `@mtx_t` | A mutex object. |

```c
void mtx_destroy ( mtx_t * mtx )
```

**Native result:** `void`.

**Call shape [`mtx_destroy`](../os.lm2#L13712):**

```lm2
os\thread\tinycthread\mtx_destroy(input_mtx)
```

**C implementation:** [tinycthread.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-71)

Source: [tinycthread.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-202) · [LMX adapter: os.lm2:13707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13707) · [tinycthread.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-205) · [LMX adapter: os.lm2:13707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13707)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:205 (tinycthread: mtx_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-205) · [LMX adapter: os.lm2:13707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13707)


<a id="method-capi_c9ec46b33ddf0e4d"></a>
## `mtx_init`

Create a mutex object. `mtx_plain` for a simple non-recursive mutex `mtx_timed` for a non-recursive mutex that supports timeout `mtx_try` for a non-recursive mutex that supports test and return `mtx_plain` | `mtx_recursive` (same as `mtx_plain`, but recursive) `mtx_timed` | `mtx_recursive` (same as `mtx_timed`, but recursive) `mtx_try` | `mtx_recursive` (same as `mtx_try`, but recursive)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mtx` | `@mtx_t` | A mutex object. |
| `type` | `int` | Bit-mask that must have one of the following six values: |

**LMX result type:** `int`.

```c
int mtx_init ( mtx_t * mtx , int type )
```

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`mtx_init`](../os.lm2#L13529):**

```lm2
os\thread\tinycthread\mtx_init(input_mtx input_type)
```

<details>
<summary>Details from the library documentation</summary>

Standard, good-to-have defines

</details>

**C implementation:** [tinycthread.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-50)

Source: [tinycthread.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-39) · [tinycthread.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-188) · [LMX adapter: os.lm2:13518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13518) · [tinycthread.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-200) · [LMX adapter: os.lm2:13518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13518)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:200 (tinycthread: mtx_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-200) · [LMX adapter: os.lm2:13518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13518)


<a id="method-capi_f53e11efe3b3d51e"></a>
## `mtx_lock`

Lock the given mutex. Blocks until the given mutex can be locked. If the mutex is non-recursive, and the calling thread already has a lock on the mutex, this call will block forever.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mtx` | `@mtx_t` | A mutex object. |

**LMX result type:** `int`.

```c
int mtx_lock ( mtx_t * mtx )
```

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`mtx_lock`](../os.lm2#L13687):**

```lm2
os\thread\tinycthread\mtx_lock(input_mtx)
```

**C implementation:** [tinycthread.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-80)

Source: [tinycthread.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-207) · [LMX adapter: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13679) · [tinycthread.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-215) · [LMX adapter: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13679)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:215 (tinycthread: mtx_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-215) · [LMX adapter: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13679)


<a id="method-capi_f2a12ebae9124e1f"></a>
## `mtx_timedlock`

NOT YET IMPLEMENTED.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mtx` | `@mtx_t` | Mutex to acquire before the specified absolute deadline. † |
| `ts` | `const: @timespec` | Absolute UTC deadline expressed in seconds and nanoseconds for the timed wait. † |

**LMX result type:** `int`.

```c
int mtx_timedlock ( mtx_t * mtx , const struct timespec * ts )
```

**Native result:** `int`.

**Call shape [`mtx_timedlock`](../os.lm2#L13542):**

```lm2
os\thread\tinycthread\mtx_timedlock(input_mtx input_ts)
```

**C implementation:** [tinycthread.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-95)

Source: [tinycthread.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-217) · [LMX adapter: os.lm2:13534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13534) · [tinycthread.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-219) · [LMX adapter: os.lm2:13534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13534)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:219 (tinycthread: mtx_timedlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-219) · [LMX adapter: os.lm2:13534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13534)


<a id="method-capi_da17b18e1ba435d7"></a>
## `mtx_trylock`

Try to lock the given mutex. The specified mutex shall support either test and return or timeout. If the mutex is already locked, the function returns without blocking.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mtx` | `@mtx_t` | A mutex object. |

**LMX result type:** `int`.

```c
int mtx_trylock ( mtx_t * mtx )
```

**Result:** `thrd_success` on success, or `thrd_busy` if the resource
requested is already in use, or `thrd_error` if the request could not be
honored.

**Call shape [`mtx_trylock`](../os.lm2#L13696):**

```lm2
os\thread\tinycthread\mtx_trylock(input_mtx)
```

**C implementation:** [tinycthread.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-103)

Source: [tinycthread.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-221) · [LMX adapter: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13679) · [tinycthread.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-229) · [LMX adapter: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13679)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:229 (tinycthread: mtx_trylock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-229) · [LMX adapter: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13679)


<a id="method-capi_c4e904628b6bb302"></a>
## `mtx_unlock`

Unlock the given mutex.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mtx` | `@mtx_t` | A mutex object. |

**LMX result type:** `int`.

```c
int mtx_unlock ( mtx_t * mtx )
```

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`mtx_unlock`](../os.lm2#L13703):**

```lm2
os\thread\tinycthread\mtx_unlock(input_mtx)
```

**C implementation:** [tinycthread.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-118)

Source: [tinycthread.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-231) · [LMX adapter: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13679) · [tinycthread.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-236) · [LMX adapter: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13679)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:236 (tinycthread: mtx_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-236) · [LMX adapter: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13679)


<a id="method-capi_2c3107e411f68857"></a>
## `thrd_create`

Create a new thread.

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

**Call shape [`thrd_create`](../os.lm2#L13559):**

```lm2
os\thread\tinycthread\thrd_create(input_thr input_func input_arg)
```

<details>
<summary>Details from the library documentation</summary>

note: A thread’s identifier may be reused for a different thread once the
original thread has exited and either been detached or joined to another
thread.

</details>

**C implementation:** [tinycthread.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-355)

Source: [tinycthread.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-324) · [LMX adapter: os.lm2:13547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13547) · [tinycthread.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-336) · [LMX adapter: os.lm2:13547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13547) · [hello.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinycthread%2Ftest%2Fhello.c&lang=en#line-39)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:336 (tinycthread: thrd_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-336) · [LMX adapter: os.lm2:13547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13547)


<a id="method-capi_0fb1f069aa7ff255"></a>
## `thrd_current`

Identify the calling thread.

### Arguments

No arguments.

**LMX result type:** `thrd_t`.

```c
thrd_t thrd_current ( void )
```

**Result:** The identifier of the calling thread.

**Call shape [`thrd_current`](../os.lm2#L13626):**

```lm2
os\thread\tinycthread\thrd_current()
```

**C implementation:** [tinycthread.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-387)

Source: [tinycthread.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-338) · [LMX adapter: os.lm2:13619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13619) · [tinycthread.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-341) · [LMX adapter: os.lm2:13619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13619)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:341 (tinycthread: thrd_current)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-341) · [LMX adapter: os.lm2:13619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13619)


<a id="method-capi_55d276627c6d821b"></a>
## `thrd_detach`

NOT YET IMPLEMENTED.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thr` | `thrd_t` | Thread identifier whose resources are to be released automatically when it terminates. † |

**LMX result type:** `int`.

```c
int thrd_detach ( thrd_t thr )
```

**Native result:** `int`.

**Call shape [`thrd_detach`](../os.lm2#L13759):**

```lm2
os\thread\tinycthread\thrd_detach(input_thr)
```

**C implementation:** [tinycthread.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-396)

Source: [tinycthread.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-343) · [LMX adapter: os.lm2:13753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13753) · [tinycthread.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-345) · [LMX adapter: os.lm2:13753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13753)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:345 (tinycthread: thrd_detach)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-345) · [LMX adapter: os.lm2:13753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13753)


<a id="method-capi_dd46ba538bf8ad27"></a>
## `thrd_equal`

Compare two thread identifiers. The function determines if two thread identifiers refer to the same thread.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thr0` | `thrd_t` | One of the two thread identifiers compared for referring to the same thread. † |
| `thr1` | `thrd_t` | One of the two thread identifiers compared for referring to the same thread. † |

**LMX result type:** `int`.

```c
int thrd_equal ( thrd_t thr0 , thrd_t thr1 )
```

**Result:** Zero if the two thread identifiers refer to different threads.
Otherwise a nonzero value is returned.

**Call shape [`thrd_equal`](../os.lm2#L13749):**

```lm2
os\thread\tinycthread\thrd_equal(input_thr0 input_thr1)
```

**C implementation:** [tinycthread.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-403)

Source: [tinycthread.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-347) · [LMX adapter: os.lm2:13741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13741) · [tinycthread.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-352) · [LMX adapter: os.lm2:13741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13741)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:352 (tinycthread: thrd_equal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-352) · [LMX adapter: os.lm2:13741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13741)


<a id="method-capi_04aa9365a56af247"></a>
## `thrd_exit`

Terminate execution of the calling thread.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | Result code of the calling thread. |

```c
void thrd_exit ( int res )
```

**Native result:** `void`.

**Call shape [`thrd_exit`](../os.lm2#L13462):**

```lm2
os\thread\tinycthread\thrd_exit(input_res)
```

**C implementation:** [tinycthread.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-412)

Source: [tinycthread.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-354) · [LMX adapter: os.lm2:13457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13457) · [tinycthread.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-357) · [LMX adapter: os.lm2:13457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13457)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:357 (tinycthread: thrd_exit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-357) · [LMX adapter: os.lm2:13457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13457)


<a id="method-capi_2f84f25e3140cbce"></a>
## `thrd_join`

Wait for a thread to terminate. The function joins the given thread with the current thread by blocking until the other thread has terminated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thr` | `thrd_t` | The thread to join with. |
| `res` | `@int` | If this pointer is not NULL, the function will store the result code of the given thread in the integer pointed to by `res.` |

**LMX result type:** `int`.

```c
int thrd_join ( thrd_t thr , int * res )
```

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

**Call shape [`thrd_join`](../os.lm2#L13589):**

```lm2
os\thread\tinycthread\thrd_join(input_thr input_res)
```

**C implementation:** [tinycthread.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-426)

Source: [tinycthread.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-359) · [LMX adapter: os.lm2:13578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13578) · [tinycthread.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-368) · [LMX adapter: os.lm2:13578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13578) · [hello.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinycthread%2Ftest%2Fhello.c&lang=en#line-42)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:368 (tinycthread: thrd_join)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-368) · [LMX adapter: os.lm2:13578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13578)


<a id="method-capi_eda223a0470adaa0"></a>
## `thrd_sleep`

Put the calling thread to sleep. Suspend execution of the calling thread.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `time_point` | `const: @timespec` | A point in time at which the thread will resume (absolute time). |
| `remaining` | `@timespec` | If non-NULL, this parameter will hold the remaining time until time_point upon return. This will typically be zero, but if the thread was woken up by a signal that is not ignored before time_point was reached `remaining` will hold a positive time. |

**LMX result type:** `int`.

```c
int thrd_sleep ( const struct timespec * time_point , struct timespec * remaining )
```

**Result:** 0 (zero) on successful sleep, or -1 if an interrupt occurred.

**Call shape [`thrd_sleep`](../os.lm2#L13513):**

```lm2
os\thread\tinycthread\thrd_sleep(input_time_point input_remaining)
```

<a id="worked-capi_eda223a0470adaa0"></a>
**LMX example · `thrd_sleep`**

Compare the result of `thrd_sleep` with a reference value `expected` of the same type.

```lm2
int:
    observed := os\thread\tinycthread\thrd_sleep(time_point remaining)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [tinycthread.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-459)

Source: [tinycthread.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-370) · [LMX adapter: os.lm2:13502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13502) · [tinycthread.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-380) · [LMX adapter: os.lm2:13502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13502)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:380 (tinycthread: thrd_sleep)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-380) · [LMX adapter: os.lm2:13502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13502)


<a id="method-capi_79b424762d76bcdc"></a>
## `thrd_yield`

Yield execution to another thread. Permit other threads to run, even if the current thread would ordinarily continue to run.

### Arguments

No arguments.

```c
void thrd_yield ( void )
```

**Native result:** `void`.

**Call shape [`thrd_yield`](../os.lm2#L13635):**

```lm2
os\thread\tinycthread\thrd_yield()
```

**C implementation:** [tinycthread.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-506)

Source: [tinycthread.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-382) · [LMX adapter: os.lm2:13629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13629) · [tinycthread.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-386) · [LMX adapter: os.lm2:13629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13629)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:386 (tinycthread: thrd_yield)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-386) · [LMX adapter: os.lm2:13629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13629)


<a id="method-capi_f5f067a9a75ec3c2"></a>
## `tss_create`

Create a thread-specific storage.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `@tss_t` | The unique key identifier that will be set if the function is successful. |
| `dtor` | `tss_dtor_t` | Destructor function. This can be NULL. |

**LMX result type:** `int`.

```c
int tss_create ( tss_t * key , tss_dtor_t dtor )
```

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`tss_create`](../os.lm2#L13573):**

```lm2
os\thread\tinycthread\tss_create(input_key input_dtor)
```

<details>
<summary>Details from the library documentation</summary>

note: The destructor function is not supported under Windows. If `dtor` is
not NULL when calling this function under Windows, the function will fail
and return `thrd_error`.

</details>

**C implementation:** [tinycthread.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-515)

Source: [tinycthread.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-400) · [LMX adapter: os.lm2:13564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13564) · [tinycthread.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-410) · [LMX adapter: os.lm2:13564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13564)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:410 (tinycthread: tss_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-410) · [LMX adapter: os.lm2:13564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13564)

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
        os\thread\tinycthread\tss_t: key
        int: counter := 42
        Standard\assert(os\thread\tinycthread\tss_create(@key 0) = TinycthreadNative\thrd_success())
        Standard\assert(os\thread\tinycthread\tss_get(key) = 0)
        Standard\assert(os\thread\tinycthread\tss_set(key @counter) = TinycthreadNative\thrd_success())
        @int: saved := os\thread\tinycthread\tss_get(key)
        Standard\assert(saved = @counter && saved[0] = 42)
        Standard\assert(os\thread\tinycthread\tss_set(key 0) = TinycthreadNative\thrd_success())
        Standard\assert(os\thread\tinycthread\tss_get(key) = 0)
        os\thread\tinycthread\tss_delete(key)
        Standard\puts("thread-local slot: 42, then empty")
        return: 0
```

Reading the slot returns the same address and the value 42. Clearing it leaves an empty slot; deleting the key does not free the counter.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_thread_local_slot.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_thread_local_slot.lm3&lang=en&ref=main#line-1)


<a id="method-capi_3dc0631076aa5509"></a>
## `tss_delete`

Delete a thread-specific storage. The function releases any resources used by the given thread-specific storage.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `tss_t` | The key that shall be deleted. |

```c
void tss_delete ( tss_t key )
```

**Native result:** `void`.

**Call shape [`tss_delete`](../os.lm2#L13804):**

```lm2
os\thread\tinycthread\tss_delete(input_key)
```

**C implementation:** [tinycthread.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-537)

Source: [tinycthread.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-412) · [LMX adapter: os.lm2:13799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13799) · [tinycthread.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-417) · [LMX adapter: os.lm2:13799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13799)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:417 (tinycthread: tss_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-417) · [LMX adapter: os.lm2:13799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13799)


<a id="method-capi_93e89d85a219885b"></a>
## `tss_get`

Get the value for a thread-specific storage.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `tss_t` | The thread-specific storage identifier. |

**LMX result type:** `@`.

```c
void * tss_get ( tss_t key )
```

**Result:** The value for the current thread held in the given thread-specific
storage.

**Call shape [`tss_get`](../os.lm2#L13795):**

```lm2
os\thread\tinycthread\tss_get(input_key)
```

**C implementation:** [tinycthread.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-546)

Source: [tinycthread.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-419) · [LMX adapter: os.lm2:13788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13788) · [tinycthread.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-424) · [LMX adapter: os.lm2:13788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13788)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:424 (tinycthread: tss_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-424) · [LMX adapter: os.lm2:13788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13788)


<a id="method-capi_1647d13164c4813b"></a>
## `tss_set`

Set the value for a thread-specific storage.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `tss_t` | The thread-specific storage identifier. |
| `val` | `@` | The value of the thread-specific storage to set for the current thread. |

**LMX result type:** `int`.

```c
int tss_set ( tss_t key , void * val )
```

**Result:** `thrd_success` on success, or `thrd_error` if the request could
not be honored.

**Call shape [`tss_set`](../os.lm2#L13603):**

```lm2
os\thread\tinycthread\tss_set(input_key input_val)
```

**C implementation:** [tinycthread.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=en#line-555)

Source: [tinycthread.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-426) · [LMX adapter: os.lm2:13594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13594) · [tinycthread.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-433) · [LMX adapter: os.lm2:13594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13594)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: C11 (C standard revision)](https://en.wikipedia.org/wiki/C11_%28C_standard_revision%29) · [C source: tinycthread.h:433 (tinycthread: tss_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=en#line-433) · [LMX adapter: os.lm2:13594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13594)
