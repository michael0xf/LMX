# bundles_extra:cute_sync — method reference

Pinned source version: `1.02`. License: zlib (selected alternative; public-domain alternative also retained).

<a id="example"></a>
## LMX example · `cute_atomic_get`

An atomic counter tracks how many of 50 jobs have finished. Suppose `cute_atomic_set` stored 42.

```lm2
JobsLeft:
    @os\thread\cute_sync\cute_atomic_int_t: completed
    return: int
    run:
        int: finished := os\thread\cute_sync\cute_atomic_get(completed)
        return: 50 - finished
```

Eight jobs remain at the time of the read. Another thread may change the count before the next read.

[`cute_atomic_get`](#method-capi_1485a27592554898)

## Practical examples

- [Track available slots with a semaphore](#scenario-more_systems_cute_semaphore)

## Function examples

[`cute_cacheline_size`](#worked-capi_093da2395376c214) · [`cute_core_count`](#worked-capi_1e5cf3e629de3a08) · [`cute_ram_size`](#worked-capi_60b26145a6d4b5f6)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_3b197b4c8378747a"></a>
## `cute_atomic_add`

Atomics implementation. Use SDL3's implementation if available, otherwise WIN32 and GCC-like compilers are supported out-of-the-box.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atomic` | `@cute_atomic_int_t` | Shared integer storage accessed atomically. † |
| `addend` | `int` | Signed increment added atomically to the shared integer. † |

**LMX result type:** `int`.

```c
int cute_atomic_add ( cute_atomic_int_t * atomic , int addend )
```

**Native result:** `int`.

**Call shape [`cute_atomic_add`](../os.lm2#L11170):**

```lm2
os\thread\cute_sync\cute_atomic_add(input_atomic input_addend)
```

**Implementation in header — source variants:** [cute_sync.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-399) · [LMX adapter: os.lm2:11161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11161) · [cute_sync.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-436) · [LMX adapter: os.lm2:11161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11161) · [cute_sync.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-482) · [LMX adapter: os.lm2:11161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11161)

Source: [cute_sync.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-395) · [LMX adapter: os.lm2:11161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11161) · [cute_sync.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-190) · [LMX adapter: os.lm2:11161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11161)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9b0f17d04a998de7"></a>
## `cute_atomic_cas`

Atomically sets `atomic` to `value` if `expected` equals `atomic`. Returns 1 of the value was set, 0 otherwise.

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

**Native result:** `int`.

**Call shape [`cute_atomic_cas`](../os.lm2#L11196):**

```lm2
os\thread\cute_sync\cute_atomic_cas(input_atomic input_expected input_value)
```

**Implementation in header — source variants:** [cute_sync.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-414) · [LMX adapter: os.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11187) · [cute_sync.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-451) · [LMX adapter: os.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11187) · [cute_sync.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-504) · [LMX adapter: os.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11187)

Source: [cute_sync.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-202) · [LMX adapter: os.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11187) · [cute_sync.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-206) · [LMX adapter: os.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11187)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1485a27592554898"></a>
## `cute_atomic_get`

Atomically fetches the value at `atomic`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atomic` | `@cute_atomic_int_t` | Shared integer storage accessed atomically. † |

**LMX result type:** `int`.

```c
int cute_atomic_get ( cute_atomic_int_t * atomic )
```

**Native result:** `int`.

**Call shape [`cute_atomic_get`](../os.lm2#L11262):**

```lm2
os\thread\cute_sync\cute_atomic_get(input_atomic)
```

**Implementation in header — source variants:** [cute_sync.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-409) · [LMX adapter: os.lm2:11256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11256) · [cute_sync.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-446) · [LMX adapter: os.lm2:11256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11256) · [cute_sync.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-499) · [LMX adapter: os.lm2:11256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11256)

Source: [cute_sync.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-197) · [LMX adapter: os.lm2:11256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11256) · [cute_sync.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-200) · [LMX adapter: os.lm2:11256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11256)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9a15bfa1eda3f4fa"></a>
## `cute_atomic_ptr_cas`

Atomically sets `atomic` to `value` if `expected` equals `atomic`. Returns 1 of the value was set, 0 otherwise.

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

**Native result:** `int`.

**Call shape [`cute_atomic_ptr_cas`](../os.lm2#L11251):**

```lm2
os\thread\cute_sync\cute_atomic_ptr_cas(input_atomic input_expected input_value)
```

**Implementation in header — source variants:** [cute_sync.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-429) · [LMX adapter: os.lm2:11242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11242) · [cute_sync.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-468) · [LMX adapter: os.lm2:11242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11242) · [cute_sync.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-526) · [LMX adapter: os.lm2:11242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11242)

Source: [cute_sync.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-218) · [LMX adapter: os.lm2:11242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11242) · [cute_sync.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-222) · [LMX adapter: os.lm2:11242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11242)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0e1dd35e3e87f689"></a>
## `cute_atomic_ptr_get`

Atomically fetches the value at `atomic`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atomic` | `@@` | Address of the shared pointer storage accessed atomically. † |

**LMX result type:** `@`.

```c
void * cute_atomic_ptr_get ( void * * atomic )
```

**Native result:** `void *`.

**Call shape [`cute_atomic_ptr_get`](../os.lm2#L11462):**

```lm2
os\thread\cute_sync\cute_atomic_ptr_get(input_atomic)
```

**Implementation in header — source variants:** [cute_sync.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-424) · [LMX adapter: os.lm2:11456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11456) · [cute_sync.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-463) · [LMX adapter: os.lm2:11456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11456) · [cute_sync.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-521) · [LMX adapter: os.lm2:11456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11456)

Source: [cute_sync.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-213) · [LMX adapter: os.lm2:11456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11456) · [cute_sync.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-216) · [LMX adapter: os.lm2:11456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11456)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0110f724f313e669"></a>
## `cute_atomic_ptr_set`

Atomically sets `value` at `atomic` and returns the old value at `atomic`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atomic` | `@@` | Address of the shared pointer storage accessed atomically. † |
| `value` | `@` | Replacement value to store atomically. † |

**LMX result type:** `@`.

```c
void * cute_atomic_ptr_set ( void * * atomic , void * value )
```

**Native result:** `void *`.

**Call shape [`cute_atomic_ptr_set`](../os.lm2#L11237):**

```lm2
os\thread\cute_sync\cute_atomic_ptr_set(input_atomic input_value)
```

**Implementation in header — source variants:** [cute_sync.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-419) · [LMX adapter: os.lm2:11229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11229) · [cute_sync.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-458) · [LMX adapter: os.lm2:11229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11229) · [cute_sync.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-509) · [LMX adapter: os.lm2:11229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11229)

Source: [cute_sync.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-208) · [LMX adapter: os.lm2:11229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11229) · [cute_sync.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-211) · [LMX adapter: os.lm2:11229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11229)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_fb5c01c55b8ba325"></a>
## `cute_atomic_set`

Atomically sets `value` at `atomic` and returns the old value at `atomic`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atomic` | `@cute_atomic_int_t` | Shared integer storage accessed atomically. † |
| `value` | `int` | Replacement value to store atomically. † |

**LMX result type:** `int`.

```c
int cute_atomic_set ( cute_atomic_int_t * atomic , int value )
```

**Native result:** `int`.

**Call shape [`cute_atomic_set`](../os.lm2#L11182):**

```lm2
os\thread\cute_sync\cute_atomic_set(input_atomic input_value)
```

**Implementation in header — source variants:** [cute_sync.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-404) · [LMX adapter: os.lm2:11174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11174) · [cute_sync.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-441) · [LMX adapter: os.lm2:11174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11174) · [cute_sync.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-487) · [LMX adapter: os.lm2:11174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11174)

Source: [cute_sync.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-192) · [LMX adapter: os.lm2:11174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11174) · [cute_sync.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-195) · [LMX adapter: os.lm2:11174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11174)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_093da2395376c214"></a>
## `cute_cacheline_size`

Returns the size of a level-one cache line in bytes.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
cute_cacheline_size();
```

**Call shape [`cute_cacheline_size`](../typed/os.lm2#L141):**

```lm2
os\thread\cute_sync\cute_cacheline_size()
```

<a id="worked-capi_093da2395376c214"></a>
**LMX example · `cute_cacheline_size`**

Place counters on separate cache lines. Find the fourth counter’s offset from the start of an aligned buffer.

```lm2
int:
    lineBytes := os\thread\cute_sync\cute_cacheline_size()
    offset := lineBytes > 0 ? 3 * lineBytes : 0
```

A 64-byte line yields an offset of 192 bytes. Zero signals that the cache line size was unavailable.

**C implementation** [cute_sync.h:1121 (cute_cacheline_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1121) · [LMX adapter: os.lm2:137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fos.lm2&lang=en#line-137)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1e5cf3e629de3a08"></a>
## `cute_core_count`

Returns the number of logical processors visible to the system.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
cute_core_count();
```

**Call shape [`cute_core_count`](../typed/os.lm2#L145):**

```lm2
os\thread\cute_sync\cute_core_count()
```

<a id="worked-capi_1e5cf3e629de3a08"></a>
**LMX example · `cute_core_count`**

Leave one logical processor for the user interface and use the rest for worker threads.

```lm2
int: cores := os\thread\cute_sync\cute_core_count(), workers := cores > 1 ? cores - 1 : 1
```

Eight processors give seven workers. If only one is available or the count is unknown, use one worker.

**C implementation** [cute_sync.h:1116 (cute_core_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1116) · [LMX adapter: os.lm2:137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fos.lm2&lang=en#line-137)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4db5a852c15c5a59"></a>
## `cute_cv_create`

Constructs a condition variable, used to sleep or wake threads.

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `cute_cv_t`.

```c
cute_cv_t cute_cv_create ( )
```

**Native result:** `cute_cv_t`.

**Call form `cute_cv_create`:** C99 f() does not establish the argument contract

**Implementation in header — source variants:** [cute_sync.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-567) · [LMX description: bundles_extra_cute_sync.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-60) · [cute_sync.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-713) · [LMX description: bundles_extra_cute_sync.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-60) · [cute_sync.h:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-896) · [LMX description: bundles_extra_cute_sync.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-60)

Source: [cute_sync.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-99) · [LMX description: bundles_extra_cute_sync.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-60) · [cute_sync.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-102) · [LMX description: bundles_extra_cute_sync.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-60)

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

**Call shape [`cute_cv_destroy`](../os.lm2#L11289):**

```lm2
os\thread\cute_sync\cute_cv_destroy(input_cv)
```

**Implementation in header — source variants:** [cute_sync.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-595) · [LMX adapter: os.lm2:11285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11285) · [cute_sync.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-738) · [LMX adapter: os.lm2:11285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11285) · [cute_sync.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-921) · [LMX adapter: os.lm2:11285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11285)

Source: [cute_sync.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-121) · [LMX adapter: os.lm2:11285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11285)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_56735de19e06366b"></a>
## `cute_cv_wait`

Places a thread to wait on the condition variable. Returns 1 on success, zero otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cv` | `@cute_cv_t` | Condition variable on which threads wait or are awakened when shared state changes. † |
| `mutex` | `@cute_mutex_t` | Held mutex released while waiting and reacquired before the wait returns. † |

**LMX result type:** `int`.

```c
int cute_cv_wait ( cute_cv_t * cv , cute_mutex_t * mutex )
```

**Native result:** `int`.

**Call shape [`cute_cv_wait`](../os.lm2#L11209):**

```lm2
os\thread\cute_sync\cute_cv_wait(input_cv input_mutex)
```

**Implementation in header — source variants:** [cute_sync.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-588) · [LMX adapter: os.lm2:11201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11201) · [cute_sync.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-733) · [LMX adapter: os.lm2:11201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11201) · [cute_sync.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-916) · [LMX adapter: os.lm2:11201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11201)

Source: [cute_sync.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-116) · [LMX adapter: os.lm2:11201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11201) · [cute_sync.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-120) · [LMX adapter: os.lm2:11201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11201)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_bb4c907529177bf3"></a>
## `cute_cv_wake_all`

Signals all sleeping threads to wake that are waiting on the condition variable. Returns 1 on success, zero otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cv` | `@cute_cv_t` | Condition variable on which threads wait or are awakened when shared state changes. † |

**LMX result type:** `int`.

```c
int cute_cv_wake_all ( cute_cv_t * cv )
```

**Native result:** `int`.

**Call shape [`cute_cv_wake_all`](../os.lm2#L11274):**

```lm2
os\thread\cute_sync\cute_cv_wake_all(input_cv)
```

**Implementation in header — source variants:** [cute_sync.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-574) · [LMX adapter: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11267) · [cute_sync.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-721) · [LMX adapter: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11267) · [cute_sync.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-904) · [LMX adapter: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11267)

Source: [cute_sync.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-104) · [LMX adapter: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11267) · [cute_sync.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-108) · [LMX adapter: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11267)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8e73aebd5dcff0d1"></a>
## `cute_cv_wake_one`

Signals a single thread to wake that are waiting on the condition variable. Returns 1 on success, zero otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cv` | `@cute_cv_t` | Condition variable on which threads wait or are awakened when shared state changes. † |

**LMX result type:** `int`.

```c
int cute_cv_wake_one ( cute_cv_t * cv )
```

**Native result:** `int`.

**Call shape [`cute_cv_wake_one`](../os.lm2#L11281):**

```lm2
os\thread\cute_sync\cute_cv_wake_one(input_cv)
```

**Implementation in header — source variants:** [cute_sync.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-581) · [LMX adapter: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11267) · [cute_sync.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-727) · [LMX adapter: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11267) · [cute_sync.h:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-910) · [LMX adapter: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11267)

Source: [cute_sync.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-110) · [LMX adapter: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11267) · [cute_sync.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-114) · [LMX adapter: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11267)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5f88c2dd009e6783"></a>
## `cute_lock`

Returns 1 on success, zero otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@cute_mutex_t` | Mutual-exclusion lock protecting access to shared state. † |

**LMX result type:** `int`.

```c
int cute_lock ( cute_mutex_t * mutex )
```

**Native result:** `int`.

**Call shape [`cute_lock`](../os.lm2#L11300):**

```lm2
os\thread\cute_sync\cute_lock(input_mutex)
```

**Implementation in header — source variants:** [cute_sync.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-542) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294) · [cute_sync.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-690) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294) · [cute_sync.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-874) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294)

Source: [cute_sync.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-82) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294) · [cute_sync.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-85) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_976e1f48c0ed3e12"></a>
## `cute_mutex_create`

Creates an unlocked mutex.

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `cute_mutex_t`.

```c
cute_mutex_t cute_mutex_create ( )
```

**Native result:** `cute_mutex_t`.

**Call form `cute_mutex_create`:** C99 f() does not establish the argument contract

**Implementation in header — source variants:** [cute_sync.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-535) · [LMX description: bundles_extra_cute_sync.lmx:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-68) · [cute_sync.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-682) · [LMX description: bundles_extra_cute_sync.lmx:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-68) · [cute_sync.h:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-866) · [LMX description: bundles_extra_cute_sync.lmx:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-68)

Source: [cute_sync.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-77) · [LMX description: bundles_extra_cute_sync.lmx:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-68) · [cute_sync.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-80) · [LMX description: bundles_extra_cute_sync.lmx:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-68)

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

**Call shape [`cute_mutex_destroy`](../os.lm2#L11320):**

```lm2
os\thread\cute_sync\cute_mutex_destroy(input_mutex)
```

**Implementation in header — source variants:** [cute_sync.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-562) · [LMX adapter: os.lm2:11316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11316) · [cute_sync.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-708) · [LMX adapter: os.lm2:11316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11316) · [cute_sync.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-891) · [LMX adapter: os.lm2:11316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11316)

Source: [cute_sync.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-97) · [LMX adapter: os.lm2:11316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11316)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_60b26145a6d4b5f6"></a>
## `cute_ram_size`

Returns the system’s total physical memory in megabytes.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
cute_ram_size();
```

**Call shape [`cute_ram_size`](../typed/os.lm2#L149):**

```lm2
os\thread\cute_sync\cute_ram_size()
```

<a id="worked-capi_60b26145a6d4b5f6"></a>
**LMX example · `cute_ram_size`**

Limit an image cache to one sixteenth of total physical memory.

```lm2
int:
    memoryMB := os\thread\cute_sync\cute_ram_size()
    cacheMB := memoryMB > 0 ? memoryMB / 16 : 0
```

A report of 8192 MB yields a 512 MB limit. The amount currently free may be smaller.

**C implementation** [cute_sync.h:1133 (cute_ram_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1133) · [LMX adapter: os.lm2:137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fos.lm2&lang=en#line-137)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2f396e4c4b5f2d11"></a>
## `cute_read_lock`

Locks for reading. Many simultaneous readers are allowed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Reader-writer lock allowing concurrent readers or a single exclusive writer. † |

```c
void cute_read_lock ( cute_rw_lock_t * rw )
```

**Native result:** `void`.

**Call shape [`cute_read_lock`](../os.lm2#L11330):**

```lm2
os\thread\cute_sync\cute_read_lock(input_rw)
```

**Implementation in header:** [cute_sync.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1155) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325)

Source: [cute_sync.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-239) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325) · [cute_sync.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-242) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3e88166780ee8498"></a>
## `cute_read_unlock`

Undoes a single call to `cute_read_lock`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Reader-writer lock allowing concurrent readers or a single exclusive writer. † |

```c
void cute_read_unlock ( cute_rw_lock_t * rw )
```

**Native result:** `void`.

**Call shape [`cute_read_unlock`](../os.lm2#L11336):**

```lm2
os\thread\cute_sync\cute_read_unlock(input_rw)
```

**Implementation in header:** [cute_sync.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1164) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325)

Source: [cute_sync.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-244) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325) · [cute_sync.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-247) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5c534ed27f6792c0"></a>
## `cute_rw_lock_create`

Constructs an unlocked mutual exclusion read/write lock. The `rw` lock can safely sit on the stack.

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `cute_rw_lock_t`.

```c
cute_rw_lock_t cute_rw_lock_create ( )
```

**Native result:** `cute_rw_lock_t`.

**Call form `cute_rw_lock_create`:** C99 f() does not establish the argument contract

**Implementation in header:** [cute_sync.h:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1144) · [LMX description: bundles_extra_cute_sync.lmx:74](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-74)

Source: [cute_sync.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-233) · [LMX description: bundles_extra_cute_sync.lmx:74](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-74) · [cute_sync.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-237) · [LMX description: bundles_extra_cute_sync.lmx:74](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-74)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_47bd4ab7f5be3f30"></a>
## `cute_rw_lock_destroy`

Destroys the internal semaphores, and mutex.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Reader-writer lock allowing concurrent readers or a single exclusive writer. † |

```c
void cute_rw_lock_destroy ( cute_rw_lock_t * rw )
```

**Native result:** `void`.

**Call shape [`cute_rw_lock_destroy`](../os.lm2#L11342):**

```lm2
os\thread\cute_sync\cute_rw_lock_destroy(input_rw)
```

**Implementation in header:** [cute_sync.h:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1203) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325)

Source: [cute_sync.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-262) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325) · [cute_sync.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-265) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_152910621df72896"></a>
## `cute_semaphore_create`

Creates a semaphore with an initial internal value of `initial_count`. Returns NULL on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `initial_count` | `int` | Initial number of available semaphore permits. † |

**LMX result type:** `cute_semaphore_t`.

```c
cute_semaphore_t cute_semaphore_create ( int initial_count )
```

**Native result:** `cute_semaphore_t`.

**Call shape [`cute_semaphore_create`](../os.lm2#L11127):**

```lm2
os\thread\cute_sync\cute_semaphore_create(input_initial_count)
```

**Implementation in header — source variants:** [cute_sync.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-600) · [LMX adapter: os.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11121) · [cute_sync.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-744) · [LMX adapter: os.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11121) · [cute_sync.h:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-928) · [LMX adapter: os.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11121) · [cute_sync.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-977) · [LMX adapter: os.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11121)

Source: [cute_sync.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-123) · [LMX adapter: os.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11121) · [cute_sync.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-127) · [LMX adapter: os.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11121)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)

<a id="scenario-more_systems_cute_semaphore"></a>
**Track available slots with a semaphore**

A semaphore counts available permits. Start with two permits and acquire them using the nonblocking try operation.

```lm3
include: "../bindings/os.lm2"
include: "../bindings/standard.lm2"

MoreSystemsCuteSemaphore:
    return: int
    run:
        os\thread\cute_sync\cute_semaphore_t: slots := os\thread\cute_sync\cute_semaphore_create(2)
        Standard\assert(os\thread\cute_sync\cute_semaphore_try(@slots))
        Standard\assert(os\thread\cute_sync\cute_semaphore_try(@slots))
        Standard\assert(os\thread\cute_sync\cute_semaphore_try(@slots) = 0)
        Standard\assert(os\thread\cute_sync\cute_semaphore_post(@slots))
        Standard\assert(os\thread\cute_sync\cute_semaphore_try(@slots))
        Standard\assert(os\thread\cute_sync\cute_semaphore_try(@slots) = 0)
        os\thread\cute_sync\cute_semaphore_destroy(@slots)
        Standard\puts("semaphore: 2 permits consumed, 1 returned and consumed")
        return: 0
```

The first two attempts succeed and the third reports no available slot. Returning one permit lets the next attempt succeed.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_semaphore.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_semaphore.lm3&lang=en&ref=main#line-1)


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

**Call shape [`cute_semaphore_destroy`](../os.lm2#L11392):**

```lm2
os\thread\cute_sync\cute_semaphore_destroy(input_semaphore)
```

**Implementation in header — source variants:** [cute_sync.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-633) · [LMX adapter: os.lm2:11388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11388) · [cute_sync.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-787) · [LMX adapter: os.lm2:11388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11388) · [cute_sync.h:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-959) · [LMX adapter: os.lm2:11388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11388) · [cute_sync.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1043) · [LMX adapter: os.lm2:11388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11388)

Source: [cute_sync.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-148) · [LMX adapter: os.lm2:11388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11388)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2cbf2cb43b92c277"></a>
## `cute_semaphore_post`

Automically increments the semaphore's value and then wakes a sleeping thread. Returns 1 on success, zero otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Counting semaphore whose permits synchronize access or notify waiting threads. † |

**LMX result type:** `int`.

```c
int cute_semaphore_post ( cute_semaphore_t * semaphore )
```

**Native result:** `int`.

**Call shape [`cute_semaphore_post`](../os.lm2#L11366):**

```lm2
os\thread\cute_sync\cute_semaphore_post(input_semaphore)
```

**Implementation in header — source variants:** [cute_sync.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-608) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-752) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-937) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-990) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359)

Source: [cute_sync.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-129) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-133) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_324231e1dc372afe"></a>
## `cute_semaphore_try`

Non-blocking version of `cute_semaphore_wait`. Returns 1 on success, zero otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Counting semaphore whose permits synchronize access or notify waiting threads. † |

**LMX result type:** `int`.

```c
int cute_semaphore_try ( cute_semaphore_t * semaphore )
```

**Native result:** `int`.

**Call shape [`cute_semaphore_try`](../os.lm2#L11372):**

```lm2
os\thread\cute_sync\cute_semaphore_try(input_semaphore)
```

**Implementation in header — source variants:** [cute_sync.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-615) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-772) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-942) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1002) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359)

Source: [cute_sync.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-135) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-139) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359)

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

**Call shape [`cute_semaphore_value`](../os.lm2#L11377):**

```lm2
os\thread\cute_sync\cute_semaphore_value(input_semaphore)
```

**Implementation in header — source variants:** [cute_sync.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-628) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-782) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-952) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1033) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359)

Source: [cute_sync.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-147) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f3cbf45c69d469f5"></a>
## `cute_semaphore_wait`

Suspends the calling thread's execution unless the semaphore's value is positive. Will decrement the value atomically afterwards. Returns 1 on success, zero otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Counting semaphore whose permits synchronize access or notify waiting threads. † |

**LMX result type:** `int`.

```c
int cute_semaphore_wait ( cute_semaphore_t * semaphore )
```

**Native result:** `int`.

**Call shape [`cute_semaphore_wait`](../os.lm2#L11384):**

```lm2
os\thread\cute_sync\cute_semaphore_wait(input_semaphore)
```

**Implementation in header — source variants:** [cute_sync.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-621) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-777) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-947) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1015) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359)

Source: [cute_sync.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-141) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359) · [cute_sync.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-146) · [LMX adapter: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11359)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b69fbdd447c214db"></a>
## `cute_thread_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `cute_thread_fn` | Entry function executed by the new thread with the supplied user context. † |
| `name` | `const: @char` | Diagnostic name assigned to the new thread where supported. † |
| `udata` | `@` | Application context passed to the thread entry function. † |

**LMX result type:** `@cute_thread_t`.

```c
cute_thread_t * cute_thread_create ( cute_thread_fn func , const char * name , void * udata )
```

**Native result:** `cute_thread_t *`.

**Call shape [`cute_thread_create`](../os.lm2#L11141):**

```lm2
os\thread\cute_sync\cute_thread_create(input_func input_name input_udata)
```

**Implementation in header — source variants:** [cute_sync.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-638) · [LMX adapter: os.lm2:11132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11132) · [cute_sync.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-792) · [LMX adapter: os.lm2:11132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11132) · [cute_sync.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1074) · [LMX adapter: os.lm2:11132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11132)

Source: [cute_sync.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-150) · [LMX adapter: os.lm2:11132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11132)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d6b36eff8e33b8ad"></a>
## `cute_thread_detach`

An optimization, meaning the thread will never have `cute_thread_wait` called on it. Useful for certain long-lived threads. It is invalid to call `cute_thread_wait` on a detached thread. It is invalid to call `cute_thread_wait` on a thread more than once. Please see this link for a longer description: https://wiki.libsdl.org/SDL3/SDL_DetachThread

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thread` | `@cute_thread_t` | Thread handle identifying the running or completed worker whose state is inspected or joined. † |

```c
void cute_thread_detach ( cute_thread_t * thread )
```

**Native result:** `void`.

**Call shape [`cute_thread_detach`](../os.lm2#L11428):**

```lm2
os\thread\cute_sync\cute_thread_detach(input_thread)
```

**Implementation in header — source variants:** [cute_sync.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-643) · [LMX adapter: os.lm2:11420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11420) · [cute_sync.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-800) · [LMX adapter: os.lm2:11420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11420) · [cute_sync.h:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1093) · [LMX adapter: os.lm2:11420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11420)

Source: [cute_sync.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-152) · [LMX adapter: os.lm2:11420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11420) · [cute_sync.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-159) · [LMX adapter: os.lm2:11420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11420)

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

**Call shape [`cute_thread_get_id`](../os.lm2#L11403):**

```lm2
os\thread\cute_sync\cute_thread_get_id(input_thread)
```

**Implementation in header — source variants:** [cute_sync.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-648) · [LMX adapter: os.lm2:11397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11397) · [cute_sync.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-805) · [LMX adapter: os.lm2:11397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11397) · [cute_sync.h:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1098) · [LMX adapter: os.lm2:11397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11397)

Source: [cute_sync.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-160) · [LMX adapter: os.lm2:11397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11397)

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

**Implementation in header — source variants:** [cute_sync.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-653) · [LMX description: bundles_extra_cute_sync.lmx:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-86) · [cute_sync.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-810) · [LMX description: bundles_extra_cute_sync.lmx:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-86) · [cute_sync.h:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1103) · [LMX description: bundles_extra_cute_sync.lmx:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-86)

Source: [cute_sync.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-161) · [LMX description: bundles_extra_cute_sync.lmx:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=en#line-86)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_def9e8b0c15c1ce1"></a>
## `cute_thread_wait`

Waits until the thread exits (unless it has already exited), and returns the thread's return code. Unless the thread was detached, this function must be used, otherwise it is considered a leak to leave an thread hanging around (even if it finished execution and returned).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thread` | `@cute_thread_t` | Thread handle identifying the running or completed worker whose state is inspected or joined. † |

**LMX result type:** `int`.

```c
int cute_thread_wait ( cute_thread_t * thread )
```

**Native result:** `int`.

**Call shape [`cute_thread_wait`](../os.lm2#L11416):**

```lm2
os\thread\cute_sync\cute_thread_wait(input_thread)
```

**Implementation in header — source variants:** [cute_sync.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-658) · [LMX adapter: os.lm2:11407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11407) · [cute_sync.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-815) · [LMX adapter: os.lm2:11407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11407) · [cute_sync.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1108) · [LMX adapter: os.lm2:11407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11407)

Source: [cute_sync.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-163) · [LMX adapter: os.lm2:11407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11407) · [cute_sync.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-169) · [LMX adapter: os.lm2:11407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11407)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5309bdba957c9aad"></a>
## `cute_threadpool_add_task`

Atomically adds a single task to the internal task stack (FIFO order). The task is represented as a function pointer `func`, which does work. The `param` is passed to the `func` when the task is started.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Worker pool holding queued tasks and the threads that execute them. † |
| `func` | `cute_threadpool_add_task_func_callback` | Work function invoked by a pool worker with the supplied task parameter. † |
| `param` | `@` | Application data passed to the queued task function when it runs. † |

```c
void cute_threadpool_add_task ( cute_threadpool_t * pool , void ( * func ) ( void * ) , void * param )
```

**Native result:** `void`.

**Call shape [`cute_threadpool_add_task`](../os.lm2#L11224):**

```lm2
os\thread\cute_sync\cute_threadpool_add_task(input_pool input_func input_param)
```

**Implementation in header:** [cute_sync.h:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1307) · [LMX adapter: os.lm2:11214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11214)

Source: [cute_sync.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-281) · [LMX adapter: os.lm2:11214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11214) · [cute_sync.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-286) · [LMX adapter: os.lm2:11214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11214)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0f6eb245efb585b9"></a>
## `cute_threadpool_create`

Constructs a threadpool containing `thread_count`, useful for implementing job/task systems. `mem_ctx` can be NULL, and is used for custom allocation purposes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thread_count` | `int` | Number of worker threads to create in the pool. † |
| `mem_ctx` | `@` | Application allocator context used for the pool's dynamic storage; null selects no custom context. † |

**LMX result type:** `@cute_threadpool_t`.

```c
cute_threadpool_t * cute_threadpool_create ( int thread_count , void * mem_ctx )
```

**Native result:** `cute_threadpool_t *`.

**Call shape [`cute_threadpool_create`](../os.lm2#L11156):**

```lm2
os\thread\cute_sync\cute_threadpool_create(input_thread_count input_mem_ctx)
```

<details>
<summary>Details from the library documentation</summary>

Returns NULL on error. Will return NULL if `CUTE_SYNC_CACHELINE_SIZE` is less than the actual
cache line size on a given machine. `CUTE_SYNC_CACHELINE_SIZE` defaults to 128 bytes, and can
be overidden by defining CUTE_SYNC_CACHELINE_SIZE before including cute_sync.h

Makes a modest attempt at memory aligning to avoid false sharing, as an optimization.

</details>

**Implementation in header:** [cute_sync.h:1285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1285) · [LMX adapter: os.lm2:11146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11146)

Source: [cute_sync.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-269) · [LMX adapter: os.lm2:11146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11146) · [cute_sync.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-279) · [LMX adapter: os.lm2:11146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11146)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c826adbcc3ff62e6"></a>
## `cute_threadpool_destroy`

Cleans up all resources created from `cute_threadpool_create`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Worker pool holding queued tasks and the threads that execute them. † |

```c
void cute_threadpool_destroy ( cute_threadpool_t * pool )
```

**Native result:** `void`.

**Call shape [`cute_threadpool_destroy`](../os.lm2#L11438):**

```lm2
os\thread\cute_sync\cute_threadpool_destroy(input_pool)
```

**Implementation in header:** [cute_sync.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1363) · [LMX adapter: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11433)

Source: [cute_sync.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-299) · [LMX adapter: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11433) · [cute_sync.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-302) · [LMX adapter: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11433)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7ca1d6785cfa4b14"></a>
## `cute_threadpool_kick`

Wakes internal threads to perform tasks and immediately returns.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Worker pool holding queued tasks and the threads that execute them. † |

```c
void cute_threadpool_kick ( cute_threadpool_t * pool )
```

**Native result:** `void`.

**Call shape [`cute_threadpool_kick`](../os.lm2#L11444):**

```lm2
os\thread\cute_sync\cute_threadpool_kick(input_pool)
```

**Implementation in header:** [cute_sync.h:1348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1348) · [LMX adapter: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11433)

Source: [cute_sync.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-294) · [LMX adapter: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11433) · [cute_sync.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-297) · [LMX adapter: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11433)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_892a8321564b6f4c"></a>
## `cute_threadpool_kick_and_wait`

Wakes internal threads to perform tasks, and waits for all tasks to complete before returning. The calling thread will help perform available tasks while waiting.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Worker pool holding queued tasks and the threads that execute them. † |

```c
void cute_threadpool_kick_and_wait ( cute_threadpool_t * pool )
```

**Native result:** `void`.

**Call shape [`cute_threadpool_kick_and_wait`](../os.lm2#L11451):**

```lm2
os\thread\cute_sync\cute_threadpool_kick_and_wait(input_pool)
```

**Implementation in header:** [cute_sync.h:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1328) · [LMX adapter: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11433)

Source: [cute_sync.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-288) · [LMX adapter: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11433) · [cute_sync.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-292) · [LMX adapter: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11433)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_54d4465b6ed2b8a7"></a>
## `cute_trylock`

Attempts to lock the mutex without blocking. Returns one if lock was acquired, otherwise returns zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@cute_mutex_t` | Mutual-exclusion lock protecting access to shared state. † |

**LMX result type:** `int`.

```c
int cute_trylock ( cute_mutex_t * mutex )
```

**Native result:** `int`.

**Call shape [`cute_trylock`](../os.lm2#L11306):**

```lm2
os\thread\cute_sync\cute_trylock(input_mutex)
```

**Implementation in header — source variants:** [cute_sync.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-556) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294) · [cute_sync.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-702) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294) · [cute_sync.h:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-886) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294)

Source: [cute_sync.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-92) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294) · [cute_sync.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-96) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8a6f831c599e07f8"></a>
## `cute_unlock`

Returns 1 on success, zero otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@cute_mutex_t` | Mutual-exclusion lock protecting access to shared state. † |

**LMX result type:** `int`.

```c
int cute_unlock ( cute_mutex_t * mutex )
```

**Native result:** `int`.

**Call shape [`cute_unlock`](../os.lm2#L11312):**

```lm2
os\thread\cute_sync\cute_unlock(input_mutex)
```

**Implementation in header — source variants:** [cute_sync.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-549) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294) · [cute_sync.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-696) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294) · [cute_sync.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-880) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294)

Source: [cute_sync.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-87) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294) · [cute_sync.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-90) · [LMX adapter: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11294)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_daaa4b874469aac3"></a>
## `cute_write_lock`

Locks for writing. When locked for writing, only one writer can be present, and no readers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Reader-writer lock allowing concurrent readers or a single exclusive writer. † |

```c
void cute_write_lock ( cute_rw_lock_t * rw )
```

**Native result:** `void`.

**Call shape [`cute_write_lock`](../os.lm2#L11348):**

```lm2
os\thread\cute_sync\cute_write_lock(input_rw)
```

<details>
<summary>Details from the library documentation</summary>

Will wait for active readers to call `cute_read_unlock`, or for active writers to call
`cute_write_unlock`.

</details>

**Implementation in header:** [cute_sync.h:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1175) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325)

Source: [cute_sync.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-249) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325) · [cute_sync.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-255) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_99ea10d80d5e2f0a"></a>
## `cute_write_unlock`

Undoes a single call to `cute_write_lock`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Reader-writer lock allowing concurrent readers or a single exclusive writer. † |

```c
void cute_write_unlock ( cute_rw_lock_t * rw )
```

**Native result:** `void`.

**Call shape [`cute_write_unlock`](../os.lm2#L11354):**

```lm2
os\thread\cute_sync\cute_write_unlock(input_rw)
```

**Implementation in header:** [cute_sync.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-1189) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325)

Source: [cute_sync.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-257) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325) · [cute_sync.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=en#line-260) · [LMX adapter: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11325)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Repository: cute_sync](https://github.com/RandyGaul/cute_headers)
