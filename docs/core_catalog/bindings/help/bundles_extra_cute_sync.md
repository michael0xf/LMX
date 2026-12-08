# bundles_extra:cute_sync — method reference

Pinned source version: `1.02`. License: zlib (selected alternative; public-domain alternative also retained).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_3b197b4c8378747a"></a>
## `cute_atomic_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atomic` | `@cute_atomic_int_t` | Shared integer storage accessed atomically. † |
| `addend` | `int` | Signed increment added atomically to the shared integer. † |

**LMX result type:** `int`.

```c
int cute_atomic_add ( cute_atomic_int_t * atomic , int addend )
```

Atomics implementation. Use SDL3's implementation if available, otherwise WIN32 and GCC-like compilers are supported out-of-the-box.

**Native result:** `int`.

**Call shape [`cute_atomic_add`](../os.lm2#L10811):**

```lm2
os\thread\cute_sync\cute_atomic_add(input_atomic input_addend)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-399) · [cute_sync.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-436) · [cute_sync.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-482)

Source: [cute_sync.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L395) · [cute_sync.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L190)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9b0f17d04a998de7"></a>
## `cute_atomic_cas`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atomic` | `@cute_atomic_int_t` | Shared integer storage accessed atomically. † |
| `expected` | `int` | Expected old value that must match before the replacement is stored. † |
| `value` | `int` | Replacement value to store atomically. † |

**LMX result type:** `int`.

```c
int cute_atomic_cas ( cute_atomic_int_t * atomic , int expected , int value )
```

Atomically sets `atomic` to `value` if `expected` equals `atomic`. Returns 1 of the value was set, 0 otherwise.

**Native result:** `int`.

**Call shape [`cute_atomic_cas`](../os.lm2#L10838):**

```lm2
os\thread\cute_sync\cute_atomic_cas(input_atomic input_expected input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-414) · [cute_sync.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-451) · [cute_sync.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-504)

Source: [cute_sync.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L202) · [cute_sync.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L206)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1485a27592554898"></a>
## `cute_atomic_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atomic` | `@cute_atomic_int_t` | Shared integer storage accessed atomically. † |

**LMX result type:** `int`.

```c
int cute_atomic_get ( cute_atomic_int_t * atomic )
```

Atomically fetches the value at `atomic`.

**Native result:** `int`.

**Call shape [`cute_atomic_get`](../os.lm2#L10905):**

```lm2
os\thread\cute_sync\cute_atomic_get(input_atomic)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-409) · [cute_sync.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-446) · [cute_sync.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-499)

Source: [cute_sync.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L197) · [cute_sync.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L200)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9a15bfa1eda3f4fa"></a>
## `cute_atomic_ptr_cas`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atomic` | `@@` | Address of the shared pointer storage accessed atomically. † |
| `expected` | `@` | Expected old value that must match before the replacement is stored. † |
| `value` | `@` | Replacement value to store atomically. † |

**LMX result type:** `int`.

```c
int cute_atomic_ptr_cas ( void * * atomic , void * expected , void * value )
```

Atomically sets `atomic` to `value` if `expected` equals `atomic`. Returns 1 of the value was set, 0 otherwise.

**Native result:** `int`.

**Call shape [`cute_atomic_ptr_cas`](../os.lm2#L10894):**

```lm2
os\thread\cute_sync\cute_atomic_ptr_cas(input_atomic input_expected input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-429) · [cute_sync.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-468) · [cute_sync.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-526)

Source: [cute_sync.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L218) · [cute_sync.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L222)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0e1dd35e3e87f689"></a>
## `cute_atomic_ptr_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atomic` | `@@` | Address of the shared pointer storage accessed atomically. † |

**LMX result type:** `@`.

```c
void * cute_atomic_ptr_get ( void * * atomic )
```

Atomically fetches the value at `atomic`.

**Native result:** `void *`.

**Call shape [`cute_atomic_ptr_get`](../os.lm2#L11102):**

```lm2
os\thread\cute_sync\cute_atomic_ptr_get(input_atomic)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-424) · [cute_sync.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-463) · [cute_sync.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-521)

Source: [cute_sync.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L213) · [cute_sync.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L216)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0110f724f313e669"></a>
## `cute_atomic_ptr_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atomic` | `@@` | Address of the shared pointer storage accessed atomically. † |
| `value` | `@` | Replacement value to store atomically. † |

**LMX result type:** `@`.

```c
void * cute_atomic_ptr_set ( void * * atomic , void * value )
```

Atomically sets `value` at `atomic` and returns the old value at `atomic`.

**Native result:** `void *`.

**Call shape [`cute_atomic_ptr_set`](../os.lm2#L10879):**

```lm2
os\thread\cute_sync\cute_atomic_ptr_set(input_atomic input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-419) · [cute_sync.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-458) · [cute_sync.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-509)

Source: [cute_sync.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L208) · [cute_sync.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L211)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_fb5c01c55b8ba325"></a>
## `cute_atomic_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atomic` | `@cute_atomic_int_t` | Shared integer storage accessed atomically. † |
| `value` | `int` | Replacement value to store atomically. † |

**LMX result type:** `int`.

```c
int cute_atomic_set ( cute_atomic_int_t * atomic , int value )
```

Atomically sets `value` at `atomic` and returns the old value at `atomic`.

**Native result:** `int`.

**Call shape [`cute_atomic_set`](../os.lm2#L10823):**

```lm2
os\thread\cute_sync\cute_atomic_set(input_atomic input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-404) · [cute_sync.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-441) · [cute_sync.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-487)

Source: [cute_sync.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L192) · [cute_sync.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L195)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_093da2395376c214"></a>
## `cute_cacheline_size`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `int`.

```c
int cute_cacheline_size ( )
```

Returns the size of CPU's L1's cache line size in bytes.

**Native result:** `int`.

**Call form `cute_cacheline_size`:** C99 f() does not establish the argument contract

**Implementation in header — source variants:** [cute_sync.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-670) · [cute_sync.h:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-831) · [cute_sync.h:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1121)

Source: [cute_sync.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L177) · [cute_sync.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L180)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1e5cf3e629de3a08"></a>
## `cute_core_count`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `int`.

```c
int cute_core_count ( )
```

Returns the number of CPU cores on the machine. Can be affected my machine dependent technology, such as Intel's hyperthreading.

**Native result:** `int`.

**Call form `cute_core_count`:** C99 f() does not establish the argument contract

**Implementation in header — source variants:** [cute_sync.h:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-665) · [cute_sync.h:824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-824) · [cute_sync.h:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1116)

Source: [cute_sync.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L171) · [cute_sync.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L175)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4db5a852c15c5a59"></a>
## `cute_cv_create`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `cute_cv_t`.

```c
cute_cv_t cute_cv_create ( )
```

Constructs a condition variable, used to sleep or wake threads.

**Native result:** `cute_cv_t`.

**Call form `cute_cv_create`:** C99 f() does not establish the argument contract

**Implementation in header — source variants:** [cute_sync.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-567) · [cute_sync.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-713) · [cute_sync.h:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-896)

Source: [cute_sync.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L99) · [cute_sync.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L102)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_463fce82a5ff5123"></a>
## `cute_cv_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cv` | `@cute_cv_t` | Condition variable on which threads wait or are awakened when shared state changes. † |

```c
void cute_cv_destroy ( cute_cv_t * cv )
```

**Native result:** `void`.

**Call shape [`cute_cv_destroy`](../os.lm2#L10932):**

```lm2
os\thread\cute_sync\cute_cv_destroy(input_cv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-595) · [cute_sync.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-738) · [cute_sync.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-921)

Source: [cute_sync.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L121)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_56735de19e06366b"></a>
## `cute_cv_wait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cv` | `@cute_cv_t` | Condition variable on which threads wait or are awakened when shared state changes. † |
| `mutex` | `@cute_mutex_t` | Held mutex released while waiting and reacquired before the wait returns. † |

**LMX result type:** `int`.

```c
int cute_cv_wait ( cute_cv_t * cv , cute_mutex_t * mutex )
```

Places a thread to wait on the condition variable. Returns 1 on success, zero otherwise.

**Native result:** `int`.

**Call shape [`cute_cv_wait`](../os.lm2#L10851):**

```lm2
os\thread\cute_sync\cute_cv_wait(input_cv input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-588) · [cute_sync.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-733) · [cute_sync.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-916)

Source: [cute_sync.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L116) · [cute_sync.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L120)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_bb4c907529177bf3"></a>
## `cute_cv_wake_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cv` | `@cute_cv_t` | Condition variable on which threads wait or are awakened when shared state changes. † |

**LMX result type:** `int`.

```c
int cute_cv_wake_all ( cute_cv_t * cv )
```

Signals all sleeping threads to wake that are waiting on the condition variable. Returns 1 on success, zero otherwise.

**Native result:** `int`.

**Call shape [`cute_cv_wake_all`](../os.lm2#L10917):**

```lm2
os\thread\cute_sync\cute_cv_wake_all(input_cv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-574) · [cute_sync.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-721) · [cute_sync.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-904)

Source: [cute_sync.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L104) · [cute_sync.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L108)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8e73aebd5dcff0d1"></a>
## `cute_cv_wake_one`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cv` | `@cute_cv_t` | Condition variable on which threads wait or are awakened when shared state changes. † |

**LMX result type:** `int`.

```c
int cute_cv_wake_one ( cute_cv_t * cv )
```

Signals a single thread to wake that are waiting on the condition variable. Returns 1 on success, zero otherwise.

**Native result:** `int`.

**Call shape [`cute_cv_wake_one`](../os.lm2#L10924):**

```lm2
os\thread\cute_sync\cute_cv_wake_one(input_cv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-581) · [cute_sync.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-727) · [cute_sync.h:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-910)

Source: [cute_sync.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L110) · [cute_sync.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L114)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5f88c2dd009e6783"></a>
## `cute_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@cute_mutex_t` | Mutual-exclusion lock protecting access to shared state. † |

**LMX result type:** `int`.

```c
int cute_lock ( cute_mutex_t * mutex )
```

Returns 1 on success, zero otherwise.

**Native result:** `int`.

**Call shape [`cute_lock`](../os.lm2#L10943):**

```lm2
os\thread\cute_sync\cute_lock(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-542) · [cute_sync.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-690) · [cute_sync.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-874)

Source: [cute_sync.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L82) · [cute_sync.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L85)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_976e1f48c0ed3e12"></a>
## `cute_mutex_create`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `cute_mutex_t`.

```c
cute_mutex_t cute_mutex_create ( )
```

Creates an unlocked mutex.

**Native result:** `cute_mutex_t`.

**Call form `cute_mutex_create`:** C99 f() does not establish the argument contract

**Implementation in header — source variants:** [cute_sync.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-535) · [cute_sync.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-682) · [cute_sync.h:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-866)

Source: [cute_sync.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L77) · [cute_sync.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L80)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8d9fbf7bab4062b0"></a>
## `cute_mutex_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@cute_mutex_t` | Mutual-exclusion lock protecting access to shared state. † |

```c
void cute_mutex_destroy ( cute_mutex_t * mutex )
```

**Native result:** `void`.

**Call shape [`cute_mutex_destroy`](../os.lm2#L10963):**

```lm2
os\thread\cute_sync\cute_mutex_destroy(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-562) · [cute_sync.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-708) · [cute_sync.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-891)

Source: [cute_sync.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L97)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_60b26145a6d4b5f6"></a>
## `cute_ram_size`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `int`.

```c
int cute_ram_size ( )
```

Returns the size of the machine's RAM in megabytes.

**Native result:** `int`.

**Call form `cute_ram_size`:** C99 f() does not establish the argument contract

**Implementation in header — source variants:** [cute_sync.h:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-675) · [cute_sync.h:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-856) · [cute_sync.h:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1133)

Source: [cute_sync.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L182) · [cute_sync.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L185)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2f396e4c4b5f2d11"></a>
## `cute_read_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Reader-writer lock allowing concurrent readers or a single exclusive writer. † |

```c
void cute_read_lock ( cute_rw_lock_t * rw )
```

Locks for reading. Many simultaneous readers are allowed.

**Native result:** `void`.

**Call shape [`cute_read_lock`](../os.lm2#L10973):**

```lm2
os\thread\cute_sync\cute_read_lock(input_rw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sync.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1155)

Source: [cute_sync.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L239) · [cute_sync.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L242)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3e88166780ee8498"></a>
## `cute_read_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Reader-writer lock allowing concurrent readers or a single exclusive writer. † |

```c
void cute_read_unlock ( cute_rw_lock_t * rw )
```

Undoes a single call to `cute_read_lock`.

**Native result:** `void`.

**Call shape [`cute_read_unlock`](../os.lm2#L10979):**

```lm2
os\thread\cute_sync\cute_read_unlock(input_rw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sync.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1164)

Source: [cute_sync.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L244) · [cute_sync.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L247)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5c534ed27f6792c0"></a>
## `cute_rw_lock_create`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `cute_rw_lock_t`.

```c
cute_rw_lock_t cute_rw_lock_create ( )
```

Constructs an unlocked mutual exclusion read/write lock. The `rw` lock can safely sit on the stack.

**Native result:** `cute_rw_lock_t`.

**Call form `cute_rw_lock_create`:** C99 f() does not establish the argument contract

**Implementation in header:** [cute_sync.h:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1144)

Source: [cute_sync.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L233) · [cute_sync.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L237)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_47bd4ab7f5be3f30"></a>
## `cute_rw_lock_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Reader-writer lock allowing concurrent readers or a single exclusive writer. † |

```c
void cute_rw_lock_destroy ( cute_rw_lock_t * rw )
```

Destroys the internal semaphores, and mutex.

**Native result:** `void`.

**Call shape [`cute_rw_lock_destroy`](../os.lm2#L10985):**

```lm2
os\thread\cute_sync\cute_rw_lock_destroy(input_rw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sync.h:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1203)

Source: [cute_sync.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L262) · [cute_sync.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L265)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_152910621df72896"></a>
## `cute_semaphore_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `initial_count` | `int` | Initial number of available semaphore permits. † |

**LMX result type:** `cute_semaphore_t`.

```c
cute_semaphore_t cute_semaphore_create ( int initial_count )
```

Creates a semaphore with an initial internal value of `initial_count`. Returns NULL on failure.

**Native result:** `cute_semaphore_t`.

**Call shape [`cute_semaphore_create`](../os.lm2#L10769):**

```lm2
os\thread\cute_sync\cute_semaphore_create(input_initial_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-600) · [cute_sync.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-744) · [cute_sync.h:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-928) · [cute_sync.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-977)

Source: [cute_sync.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L123) · [cute_sync.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L127)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_68cf45f9d492a2f7"></a>
## `cute_semaphore_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Counting semaphore whose permits synchronize access or notify waiting threads. † |

```c
void cute_semaphore_destroy ( cute_semaphore_t * semaphore )
```

**Native result:** `void`.

**Call shape [`cute_semaphore_destroy`](../os.lm2#L11035):**

```lm2
os\thread\cute_sync\cute_semaphore_destroy(input_semaphore)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-633) · [cute_sync.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-787) · [cute_sync.h:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-959) · [cute_sync.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1043)

Source: [cute_sync.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L148)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2cbf2cb43b92c277"></a>
## `cute_semaphore_post`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Counting semaphore whose permits synchronize access or notify waiting threads. † |

**LMX result type:** `int`.

```c
int cute_semaphore_post ( cute_semaphore_t * semaphore )
```

Automically increments the semaphore's value and then wakes a sleeping thread. Returns 1 on success, zero otherwise.

**Native result:** `int`.

**Call shape [`cute_semaphore_post`](../os.lm2#L11009):**

```lm2
os\thread\cute_sync\cute_semaphore_post(input_semaphore)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-608) · [cute_sync.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-752) · [cute_sync.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-937) · [cute_sync.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-990)

Source: [cute_sync.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L129) · [cute_sync.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L133)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_324231e1dc372afe"></a>
## `cute_semaphore_try`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Counting semaphore whose permits synchronize access or notify waiting threads. † |

**LMX result type:** `int`.

```c
int cute_semaphore_try ( cute_semaphore_t * semaphore )
```

Non-blocking version of `cute_semaphore_wait`. Returns 1 on success, zero otherwise.

**Native result:** `int`.

**Call shape [`cute_semaphore_try`](../os.lm2#L11015):**

```lm2
os\thread\cute_sync\cute_semaphore_try(input_semaphore)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-615) · [cute_sync.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-772) · [cute_sync.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-942) · [cute_sync.h:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1002)

Source: [cute_sync.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L135) · [cute_sync.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L139)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_03970cc22bab7d03"></a>
## `cute_semaphore_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Counting semaphore whose permits synchronize access or notify waiting threads. † |

**LMX result type:** `int`.

```c
int cute_semaphore_value ( cute_semaphore_t * semaphore )
```

**Native result:** `int`.

**Call shape [`cute_semaphore_value`](../os.lm2#L11020):**

```lm2
os\thread\cute_sync\cute_semaphore_value(input_semaphore)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-628) · [cute_sync.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-782) · [cute_sync.h:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-952) · [cute_sync.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1033)

Source: [cute_sync.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L147)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f3cbf45c69d469f5"></a>
## `cute_semaphore_wait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Counting semaphore whose permits synchronize access or notify waiting threads. † |

**LMX result type:** `int`.

```c
int cute_semaphore_wait ( cute_semaphore_t * semaphore )
```

Suspends the calling thread's execution unless the semaphore's value is positive. Will decrement the value atomically afterwards. Returns 1 on success, zero otherwise.

**Native result:** `int`.

**Call shape [`cute_semaphore_wait`](../os.lm2#L11027):**

```lm2
os\thread\cute_sync\cute_semaphore_wait(input_semaphore)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-621) · [cute_sync.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-777) · [cute_sync.h:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-947) · [cute_sync.h:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1015)

Source: [cute_sync.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L141) · [cute_sync.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L146)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b69fbdd447c214db"></a>
## `cute_thread_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `cute_thread_fn` | Entry function executed by the new thread with the supplied user context. † |
| `name` | `const_char_ptr` | Diagnostic name assigned to the new thread where supported. † |
| `udata` | `@` | Application context passed to the thread entry function. † |

**LMX result type:** `@cute_thread_t`.

```c
cute_thread_t * cute_thread_create ( cute_thread_fn func , const char * name , void * udata )
```

**Native result:** `cute_thread_t *`.

**Call shape [`cute_thread_create`](../os.lm2#L10783):**

```lm2
os\thread\cute_sync\cute_thread_create(input_func input_name input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-638) · [cute_sync.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-792) · [cute_sync.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1074)

Source: [cute_sync.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L150)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d6b36eff8e33b8ad"></a>
## `cute_thread_detach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thread` | `@cute_thread_t` | Thread handle identifying the running or completed worker whose state is inspected or joined. † |

```c
void cute_thread_detach ( cute_thread_t * thread )
```

An optimization, meaning the thread will never have `cute_thread_wait` called on it. Useful for certain long-lived threads. It is invalid to call `cute_thread_wait` on a detached thread. It is invalid to call `cute_thread_wait` on a thread more than once. Please see this link for a longer description: https://wiki.libsdl.org/SDL3/SDL_DetachThread

**Native result:** `void`.

**Call shape [`cute_thread_detach`](../os.lm2#L11068):**

```lm2
os\thread\cute_sync\cute_thread_detach(input_thread)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-643) · [cute_sync.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-800) · [cute_sync.h:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1093)

Source: [cute_sync.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L152) · [cute_sync.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L159)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_600144cc7da8077f"></a>
## `cute_thread_get_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thread` | `@cute_thread_t` | Thread handle identifying the running or completed worker whose state is inspected or joined. † |

**LMX result type:** `cute_thread_id_t`.

```c
cute_thread_id_t cute_thread_get_id ( cute_thread_t * thread )
```

**Native result:** `cute_thread_id_t`.

**Call shape [`cute_thread_get_id`](../os.lm2#L11045):**

```lm2
os\thread\cute_sync\cute_thread_get_id(input_thread)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-648) · [cute_sync.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-805) · [cute_sync.h:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1098)

Source: [cute_sync.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L160)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9c76f3f12ee1686d"></a>
## `cute_thread_id`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `cute_thread_id_t`.

```c
cute_thread_id_t cute_thread_id ( )
```

**Native result:** `cute_thread_id_t`.

**Call form `cute_thread_id`:** C99 f() does not establish the argument contract

**Implementation in header — source variants:** [cute_sync.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-653) · [cute_sync.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-810) · [cute_sync.h:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1103)

Source: [cute_sync.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L161)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_def9e8b0c15c1ce1"></a>
## `cute_thread_wait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thread` | `@cute_thread_t` | Thread handle identifying the running or completed worker whose state is inspected or joined. † |

**LMX result type:** `int`.

```c
int cute_thread_wait ( cute_thread_t * thread )
```

Waits until the thread exits (unless it has already exited), and returns the thread's return code. Unless the thread was detached, this function must be used, otherwise it is considered a leak to leave an thread hanging around (even if it finished execution and returned).

**Native result:** `int`.

**Call shape [`cute_thread_wait`](../os.lm2#L11057):**

```lm2
os\thread\cute_sync\cute_thread_wait(input_thread)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-658) · [cute_sync.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-815) · [cute_sync.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1108)

Source: [cute_sync.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L163) · [cute_sync.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L169)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5309bdba957c9aad"></a>
## `cute_threadpool_add_task`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Worker pool holding queued tasks and the threads that execute them. † |
| `func` | `cute_threadpool_add_task_func_callback` | Work function invoked by a pool worker with the supplied task parameter. † |
| `param` | `@` | Application data passed to the queued task function when it runs. † |

```c
void cute_threadpool_add_task ( cute_threadpool_t * pool , void ( * func ) ( void * ) , void * param )
```

Atomically adds a single task to the internal task stack (FIFO order). The task is represented as a function pointer `func`, which does work. The `param` is passed to the `func` when the task is started.

**Native result:** `void`.

**Call shape [`cute_threadpool_add_task`](../os.lm2#L10866):**

```lm2
os\thread\cute_sync\cute_threadpool_add_task(input_pool input_func input_param)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sync.h:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1307)

Source: [cute_sync.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L281) · [cute_sync.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L286)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0f6eb245efb585b9"></a>
## `cute_threadpool_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thread_count` | `int` | Number of worker threads to create in the pool. † |
| `mem_ctx` | `@` | Application allocator context used for the pool's dynamic storage; null selects no custom context. † |

**LMX result type:** `@cute_threadpool_t`.

```c
cute_threadpool_t * cute_threadpool_create ( int thread_count , void * mem_ctx )
```

Constructs a threadpool containing `thread_count`, useful for implementing job/task systems. `mem_ctx` can be NULL, and is used for custom allocation purposes.

Returns NULL on error. Will return NULL if `CUTE_SYNC_CACHELINE_SIZE` is less than the actual
cache line size on a given machine. `CUTE_SYNC_CACHELINE_SIZE` defaults to 128 bytes, and can
be overidden by defining CUTE_SYNC_CACHELINE_SIZE before including cute_sync.h

Makes a modest attempt at memory aligning to avoid false sharing, as an optimization.

**Native result:** `cute_threadpool_t *`.

**Call shape [`cute_threadpool_create`](../os.lm2#L10797):**

```lm2
os\thread\cute_sync\cute_threadpool_create(input_thread_count input_mem_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sync.h:1285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1285)

Source: [cute_sync.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L269) · [cute_sync.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L279)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c826adbcc3ff62e6"></a>
## `cute_threadpool_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Worker pool holding queued tasks and the threads that execute them. † |

```c
void cute_threadpool_destroy ( cute_threadpool_t * pool )
```

Cleans up all resources created from `cute_threadpool_create`.

**Native result:** `void`.

**Call shape [`cute_threadpool_destroy`](../os.lm2#L11078):**

```lm2
os\thread\cute_sync\cute_threadpool_destroy(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sync.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1363)

Source: [cute_sync.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L299) · [cute_sync.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L302)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7ca1d6785cfa4b14"></a>
## `cute_threadpool_kick`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Worker pool holding queued tasks and the threads that execute them. † |

```c
void cute_threadpool_kick ( cute_threadpool_t * pool )
```

Wakes internal threads to perform tasks and immediately returns.

**Native result:** `void`.

**Call shape [`cute_threadpool_kick`](../os.lm2#L11084):**

```lm2
os\thread\cute_sync\cute_threadpool_kick(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sync.h:1348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1348)

Source: [cute_sync.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L294) · [cute_sync.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L297)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_892a8321564b6f4c"></a>
## `cute_threadpool_kick_and_wait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Worker pool holding queued tasks and the threads that execute them. † |

```c
void cute_threadpool_kick_and_wait ( cute_threadpool_t * pool )
```

Wakes internal threads to perform tasks, and waits for all tasks to complete before returning. The calling thread will help perform available tasks while waiting.

**Native result:** `void`.

**Call shape [`cute_threadpool_kick_and_wait`](../os.lm2#L11091):**

```lm2
os\thread\cute_sync\cute_threadpool_kick_and_wait(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sync.h:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1328)

Source: [cute_sync.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L288) · [cute_sync.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L292)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_54d4465b6ed2b8a7"></a>
## `cute_trylock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@cute_mutex_t` | Mutual-exclusion lock protecting access to shared state. † |

**LMX result type:** `int`.

```c
int cute_trylock ( cute_mutex_t * mutex )
```

Attempts to lock the mutex without blocking. Returns one if lock was acquired, otherwise returns zero.

**Native result:** `int`.

**Call shape [`cute_trylock`](../os.lm2#L10949):**

```lm2
os\thread\cute_sync\cute_trylock(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-556) · [cute_sync.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-702) · [cute_sync.h:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-886)

Source: [cute_sync.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L92) · [cute_sync.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L96)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8a6f831c599e07f8"></a>
## `cute_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@cute_mutex_t` | Mutual-exclusion lock protecting access to shared state. † |

**LMX result type:** `int`.

```c
int cute_unlock ( cute_mutex_t * mutex )
```

Returns 1 on success, zero otherwise.

**Native result:** `int`.

**Call shape [`cute_unlock`](../os.lm2#L10955):**

```lm2
os\thread\cute_sync\cute_unlock(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [cute_sync.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-549) · [cute_sync.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-696) · [cute_sync.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-880)

Source: [cute_sync.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L87) · [cute_sync.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L90)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_daaa4b874469aac3"></a>
## `cute_write_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Reader-writer lock allowing concurrent readers or a single exclusive writer. † |

```c
void cute_write_lock ( cute_rw_lock_t * rw )
```

Locks for writing. When locked for writing, only one writer can be present, and no readers.

Will wait for active readers to call `cute_read_unlock`, or for active writers to call
`cute_write_unlock`.

**Native result:** `void`.

**Call shape [`cute_write_lock`](../os.lm2#L10991):**

```lm2
os\thread\cute_sync\cute_write_lock(input_rw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sync.h:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1175)

Source: [cute_sync.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L249) · [cute_sync.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L255)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_99ea10d80d5e2f0a"></a>
## `cute_write_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Reader-writer lock allowing concurrent readers or a single exclusive writer. † |

```c
void cute_write_unlock ( cute_rw_lock_t * rw )
```

Undoes a single call to `cute_write_lock`.

**Native result:** `void`.

**Call shape [`cute_write_unlock`](../os.lm2#L10997):**

```lm2
os\thread\cute_sync\cute_write_unlock(input_rw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sync.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1189)

Source: [cute_sync.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L257) · [cute_sync.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L260)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)
