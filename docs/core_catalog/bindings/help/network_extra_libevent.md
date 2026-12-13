# network_extra:libevent — method reference

Pinned source version: `2.1.13-stable`. License: BSD-3-Clause and retained per-file ISC/BSD notices.

<a id="example"></a>
## LMX example · `evbuffer_get_length`

Use `evbuffer_add` to append `abc` to an empty Libevent buffer. Measure the queue before consuming any data.

```lm2
BytesQueued:
    const: @net\event\libevent\struct_evbuffer: queue
    return: size_t
    run:
        return: net\event\libevent\evbuffer_get_length(queue)
```

There are 3 bytes in the queue. Reading the length leaves them available for later use.

[`evbuffer_get_length`](#method-capi_72cf4e02aeee7df6)

## Practical examples

- [Read lines whose delimiter arrives in pieces](#scenario-more_systems_event_split_lines)

## Function examples

[`bufferevent_get_input`](#worked-capi_145f0c07779ef50b) · [`bufferevent_get_read_limit`](#worked-capi_9dfc9d9b9482b5f5) · [`evbuffer_get_contiguous_space`](#worked-capi_b4d4af7d8f99346d) · [`evconnlistener_enable`](#worked-capi_b5d470def06317ef)

[`evconnlistener_new`](#worked-capi_73d6553b008a99e0) · [`evdns_base_count_nameservers`](#worked-capi_34eb19bbe7fc2b7f) · [`evdns_getaddrinfo_cancel`](#worked-capi_3b87e7b31e4110b3) · [`evdns_server_request_drop`](#worked-capi_ac091d22e584d78b)

[`event_base_active_by_signal`](#worked-capi_62734ad1bcca81ce) · [`event_base_get_num_events`](#worked-capi_f39065169f2b00fa) · [`event_get_version`](#worked-capi_282483f696452efa) · [`event_remove_timer`](#worked-capi_49cb31e91471149a)

[`evhttp_request_is_owned`](#worked-capi_eb45204751b91773) · [`evhttp_set_max_body_size`](#worked-capi_e0a60e7e1a88893c) · [`evhttp_set_max_headers_size`](#worked-capi_0bd1651f57b30cb7) · [`evrpc_free`](#worked-capi_585cd8a103801b75)

[`evrpc_hook_get_connection`](#worked-capi_a984b15c8d7cbf8d) · [`evrpc_init`](#worked-capi_6b81032c41204fcf) · [`evrpc_make_request`](#worked-capi_966dce0f7cbcc8fa) · [`evrpc_pool_set_timeout`](#worked-capi_e49265ae8f42a141)

[`evthread_make_base_notifiable`](#worked-capi_8fbd39dd6cbf1134) · [`evutil_closesocket`](#worked-capi_685c0cf74515b762) · [`evutil_configure_monotonic_time`](#worked-capi_bce747e11186a060) · [`evutil_make_socket_nonblocking`](#worked-capi_43587dccae11997f)

[`evutil_parse_sockaddr_port`](#worked-capi_581fac0b0e0521b3) · [`evutil_secure_rng_get_bytes`](#worked-capi_7ea7fc027bff4e9c) · [`evutil_socket_geterror`](#worked-capi_6777fe67208c8787)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_4df48167934c523d"></a>
## `bufferevent_add_to_rate_limit_group`

Add 'bev' to the list of bufferevents whose aggregate reading and writing is restricted by 'g'. If 'g' is NULL, remove 'bev' from its current group.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |
| `g` | `@struct_bufferevent_rate_limit_group` | Shared bandwidth group tracking read/write token budgets and totals across its buffered connections. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_add_to_rate_limit_group ( struct bufferevent * bev , struct bufferevent_rate_limit_group * g )
```

**Native result:** `int`.

**Call shape [`bufferevent_add_to_rate_limit_group`](../net.lm2#L12368):**

```lm2
net\event\libevent\bufferevent_add_to_rate_limit_group(input_bev input_g)
```

<details>
<summary>Details from the library documentation</summary>

A bufferevent may belong to no more than one rate-limit group at a time.
If 'bev' is already a member of a group, it will be removed from its old
group before being added to 'g'.

Return 0 on success and -1 on failure.

</details>

**C implementation:** [bufferevent_ratelim.c:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-735)

Source: [bufferevent.h:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-869) · [LMX adapter: net.lm2:12358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12358) · [bufferevent.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-880) · [LMX adapter: net.lm2:12358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12358)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_63079a6cc73f92cf"></a>
## `bufferevent_base_set`

Assign a bufferevent to a specific event_base.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | an event_base returned by event_init() |
| `bufev` | `@struct_bufferevent` | a bufferevent struct returned by bufferevent_new() or bufferevent_socket_new() |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_base_set ( struct event_base * base , struct bufferevent * bufev )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`bufferevent_base_set`](../net.lm2#L14105):**

```lm2
net\event\libevent\bufferevent_base_set(input_base input_bufev)
```

<details>
<summary>Details from the library documentation</summary>

NOTE that only socket bufferevents support this function.

XXXX Should non-socket bufferevents support this?

see: bufferevent_new()

</details>

**C implementation:** [bufferevent_sock.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-678)

Source: [bufferevent_sock.c:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-676) · [bufferevent.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-256) · [LMX adapter: net.lm2:14096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14096) · [bufferevent.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-268) · [LMX adapter: net.lm2:14096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14096)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_231dd8c497b2bede"></a>
## `bufferevent_decref`

Public interface to manually decrement the reference count of a bufferevent

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent to decrement the refcount on |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_decref ( struct bufferevent * bufev )
```

**Result:** 1 if the bufferevent was freed, otherwise 0 (still referenced)

**Call shape [`bufferevent_decref`](../net.lm2#L16077):**

```lm2
net\event\libevent\bufferevent_decref(input_bufev)
```

<details>
<summary>Details from the library documentation</summary>

Warning: make sure you know what you're doing. This is mainly used in
conjunction with bufferevent_incref(). This will free up all data associated
with a bufferevent if the reference count hits 0.

</details>

**C implementation:** [bufferevent.c:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-799)

Source: [bufferevent.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-580) · [LMX adapter: net.lm2:16070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16070) · [bufferevent.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-592) · [LMX adapter: net.lm2:16070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16070)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e0a4b18718b9785b"></a>
## `bufferevent_decrement_read_limit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |
| `decr` | `ev_ssize_t` | Number of bytes to deduct from the selected read/write token budget. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_decrement_read_limit ( struct bufferevent * bev , ev_ssize_t decr )
```

**Native result:** `int`.

**Call shape [`bufferevent_decrement_read_limit`](../net.lm2#L12166):**

```lm2
net\event\libevent\bufferevent_decrement_read_limit(input_bev input_decr)
```

**C implementation:** [bufferevent_ratelim.c:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-969)

Source: [bufferevent.h:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-957) · [LMX adapter: net.lm2:12159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12159) · [bufferevent.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-972) · [LMX adapter: net.lm2:12159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12159)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d4cf0fa02e4a793e"></a>
## `bufferevent_decrement_write_limit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |
| `decr` | `ev_ssize_t` | Number of bytes to deduct from the selected read/write token budget. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_decrement_write_limit ( struct bufferevent * bev , ev_ssize_t decr )
```

**Native result:** `int`.

**Call shape [`bufferevent_decrement_write_limit`](../net.lm2#L12172):**

```lm2
net\event\libevent\bufferevent_decrement_write_limit(input_bev input_decr)
```

**C implementation:** [bufferevent_ratelim.c:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-996)

Source: [bufferevent.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-974) · [LMX adapter: net.lm2:12159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12159)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eb21bc36692ce9ad"></a>
## `bufferevent_disable`

Disable a bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent to be disabled |
| `event` | `short` | any combination of EV_READ \| EV_WRITE. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_disable ( struct bufferevent * bufev , short event )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`bufferevent_disable`](../net.lm2#L12441):**

```lm2
net\event\libevent\bufferevent_disable(input_bufev input_event)
```

<details>
<summary>Details from the library documentation</summary>

see: bufferevent_enable()

</details>

**C implementation:** [bufferevent.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-573)

Source: [bufferevent.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-465) · [LMX adapter: net.lm2:12432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12432) · [bufferevent.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-474) · [LMX adapter: net.lm2:12432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12432)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5235980c9a2d842b"></a>
## `bufferevent_enable`

Enable a bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent to be enabled |
| `event` | `short` | any combination of EV_READ \| EV_WRITE. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_enable ( struct bufferevent * bufev , short event )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`bufferevent_enable`](../net.lm2#L12449):**

```lm2
net\event\libevent\bufferevent_enable(input_bufev input_event)
```

<details>
<summary>Details from the library documentation</summary>

see: bufferevent_disable()

</details>

**C implementation:** [bufferevent.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-482)

Source: [bufferevent.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-454) · [LMX adapter: net.lm2:12432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12432) · [bufferevent.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-463) · [LMX adapter: net.lm2:12432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12432)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9bead9ae0eb671e6"></a>
## `bufferevent_filter_new`

Allocate a new filtering bufferevent on top of an existing bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `underlying` | `@struct_bufferevent` | the underlying bufferevent. |
| `input_filter` | `bufferevent_filter_cb` | The filter to apply to data we read from the underlying bufferevent |
| `output_filter` | `bufferevent_filter_cb` | The filer to apply to data we write to the underlying bufferevent |
| `options` | `int` | A bitfield of bufferevent options. |
| `free_context` | `bufferevent_filter_new_free_context_callback` | A function to use to free the filter context when this bufferevent is freed. |
| `ctx` | `@` | A context pointer to pass to the filter functions. |

**LMX result type:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_filter_new ( struct bufferevent * underlying , bufferevent_filter_cb input_filter , bufferevent_filter_cb output_filter , int options , void ( * free_context ) ( void * ) , void * ctx )
```

**Native result:** `struct bufferevent *`.

**Call shape [`bufferevent_filter_new`](../net.lm2#L12138):**

```lm2
net\event\libevent\bufferevent_filter_new(input_underlying input_input_filter input_output_filter input_options input_free_context input_ctx)
```

**C implementation:** [bufferevent_filter.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_filter.c&lang=en#line-170)

Source: [bufferevent.h:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-707) · [LMX adapter: net.lm2:12122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12122) · [bufferevent.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-722) · [LMX adapter: net.lm2:12122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12122)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d603913774b76fe3"></a>
## `bufferevent_flush`

Triggers the bufferevent to produce more data if possible.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent object |
| `iotype` | `short` | either EV_READ or EV_WRITE or both. |
| `mode` | `enum_bufferevent_flush_mode` | either BEV_NORMAL or BEV_FLUSH or BEV_FINISHED |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_flush ( struct bufferevent * bufev , short iotype , enum bufferevent_flush_mode mode )
```

**Result:** -1 on failure, 0 if no data was produces, 1 if data was produced

**Call shape [`bufferevent_flush`](../net.lm2#L12465):**

```lm2
net\event\libevent\bufferevent_flush(input_bufev input_iotype input_mode)
```

**C implementation:** [bufferevent.c:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-667)

Source: [bufferevent.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-609) · [LMX adapter: net.lm2:12454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12454) · [bufferevent.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-618) · [LMX adapter: net.lm2:12454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12454)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c775bc31b21defff"></a>
## `bufferevent_free`

Deallocate the storage associated with a bufferevent structure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent structure to be freed. |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_free ( struct bufferevent * bufev )
```

**Native result:** `void`.

**Call shape [`bufferevent_free`](../net.lm2#L16125):**

```lm2
net\event\libevent\bufferevent_free(input_bufev)
```

<details>
<summary>Details from the library documentation</summary>

If there is pending data to write on the bufferevent, it probably won't be
flushed before the bufferevent is freed.

</details>

**C implementation:** [bufferevent.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-806)

Source: [bufferevent.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-296) · [LMX adapter: net.lm2:16120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16120) · [bufferevent.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-305) · [LMX adapter: net.lm2:16120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16120)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b0b92b2fa37a2319"></a>
## `bufferevent_get_base`

Return the event_base used by a bufferevent

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `@struct_event_base`.

```c
EVENT2_EXPORT_SYMBOL struct event_base * bufferevent_get_base ( struct bufferevent * bev )
```

**Native result:** `struct event_base *`.

**Call shape [`bufferevent_get_base`](../net.lm2#L16034):**

```lm2
net\event\libevent\bufferevent_get_base(input_bev)
```

**C implementation:** [bufferevent.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-436)

Source: [bufferevent.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-270) · [LMX adapter: net.lm2:16028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16028) · [bufferevent.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-274) · [LMX adapter: net.lm2:16028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16028)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_09ca7f1d93ba06fa"></a>
## `bufferevent_get_enabled`

Return the events that are enabled on a given bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent to inspect |

**LMX result type:** `short`.

```c
EVENT2_EXPORT_SYMBOL short bufferevent_get_enabled ( struct bufferevent * bufev )
```

**Result:** A combination of EV_READ | EV_WRITE

**Call shape [`bufferevent_get_enabled`](../net.lm2#L16116):**

```lm2
net\event\libevent\bufferevent_get_enabled(input_bufev)
```

**C implementation:** [bufferevent.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-919)

Source: [bufferevent.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-476) · [LMX adapter: net.lm2:16109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16109) · [bufferevent.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-483) · [LMX adapter: net.lm2:16109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16109)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_145f0c07779ef50b"></a>
## `bufferevent_get_input`

Returns the input buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent from which to get the evbuffer |

**LMX result type:** `@struct_evbuffer`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * bufferevent_get_input ( struct bufferevent * bufev )
```

**Result:** the evbuffer object for the input buffer

**Call shape [`bufferevent_get_input`](../net.lm2#L16088):**

```lm2
net\event\libevent\bufferevent_get_input(input_bufev)
```

<a id="worked-capi_145f0c07779ef50b"></a>
**LMX example · `bufferevent_get_input`**

Save the address returned by `bufferevent_get_input` and check it before accessing the data.

```lm2
@net\event\libevent\struct_evbuffer: address := net\event\libevent\bufferevent_get_input(bufev)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

The user MUST NOT set the callback on this buffer.

</details>

**C implementation:** [bufferevent.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-424)

Source: [bufferevent.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-427) · [LMX adapter: net.lm2:16081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16081) · [bufferevent.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-437) · [LMX adapter: net.lm2:16081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16081)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9ad3412f6cb97319"></a>
## `bufferevent_get_max_single_read`

Get the current size limit for single read operation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_max_single_read ( struct bufferevent * bev )
```

**Native result:** `ev_ssize_t`.

**Call shape [`bufferevent_get_max_single_read`](../net.lm2#L15965):**

```lm2
net\event\libevent\bufferevent_get_max_single_read(input_bev)
```

**C implementation:** [bufferevent_ratelim.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-883)

Source: [bufferevent.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-907) · [LMX adapter: net.lm2:15959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15959) · [bufferevent.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-909) · [LMX adapter: net.lm2:15959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15959)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cc42169eb1ca6d58"></a>
## `bufferevent_get_max_single_write`

Get the current size limit for single write operation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_max_single_write ( struct bufferevent * bev )
```

**Native result:** `ev_ssize_t`.

**Call shape [`bufferevent_get_max_single_write`](../net.lm2#L15971):**

```lm2
net\event\libevent\bufferevent_get_max_single_write(input_bev)
```

**C implementation:** [bufferevent_ratelim.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-894)

Source: [bufferevent.h:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-911) · [LMX adapter: net.lm2:15959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15959) · [bufferevent.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-913) · [LMX adapter: net.lm2:15959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15959)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_288c3718784a0513"></a>
## `bufferevent_get_max_to_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_max_to_read ( struct bufferevent * bev )
```

**Native result:** `ev_ssize_t`.

**Call shape [`bufferevent_get_max_to_read`](../net.lm2#L15976):**

```lm2
net\event\libevent\bufferevent_get_max_to_read(input_bev)
```

**C implementation:** [bufferevent_ratelim.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-905)

Source: [bufferevent.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-933) · [LMX adapter: net.lm2:15959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15959)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2cc847475b14e168"></a>
## `bufferevent_get_max_to_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_max_to_write ( struct bufferevent * bev )
```

**Native result:** `ev_ssize_t`.

**Call shape [`bufferevent_get_max_to_write`](../net.lm2#L15981):**

```lm2
net\event\libevent\bufferevent_get_max_to_write(input_bev)
```

**C implementation:** [bufferevent_ratelim.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-915)

Source: [bufferevent.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-935) · [LMX adapter: net.lm2:15959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15959)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6e5f080e43b1b99a"></a>
## `bufferevent_get_openssl_error`

Return the most recent OpenSSL error reported on an SSL bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `ulong`.

```c
EVENT2_EXPORT_SYMBOL unsigned long bufferevent_get_openssl_error ( struct bufferevent * bev )
```

**Native result:** `unsigned long`.

**Call shape [`bufferevent_get_openssl_error`](../net.lm2#L16044):**

```lm2
net\event\libevent\bufferevent_get_openssl_error(input_bev)
```

Source: [bufferevent_ssl.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-124) · [LMX adapter: net.lm2:16038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16038) · [bufferevent_ssl.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-126) · [LMX adapter: net.lm2:16038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16038)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c8f682a6417e9807"></a>
## `bufferevent_get_output`

Returns the output buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent from which to get the evbuffer |

**LMX result type:** `@struct_evbuffer`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * bufferevent_get_output ( struct bufferevent * bufev )
```

**Result:** the evbuffer object for the output buffer

**Call shape [`bufferevent_get_output`](../net.lm2#L16095):**

```lm2
net\event\libevent\bufferevent_get_output(input_bufev)
```

<details>
<summary>Details from the library documentation</summary>

The user MUST NOT set the callback on this buffer.

When filters are being used, the filters need to be manually
triggered if the output buffer was manipulated.

</details>

**C implementation:** [bufferevent.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-430)

Source: [bufferevent.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-439) · [LMX adapter: net.lm2:16081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16081) · [bufferevent.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-452) · [LMX adapter: net.lm2:16081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16081)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_938ebc88556700c2"></a>
## `bufferevent_get_priority`

Return the priority of a bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `const: @struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_get_priority ( const struct bufferevent * bufev )
```

**Native result:** `int`.

**Call shape [`bufferevent_get_priority`](../net.lm2#L15682):**

```lm2
net\event\libevent\bufferevent_get_priority(input_bufev)
```

<details>
<summary>Details from the library documentation</summary>

Only supported for socket bufferevents

</details>

**C implementation:** [bufferevent.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-442)

Source: [bufferevent.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-288) · [LMX adapter: net.lm2:15676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15676) · [bufferevent.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-294) · [LMX adapter: net.lm2:15676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15676)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9dfc9d9b9482b5f5"></a>
## `bufferevent_get_read_limit`

Mostly you don't want to use this function from inside libevent; bufferevent_get_read_max_() is more likely what you want

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_read_limit ( struct bufferevent * bev )
```

**Native result:** `ev_ssize_t`.

**Call shape [`bufferevent_get_read_limit`](../net.lm2#L15988):**

```lm2
net\event\libevent\bufferevent_get_read_limit(input_bev)
```

<a id="worked-capi_9dfc9d9b9482b5f5"></a>
**LMX example · `bufferevent_get_read_limit`**

Collect the inputs of `bufferevent_get_read_limit` in one method description.

```lm2
ReadBuffereventGetReadLimit:
    @net\event\libevent\struct_bufferevent: bev
    return: net\event\libevent\ev_ssize_t
    run:
        return: net\event\libevent\bufferevent_get_read_limit(bev)
```

Calling `run` yields a `ev_ssize_t` value that another method of the same input type can receive.

**C implementation:** [bufferevent_ratelim.c:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-819)

Source: [bufferevent_ratelim.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-816) · [bufferevent.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-915) · [LMX adapter: net.lm2:15959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15959) · [bufferevent.h:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-927) · [LMX adapter: net.lm2:15959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15959)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_18aef42f2e592723"></a>
## `bufferevent_get_token_bucket_cfg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `const: @struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `const: @struct_ev_token_bucket_cfg`.

```c
EVENT2_EXPORT_SYMBOL const struct ev_token_bucket_cfg * bufferevent_get_token_bucket_cfg ( const struct bufferevent * bev )
```

**Native result:** `const struct ev_token_bucket_cfg *`.

**Call shape [`bufferevent_get_token_bucket_cfg`](../net.lm2#L15672):**

```lm2
net\event\libevent\bufferevent_get_token_bucket_cfg(input_bev)
```

**C implementation:** [bufferevent_ratelim.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-925)

Source: [bufferevent.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-938) · [LMX adapter: net.lm2:15667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15667)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8c88fb34c150bcf1"></a>
## `bufferevent_get_underlying`

Returns the underlying bufferevent associated with a bufferevent (if the bufferevent is a wrapper), or NULL if there is no underlying bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_get_underlying ( struct bufferevent * bufev )
```

**Native result:** `struct bufferevent *`.

**Call shape [`bufferevent_get_underlying`](../net.lm2#L16055):**

```lm2
net\event\libevent\bufferevent_get_underlying(input_bufev)
```

**C implementation:** [bufferevent.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-929)

Source: [bufferevent.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-365) · [LMX adapter: net.lm2:16048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16048) · [bufferevent.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-370) · [LMX adapter: net.lm2:16048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16048)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f8bf0b727d8709ac"></a>
## `bufferevent_get_write_limit`

Mostly you don't want to use this function from inside libevent; bufferevent_get_write_max_() is more likely what you want

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_write_limit ( struct bufferevent * bev )
```

**Native result:** `ev_ssize_t`.

**Call shape [`bufferevent_get_write_limit`](../net.lm2#L15995):**

```lm2
net\event\libevent\bufferevent_get_write_limit(input_bev)
```

**C implementation:** [bufferevent_ratelim.c:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-838)

Source: [bufferevent_ratelim.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-835) · [bufferevent.h:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-929) · [LMX adapter: net.lm2:15959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15959)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ffccff559e52d5d3"></a>
## `bufferevent_getcb`

Retrieves the callbacks for a bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent to examine. |
| `readcb_ptr` | `@bufferevent_data_cb` | if readcb_ptr is nonnull, *readcb_ptr is set to the current read callback for the bufferevent. |
| `writecb_ptr` | `@bufferevent_data_cb` | if writecb_ptr is nonnull, *writecb_ptr is set to the current write callback for the bufferevent. |
| `eventcb_ptr` | `@bufferevent_event_cb` | if eventcb_ptr is nonnull, *eventcb_ptr is set to the current event callback for the bufferevent. |
| `cbarg_ptr` | `@@` | if cbarg_ptr is nonnull, *cbarg_ptr is set to the current callback argument for the bufferevent. |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_getcb ( struct bufferevent * bufev , bufferevent_data_cb * readcb_ptr , bufferevent_data_cb * writecb_ptr , bufferevent_event_cb * eventcb_ptr , void * * cbarg_ptr )
```

**Native result:** `void`.

**Call shape [`bufferevent_getcb`](../net.lm2#L12323):**

```lm2
net\event\libevent\bufferevent_getcb(input_bufev input_readcb_ptr input_writecb_ptr input_eventcb_ptr input_cbarg_ptr)
```

<details>
<summary>Details from the library documentation</summary>

see: buffervent_setcb()

</details>

**C implementation:** [bufferevent.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-404)

Source: [bufferevent.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-327) · [LMX adapter: net.lm2:12307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12307) · [bufferevent.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-342) · [LMX adapter: net.lm2:12307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12307)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3f7450a88cd6114f"></a>
## `bufferevent_getfd`

Returns the file descriptor associated with a bufferevent, or -1 if no file descriptor is associated with the bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `evutil_socket_t`.

```c
EVENT2_EXPORT_SYMBOL evutil_socket_t bufferevent_getfd ( struct bufferevent * bufev )
```

**Native result:** `evutil_socket_t`.

**Call shape [`bufferevent_getfd`](../net.lm2#L16066):**

```lm2
net\event\libevent\bufferevent_getfd(input_bufev)
```

**C implementation:** [bufferevent.c:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-880)

Source: [bufferevent.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-358) · [LMX adapter: net.lm2:16059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16059) · [bufferevent.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-363) · [LMX adapter: net.lm2:16059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16059)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_abf062d82d39df6d"></a>
## `bufferevent_getwatermark`

Retrieves the watermarks for read or write events. Returns non-zero if events contains not only EV_READ or EV_WRITE. Returns zero if events equal EV_READ or EV_WRITE

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent to be examined |
| `events` | `short` | EV_READ or EV_WRITE |
| `lowmark` | `@size_t` | receives the lower watermark if not NULL |
| `highmark` | `@size_t` | receives the high watermark if not NULL |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_getwatermark ( struct bufferevent * bufev , short events , size_t * lowmark , size_t * highmark )
```

**Native result:** `int`.

**Call shape [`bufferevent_getwatermark`](../net.lm2#L12509):**

```lm2
net\event\libevent\bufferevent_getwatermark(input_bufev input_events input_lowmark input_highmark)
```

**C implementation:** [bufferevent.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-641)

Source: [bufferevent.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-540) · [LMX adapter: net.lm2:12497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12497) · [bufferevent.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-551) · [LMX adapter: net.lm2:12497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12497)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c0ec99ec19cb6454"></a>
## `bufferevent_incref`

Public interface to manually increase the reference count of a bufferevent this is useful in situations where a user may reference the bufferevent somewhere else (unknown to libevent)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent to increase the refcount on |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_incref ( struct bufferevent * bufev )
```

**Native result:** `void`.

**Call shape [`bufferevent_incref`](../net.lm2#L16132):**

```lm2
net\event\libevent\bufferevent_incref(input_bufev)
```

**C implementation:** [bufferevent.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-815)

Source: [bufferevent.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-569) · [LMX adapter: net.lm2:16120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16120) · [bufferevent.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-578) · [LMX adapter: net.lm2:16120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16120)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f2aca39eb986df91"></a>
## `bufferevent_lock`

Acquire the lock on a bufferevent. Has no effect if locking was not enabled with BEV_OPT_THREADSAFE.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_lock ( struct bufferevent * bufev )
```

**Native result:** `void`.

**Call shape [`bufferevent_lock`](../net.lm2#L16138):**

```lm2
net\event\libevent\bufferevent_lock(input_bufev)
```

<details>
<summary>Details from the library documentation</summary>

For use by user programs only; internally, we should be calling
either bufferevent_incref_and_lock_(), or BEV_LOCK.

</details>

**C implementation:** [bufferevent.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-1027)

Source: [bufferevent.c:1024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-1024) · [bufferevent.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-554) · [LMX adapter: net.lm2:16120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16120) · [bufferevent.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-559) · [LMX adapter: net.lm2:16120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16120)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b5c49ff44eb2cf5e"></a>
## `bufferevent_new`

Create a new bufferevent for an fd.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `evutil_socket_t` | the file descriptor from which data is read and written to. This file descriptor is not allowed to be a pipe(2). |
| `readcb` | `evbuffercb` | callback to invoke when there is data to be read, or NULL if no callback is desired |
| `writecb` | `evbuffercb` | callback to invoke when the file descriptor is ready for writing, or NULL if no callback is desired |
| `errorcb` | `everrorcb` | callback to invoke when there is an error on the file descriptor |
| `cbarg` | `@` | an argument that will be supplied to each of the callbacks (readcb, writecb, and errorcb) |

**LMX result type:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_new ( evutil_socket_t fd , evbuffercb readcb , evbuffercb writecb , everrorcb errorcb , void * cbarg )
```

**Result:** a pointer to a newly allocated bufferevent struct, or NULL if an
error occurred

**Call shape [`bufferevent_new`](../net.lm2#L11731):**

```lm2
net\event\libevent\bufferevent_new(input_fd input_readcb input_writecb input_errorcb input_cbarg)
```

<details>
<summary>Details from the library documentation</summary>

This function is deprecated.  Use bufferevent_socket_new and
bufferevent_set_callbacks instead.

Libevent provides an abstraction on top of the regular event callbacks.
This abstraction is called a buffered event.  A buffered event provides
input and output buffers that get filled and drained automatically.  The
user of a buffered event no longer deals directly with the I/O, but
instead is reading from input and writing to output buffers.

Once initialized, the bufferevent structure can be used repeatedly with
bufferevent_enable() and bufferevent_disable().

When read enabled the bufferevent will try to read from the file descriptor
and call the read callback.  The write callback is executed whenever the
output buffer is drained below the write low watermark, which is 0 by
default.

If multiple bases are in use, bufferevent_base_set() must be called before
enabling the bufferevent for the first time.

deprecated: This function is deprecated because it uses the current
event base, and as such can be error prone for multithreaded programs.
Use bufferevent_socket_new() instead.

see: bufferevent_base_set(), bufferevent_free()

</details>

**C implementation:** [bufferevent_sock.c:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-559)

Source: [bufferevent_compat.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_compat.h&lang=en#line-36) · [LMX adapter: net.lm2:11715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11715) · [bufferevent_compat.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_compat.h&lang=en#line-78) · [LMX adapter: net.lm2:11715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11715)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b4b139712bbbdbb8"></a>
## `bufferevent_openssl_filter_new`

Create a new SSL bufferevent to send its data over another bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | An event_base to use to detect reading and writing.  It must also be the base for the underlying bufferevent. |
| `underlying` | `@struct_bufferevent` | A socket to use for this SSL |
| `ssl` | `@struct_ssl_st` | A SSL* object from openssl. |
| `state` | `enum_bufferevent_ssl_state` | The current state of the SSL connection |
| `options` | `int` | One or more bufferevent_options |

**LMX result type:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_openssl_filter_new ( struct event_base * base , struct bufferevent * underlying , struct ssl_st * ssl , enum bufferevent_ssl_state state , int options )
```

**Result:** A new bufferevent on success, or NULL on failure

**Call shape [`bufferevent_openssl_filter_new`](../net.lm2#L14126):**

```lm2
net\event\libevent\bufferevent_openssl_filter_new(input_base input_underlying input_ssl input_state input_options)
```

Source: [bufferevent_ssl.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-56) · [LMX adapter: net.lm2:14110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14110) · [bufferevent_ssl.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-69) · [LMX adapter: net.lm2:14110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14110)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_39a3f257e34dbd57"></a>
## `bufferevent_openssl_get_allow_dirty_shutdown`

Control how to report dirty SSL shutdowns.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_openssl_get_allow_dirty_shutdown ( struct bufferevent * bev )
```

**Native result:** `int`.

**Call shape [`bufferevent_openssl_get_allow_dirty_shutdown`](../net.lm2#L16005):**

```lm2
net\event\libevent\bufferevent_openssl_get_allow_dirty_shutdown(input_bev)
```

<details>
<summary>Details from the library documentation</summary>

If the peer (or the network, or an attacker) closes the TCP
connection before closing the SSL channel, and the protocol is SSL >= v3,
this is a "dirty" shutdown.  If allow_dirty_shutdown is 0 (default),
this is reported as BEV_EVENT_ERROR.

If instead allow_dirty_shutdown=1, a dirty shutdown is reported as
BEV_EVENT_EOF.

(Note that if the protocol is < SSLv3, you will always receive
BEV_EVENT_EOF, since SSL 2 and earlier cannot distinguish a secure
connection close from a dirty one.  This is one reason (among many)
not to use SSL 2.)

</details>

Source: [bufferevent_ssl.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-93) · [LMX adapter: net.lm2:15999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15999) · [bufferevent_ssl.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-110) · [LMX adapter: net.lm2:15999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15999)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cb8dd7f1d0e8c25e"></a>
## `bufferevent_openssl_get_ssl`

Return the underlying openssl SSL * object for an SSL bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `@struct_ssl_st`.

```c
EVENT2_EXPORT_SYMBOL struct ssl_st * bufferevent_openssl_get_ssl ( struct bufferevent * bufev )
```

**Native result:** `struct ssl_st *`.

**Call shape [`bufferevent_openssl_get_ssl`](../net.lm2#L16105):**

```lm2
net\event\libevent\bufferevent_openssl_get_ssl(input_bufev)
```

Source: [bufferevent_ssl.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-115) · [LMX adapter: net.lm2:16099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16099) · [bufferevent_ssl.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-118) · [LMX adapter: net.lm2:16099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16099)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_706283a598bf318c"></a>
## `bufferevent_openssl_set_allow_dirty_shutdown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |
| `allow_dirty_shutdown` | `int` | Whether to treat TLS closure without close-notify as an ordinary shutdown. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_openssl_set_allow_dirty_shutdown ( struct bufferevent * bev , int allow_dirty_shutdown )
```

**Native result:** `void`.

**Call shape [`bufferevent_openssl_set_allow_dirty_shutdown`](../net.lm2#L12196):**

```lm2
net\event\libevent\bufferevent_openssl_set_allow_dirty_shutdown(input_bev input_allow_dirty_shutdown)
```

Source: [bufferevent_ssl.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-112) · [LMX adapter: net.lm2:12190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12190)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f7092a1ab731d29a"></a>
## `bufferevent_openssl_socket_new`

Create a new SSL bufferevent to send its data over an SSL * on a socket.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | An event_base to use to detect reading and writing |
| `fd` | `evutil_socket_t` | A socket to use for this SSL |
| `ssl` | `@struct_ssl_st` | A SSL* object from openssl. |
| `state` | `enum_bufferevent_ssl_state` | The current state of the SSL connection |
| `options` | `int` | One or more bufferevent_options |

**LMX result type:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_openssl_socket_new ( struct event_base * base , evutil_socket_t fd , struct ssl_st * ssl , enum bufferevent_ssl_state state , int options )
```

**Result:** A new bufferevent on success, or NULL on failure.

**Call shape [`bufferevent_openssl_socket_new`](../net.lm2#L13915):**

```lm2
net\event\libevent\bufferevent_openssl_socket_new(input_base input_fd input_ssl input_state input_options)
```

Source: [bufferevent_ssl.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-75) · [LMX adapter: net.lm2:13900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13900) · [bufferevent_ssl.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-87) · [LMX adapter: net.lm2:13900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13900)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6736d7c14271b3c2"></a>
## `bufferevent_pair_get_partner`

Given one bufferevent returned by bufferevent_pair_new(), returns the other one if it still exists. Otherwise returns NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_pair_get_partner ( struct bufferevent * bev )
```

**Native result:** `struct bufferevent *`.

**Call shape [`bufferevent_pair_get_partner`](../net.lm2#L15955):**

```lm2
net\event\libevent\bufferevent_pair_get_partner(input_bev)
```

**C implementation:** [bufferevent_pair.c:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_pair.c&lang=en#line-340)

Source: [bufferevent.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-744) · [LMX adapter: net.lm2:15948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15948) · [bufferevent.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-749) · [LMX adapter: net.lm2:15948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15948)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d20dd404394b1e79"></a>
## `bufferevent_pair_new`

Allocate a pair of linked bufferevents. The bufferevents behave as would two bufferevent_sock instances connected to opposite ends of a socketpair(), except that no internal socketpair is allocated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | The event base to associate with the socketpair. |
| `options` | `int` | A set of options for this bufferevent |
| `pair` | `@[]@struct_bufferevent` | A pointer to an array to hold the two new bufferevent objects. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_pair_new ( struct event_base * base , int options , struct bufferevent * pair [ 2 ] )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`bufferevent_pair_new`](../net.lm2#L14034):**

```lm2
net\event\libevent\bufferevent_pair_new(input_base input_options input_pair)
```

**C implementation:** [bufferevent_pair.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_pair.c&lang=en#line-115)

Source: [bufferevent.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-730) · [LMX adapter: net.lm2:14022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14022) · [bufferevent.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-741) · [LMX adapter: net.lm2:14022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14022)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eeec07cfb0a8e9e3"></a>
## `bufferevent_priority_set`

Assign a priority to a bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | a bufferevent struct |
| `pri` | `int` | the priority to be assigned |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_priority_set ( struct bufferevent * bufev , int pri )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`bufferevent_priority_set`](../net.lm2#L12209):**

```lm2
net\event\libevent\bufferevent_priority_set(input_bufev input_pri)
```

<details>
<summary>Details from the library documentation</summary>

Only supported for socket bufferevents.

XXXX Should non-socket bufferevents support this?

</details>

**C implementation:** [bufferevent_sock.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-654)

Source: [bufferevent_sock.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-652) · [bufferevent.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-276) · [LMX adapter: net.lm2:12200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12200) · [bufferevent.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-286) · [LMX adapter: net.lm2:12200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12200)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ba3dba401b5d422a"></a>
## `bufferevent_rate_limit_group_decrement_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_bufferevent_rate_limit_group` | Shared bandwidth group tracking read/write token budgets and totals across its buffered connections. † |
| `arg2` | `ev_ssize_t` | Number of bytes to deduct from the selected read/write token budget. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_rate_limit_group_decrement_read ( struct bufferevent_rate_limit_group * , ev_ssize_t )
```

**Native result:** `int`.

**Call shape [`bufferevent_rate_limit_group_decrement_read`](../net.lm2#L12235):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_decrement_read(input_arg1 input_arg2)
```

**C implementation:** [bufferevent_ratelim.c:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1025)

Source: [bufferevent.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-977) · [LMX adapter: net.lm2:12227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12227) · [bufferevent.h:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-991) · [LMX adapter: net.lm2:12227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12227) · [bufferevent_ratelim.c:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1025)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9855b531485b6d51"></a>
## `bufferevent_rate_limit_group_decrement_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_bufferevent_rate_limit_group` | Shared bandwidth group tracking read/write token budgets and totals across its buffered connections. † |
| `arg2` | `ev_ssize_t` | Number of bytes to deduct from the selected read/write token budget. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_rate_limit_group_decrement_write ( struct bufferevent_rate_limit_group * , ev_ssize_t )
```

**Native result:** `int`.

**Call shape [`bufferevent_rate_limit_group_decrement_write`](../net.lm2#L12242):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_decrement_write(input_arg1 input_arg2)
```

**C implementation:** [bufferevent_ratelim.c:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1045)

Source: [bufferevent.h:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-994) · [LMX adapter: net.lm2:12227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12227) · [bufferevent_ratelim.c:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1045)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d2ba573208e512e2"></a>
## `bufferevent_rate_limit_group_free`

Free a rate-limiting group. The group must have no members when this function is called.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_bufferevent_rate_limit_group` | Shared bandwidth group tracking read/write token budgets and totals across its buffered connections. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_rate_limit_group_free ( struct bufferevent_rate_limit_group * )
```

**Native result:** `void`.

**Call shape [`bufferevent_rate_limit_group_free`](../net.lm2#L16175):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_free(input_arg1)
```

**C implementation:** [bufferevent_ratelim.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-724)

Source: [bufferevent.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-862) · [LMX adapter: net.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16169) · [bufferevent.h:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-867) · [LMX adapter: net.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16169) · [bufferevent_ratelim.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-724)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2988151a202248ce"></a>
## `bufferevent_rate_limit_group_get_read_limit`

Mostly you don't want to use this function from inside libevent; bufferevent_get_read_max_() is more likely what you want

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_bufferevent_rate_limit_group` | Shared bandwidth group tracking read/write token budgets and totals across its buffered connections. † |

**LMX result type:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_rate_limit_group_get_read_limit ( struct bufferevent_rate_limit_group * )
```

**Native result:** `ev_ssize_t`.

**Call shape [`bufferevent_rate_limit_group_get_read_limit`](../net.lm2#L16157):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_get_read_limit(input_arg1)
```

**C implementation:** [bufferevent_ratelim.c:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-945)

Source: [bufferevent_ratelim.c:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-942) · [bufferevent.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-940) · [LMX adapter: net.lm2:16149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16149) · [bufferevent.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-950) · [LMX adapter: net.lm2:16149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16149) · [bufferevent_ratelim.c:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-945)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2d1d8f3645de34db"></a>
## `bufferevent_rate_limit_group_get_totals`

Inspect the total bytes read/written on a group.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `grp` | `@struct_bufferevent_rate_limit_group` | Shared bandwidth group tracking read/write token budgets and totals across its buffered connections. † |
| `total_read_out` | `@ev_uint64_t` | Receives the cumulative number of bytes read by the rate-limit group. † |
| `total_written_out` | `@ev_uint64_t` | Receives the cumulative number of bytes written by the rate-limit group. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_rate_limit_group_get_totals ( struct bufferevent_rate_limit_group * grp , ev_uint64_t * total_read_out , ev_uint64_t * total_written_out )
```

**Native result:** `void`.

**Call shape [`bufferevent_rate_limit_group_get_totals`](../net.lm2#L12271):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_get_totals(input_grp input_total_read_out input_total_written_out)
```

<details>
<summary>Details from the library documentation</summary>

Set the variable pointed to by total_read_out to the total number of bytes
ever read on grp, and the variable pointed to by total_written_out to the
total number of bytes ever written on grp.

</details>

**C implementation:** [bufferevent_ratelim.c:1065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1065)

Source: [bufferevent.h:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-999) · [LMX adapter: net.lm2:12262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12262) · [bufferevent.h:1006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-1006) · [LMX adapter: net.lm2:12262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12262)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_98dcb7b8fada4f17"></a>
## `bufferevent_rate_limit_group_get_write_limit`

Mostly you don't want to use this function from inside libevent; bufferevent_get_write_max_() is more likely what you want.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_bufferevent_rate_limit_group` | Shared bandwidth group tracking read/write token budgets and totals across its buffered connections. † |

**LMX result type:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_rate_limit_group_get_write_limit ( struct bufferevent_rate_limit_group * )
```

**Native result:** `ev_ssize_t`.

**Call shape [`bufferevent_rate_limit_group_get_write_limit`](../net.lm2#L16165):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_get_write_limit(input_arg1)
```

**C implementation:** [bufferevent_ratelim.c:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-958)

Source: [bufferevent_ratelim.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-955) · [bufferevent.h:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-953) · [LMX adapter: net.lm2:16149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16149) · [bufferevent_ratelim.c:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-958)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9b173be54831dae7"></a>
## `bufferevent_rate_limit_group_new`

Create a new rate-limit group for bufferevents. A rate-limit group constrains the maximum number of bytes sent and received, in toto, by all of its bufferevents.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | An event_base to run any necessary timeouts for the group. Note that all bufferevents in the group do not necessarily need to share this event_base. |
| `cfg` | `const: @struct_ev_token_bucket_cfg` | The rate-limit for this group.  Note that all rate-limits hare are currently best-effort: future versions of Libevent may implement them more tightly.  Note also that only some bufferevent types currently respect rate-limiting. They are: socket-based bufferevents (normal and IOCP-based), and SSL-based bufferevents. |

**LMX result type:** `@struct_bufferevent_rate_limit_group`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent_rate_limit_group * bufferevent_rate_limit_group_new ( struct event_base * base , const struct ev_token_bucket_cfg * cfg )
```

**Native result:** `struct bufferevent_rate_limit_group *`.

**Call shape [`bufferevent_rate_limit_group_new`](../net.lm2#L14064):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_new(input_base input_cfg)
```

**C implementation:** [bufferevent_ratelim.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-638)

Source: [bufferevent.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-811) · [LMX adapter: net.lm2:14051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14051) · [bufferevent.h:829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-829) · [LMX adapter: net.lm2:14051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14051)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9a7bf1a6e7778e83"></a>
## `bufferevent_rate_limit_group_reset_totals`

Reset the total bytes read/written on a group.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `grp` | `@struct_bufferevent_rate_limit_group` | Shared bandwidth group tracking read/write token budgets and totals across its buffered connections. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_rate_limit_group_reset_totals ( struct bufferevent_rate_limit_group * grp )
```

**Native result:** `void`.

**Call shape [`bufferevent_rate_limit_group_reset_totals`](../net.lm2#L16185):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_reset_totals(input_grp)
```

<details>
<summary>Details from the library documentation</summary>

Reset the number of bytes read or written on grp as given by
bufferevent_rate_limit_group_reset_totals().

</details>

**C implementation:** [bufferevent_ratelim.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-1076)

Source: [bufferevent.h:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-1010) · [LMX adapter: net.lm2:16179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16179) · [bufferevent.h:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-1017) · [LMX adapter: net.lm2:16179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16179)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_410138064b821df8"></a>
## `bufferevent_rate_limit_group_set_cfg`

Change the rate-limiting settings for a given rate-limiting group.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_bufferevent_rate_limit_group` | Shared bandwidth group tracking read/write token budgets and totals across its buffered connections. † |
| `arg2` | `const: @struct_ev_token_bucket_cfg` | Token-bucket configuration with read/write rates, burst limits and replenishment interval. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_rate_limit_group_set_cfg ( struct bufferevent_rate_limit_group * , const struct ev_token_bucket_cfg * )
```

**Native result:** `int`.

**Call shape [`bufferevent_rate_limit_group_set_cfg`](../net.lm2#L12257):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_set_cfg(input_arg1 input_arg2)
```

<details>
<summary>Details from the library documentation</summary>

Return 0 on success, -1 on failure.

</details>

**C implementation:** [bufferevent_ratelim.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-672)

Source: [bufferevent.h:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-832) · [LMX adapter: net.lm2:12247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12247) · [bufferevent.h:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-838) · [LMX adapter: net.lm2:12247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12247) · [bufferevent_ratelim.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-672)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9ac10ff53b989e93"></a>
## `bufferevent_rate_limit_group_set_min_share`

Change the smallest quantum we're willing to allocate to any single bufferevent in a group for reading or writing at a time.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_bufferevent_rate_limit_group` | Shared bandwidth group tracking read/write token budgets and totals across its buffered connections. † |
| `arg2` | `size_t` | Minimum per-connection bandwidth share within the rate-limit group, in bytes. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_rate_limit_group_set_min_share ( struct bufferevent_rate_limit_group * , size_t )
```

**Native result:** `int`.

**Call shape [`bufferevent_rate_limit_group_set_min_share`](../net.lm2#L12286):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_set_min_share(input_arg1 input_arg2)
```

<details>
<summary>Details from the library documentation</summary>

The rationale is that, because of TCP/IP protocol overheads and kernel
behavior, if a rate-limiting group is so tight on bandwidth that you're
only willing to send 1 byte per tick per bufferevent, you might instead
want to batch up the reads and writes so that you send N bytes per
1/N of the bufferevents (chosen at random) each tick, so you still wind
up send 1 byte per tick per bufferevent on average, but you don't send
so many tiny packets.

The default min-share is currently 64 bytes.

Returns 0 on success, -1 on failure.

</details>

**C implementation:** [bufferevent_ratelim.c:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-703)

Source: [bufferevent.h:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-842) · [LMX adapter: net.lm2:12276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12276) · [bufferevent.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-859) · [LMX adapter: net.lm2:12276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12276) · [bufferevent_ratelim.c:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-703)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_32316a48b363b8eb"></a>
## `bufferevent_read`

Read data from a bufferevent buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent to be read from |
| `data` | `@` | pointer to a buffer that will store the data |
| `size` | `size_t` | the size of the data buffer, in bytes |

**LMX result type:** `size_t`.

```c
EVENT2_EXPORT_SYMBOL size_t bufferevent_read ( struct bufferevent * bufev , void * data , size_t size )
```

**Result:** the amount of data read, in bytes.

**Call shape [`bufferevent_read`](../net.lm2#L12302):**

```lm2
net\event\libevent\bufferevent_read(input_bufev input_data input_size)
```

<details>
<summary>Details from the library documentation</summary>

The bufferevent_read() function is used to read data from the input buffer.

</details>

**C implementation:** [bufferevent.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-470)

Source: [bufferevent.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-403) · [LMX adapter: net.lm2:12291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12291) · [bufferevent.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-414) · [LMX adapter: net.lm2:12291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12291)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5065598a6f4c2f37"></a>
## `bufferevent_read_buffer`

Read data from a bufferevent buffer into an evbuffer. This avoids memory copies.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent to be read from |
| `buf` | `@struct_evbuffer` | the evbuffer to which to add data |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_read_buffer ( struct bufferevent * bufev , struct evbuffer * buf )
```

**Result:** 0 if successful, or -1 if an error occurred.

**Call shape [`bufferevent_read_buffer`](../net.lm2#L12397):**

```lm2
net\event\libevent\bufferevent_read_buffer(input_bufev input_buf)
```

**C implementation:** [bufferevent.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-476)

Source: [bufferevent.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-416) · [LMX adapter: net.lm2:12388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12388) · [bufferevent.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-425) · [LMX adapter: net.lm2:12388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12388)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6b6df8553b0a1abe"></a>
## `bufferevent_remove_from_rate_limit_group`

Remove 'bev' from its current rate-limit group (if any).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_remove_from_rate_limit_group ( struct bufferevent * bev )
```

**Native result:** `int`.

**Call shape [`bufferevent_remove_from_rate_limit_group`](../net.lm2#L16011):**

```lm2
net\event\libevent\bufferevent_remove_from_rate_limit_group(input_bev)
```

**C implementation:** [bufferevent_ratelim.c:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-781)

Source: [bufferevent.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-883) · [LMX adapter: net.lm2:15999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15999) · [bufferevent.h:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-885) · [LMX adapter: net.lm2:15999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15999)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_52506e8a1ad8b7a1"></a>
## `bufferevent_set_max_single_read`

Set the size limit for single read operation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |
| `size` | `size_t` | Maximum bytes handled by one underlying read/write operation. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_set_max_single_read ( struct bufferevent * bev , size_t size )
```

**Native result:** `int`.

**Call shape [`bufferevent_set_max_single_read`](../net.lm2#L12537):**

```lm2
net\event\libevent\bufferevent_set_max_single_read(input_bev input_size)
```

<details>
<summary>Details from the library documentation</summary>

Set to 0 for a reasonable default.

Return 0 on success and -1 on failure.

</details>

**C implementation:** [bufferevent_ratelim.c:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-855)

Source: [bufferevent.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-887) · [LMX adapter: net.lm2:12529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12529) · [bufferevent.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-895) · [LMX adapter: net.lm2:12529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12529)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_30e01e461c606b03"></a>
## `bufferevent_set_max_single_write`

Set the size limit for single write operation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |
| `size` | `size_t` | Maximum bytes handled by one underlying read/write operation. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_set_max_single_write ( struct bufferevent * bev , size_t size )
```

**Native result:** `int`.

**Call shape [`bufferevent_set_max_single_write`](../net.lm2#L12544):**

```lm2
net\event\libevent\bufferevent_set_max_single_write(input_bev input_size)
```

<details>
<summary>Details from the library documentation</summary>

Set to 0 for a reasonable default.

Return 0 on success and -1 on failure.

</details>

**C implementation:** [bufferevent_ratelim.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-869)

Source: [bufferevent.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-897) · [LMX adapter: net.lm2:12529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12529) · [bufferevent.h:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-905) · [LMX adapter: net.lm2:12529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12529)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4cf86460fae63aa9"></a>
## `bufferevent_set_rate_limit`

Set the rate-limit of a the bufferevent 'bev' to the one specified in 'cfg'. If 'cfg' is NULL, disable any per-bufferevent rate-limiting on 'bev'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |
| `cfg` | `@struct_ev_token_bucket_cfg` | Token-bucket configuration with read/write rates, burst limits and replenishment interval. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_set_rate_limit ( struct bufferevent * bev , struct ev_token_bucket_cfg * cfg )
```

**Native result:** `int`.

**Call shape [`bufferevent_set_rate_limit`](../net.lm2#L12383):**

```lm2
net\event\libevent\bufferevent_set_rate_limit(input_bev input_cfg)
```

<details>
<summary>Details from the library documentation</summary>

Note that only some bufferevent types currently respect rate-limiting.
They are: socket-based bufferevents (normal and IOCP-based), and SSL-based
bufferevents.

Return 0 on success, -1 on failure.

</details>

**C implementation:** [bufferevent_ratelim.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-560)

Source: [bufferevent.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-796) · [LMX adapter: net.lm2:12373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12373) · [bufferevent.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-808) · [LMX adapter: net.lm2:12373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12373)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d86936f97c63cd68"></a>
## `bufferevent_set_timeouts`

Set the read and write timeout for a bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent to be modified |
| `timeout_read` | `const: @struct_timeval` | the read timeout, or NULL |
| `timeout_write` | `const: @struct_timeval` | the write timeout, or NULL |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_set_timeouts ( struct bufferevent * bufev , const struct timeval * timeout_read , const struct timeval * timeout_write )
```

**Native result:** `int`.

**Call shape [`bufferevent_set_timeouts`](../net.lm2#L12353):**

```lm2
net\event\libevent\bufferevent_set_timeouts(input_bufev input_timeout_read input_timeout_write)
```

<details>
<summary>Details from the library documentation</summary>

A bufferevent's timeout will fire the first time that the indicated
amount of time has elapsed since a successful read or write operation,
during which the bufferevent was trying to read or write.

(In other words, if reading or writing is disabled, or if the
bufferevent's read or write operation has been suspended because
there's no data to write, or not enough bandwidth, or so on, the
timeout isn't active.  The timeout only becomes active when we we're
willing to actually read or write.)

Calling bufferevent_enable or setting a timeout for a bufferevent
whose timeout is already pending resets its timeout.

If the timeout elapses, the corresponding operation (EV_READ or
EV_WRITE) becomes disabled until you re-enable it again.  The
bufferevent's event callback is called with the
BEV_EVENT_TIMEOUT|BEV_EVENT_READING or
BEV_EVENT_TIMEOUT|BEV_EVENT_WRITING.

</details>

**C implementation:** [bufferevent.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-506)

Source: [bufferevent.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-485) · [LMX adapter: net.lm2:12344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12344) · [bufferevent.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-512) · [LMX adapter: net.lm2:12344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12344)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e2ca9b661a28719e"></a>
## `bufferevent_setcb`

Changes the callbacks for a bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent object for which to change callbacks |
| `readcb` | `bufferevent_data_cb` | callback to invoke when there is data to be read, or NULL if no callback is desired |
| `writecb` | `bufferevent_data_cb` | callback to invoke when the file descriptor is ready for writing, or NULL if no callback is desired |
| `eventcb` | `bufferevent_event_cb` | callback to invoke when there is an event on the file descriptor |
| `cbarg` | `@` | an argument that will be supplied to each of the callbacks (readcb, writecb, and errorcb) |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_setcb ( struct bufferevent * bufev , bufferevent_data_cb readcb , bufferevent_data_cb writecb , bufferevent_event_cb eventcb , void * cbarg )
```

**Native result:** `void`.

**Call shape [`bufferevent_setcb`](../net.lm2#L12117):**

```lm2
net\event\libevent\bufferevent_setcb(input_bufev input_readcb input_writecb input_eventcb input_cbarg)
```

<details>
<summary>Details from the library documentation</summary>

see: bufferevent_new()

</details>

**C implementation:** [bufferevent.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-389)

Source: [bufferevent.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-308) · [LMX adapter: net.lm2:12103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12103) · [bufferevent.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-323) · [LMX adapter: net.lm2:12103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12103)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5075b5a423cec1ec"></a>
## `bufferevent_setfd`

Changes the file descriptor on which the bufferevent operates. Not supported for all bufferevent types.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent object for which to change the file descriptor |
| `fd` | `evutil_socket_t` | the file descriptor to operate on |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_setfd ( struct bufferevent * bufev , evutil_socket_t fd )
```

**Native result:** `int`.

**Call shape [`bufferevent_setfd`](../net.lm2#L12185):**

```lm2
net\event\libevent\bufferevent_setfd(input_bufev input_fd)
```

**C implementation:** [bufferevent.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-865)

Source: [bufferevent.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-348) · [LMX adapter: net.lm2:12177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12177) · [bufferevent.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-356) · [LMX adapter: net.lm2:12177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12177)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_257869a5b452b88e"></a>
## `bufferevent_settimeout`

Set the read and write timeout for a buffered event.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent to be modified |
| `timeout_read` | `int` | the read timeout |
| `timeout_write` | `int` | the write timeout |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_settimeout ( struct bufferevent * bufev , int timeout_read , int timeout_write )
```

**Native result:** `void`.

**Call shape [`bufferevent_settimeout`](../net.lm2#L12222):**

```lm2
net\event\libevent\bufferevent_settimeout(input_bufev input_timeout_read input_timeout_write)
```

<details>
<summary>Details from the library documentation</summary>

Obsolete; use bufferevent_set_timeouts

</details>

**C implementation:** [bufferevent.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-533)

Source: [bufferevent.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-531) · [bufferevent_compat.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_compat.h&lang=en#line-82) · [LMX adapter: net.lm2:12214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12214) · [bufferevent_compat.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_compat.h&lang=en#line-90) · [LMX adapter: net.lm2:12214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12214)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8544342c0102e0ac"></a>
## `bufferevent_setwatermark`

Sets the watermarks for read and write events.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent to be modified |
| `events` | `short` | EV_READ, EV_WRITE or both |
| `lowmark` | `size_t` | the lower watermark to set |
| `highmark` | `size_t` | the high watermark to set |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_setwatermark ( struct bufferevent * bufev , short events , size_t lowmark , size_t highmark )
```

**Native result:** `void`.

**Call shape [`bufferevent_setwatermark`](../net.lm2#L12524):**

```lm2
net\event\libevent\bufferevent_setwatermark(input_bufev input_events input_lowmark input_highmark)
```

<details>
<summary>Details from the library documentation</summary>

On input, a bufferevent does not invoke the user read callback unless
there is at least low watermark data in the buffer.	If the read buffer
is beyond the high watermark, the bufferevent stops reading from the network.
But be aware that bufferevent input/read buffer can overrun high watermark
limit (typical example is openssl bufferevent), so you should not relay in
this.

On output, the user write callback is invoked whenever the buffered data
falls below the low watermark.  Filters that write to this bufev will try
not to write more bytes to this buffer than the high watermark would allow,
except when flushing.

Sets the water marks

</details>

**C implementation:** [bufferevent.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-594)

Source: [bufferevent.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-589) · [bufferevent.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-515) · [LMX adapter: net.lm2:12514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12514) · [bufferevent.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-537) · [LMX adapter: net.lm2:12514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12514)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8e11c81fc875ce47"></a>
## `bufferevent_socket_connect`

Launch a connect() attempt with a socket-based bufferevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |
| `arg2` | `const: @struct_sockaddr` | Remote socket address for the buffered connection. † |
| `arg3` | `int` | Size of the supplied socket-address structure in bytes. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_socket_connect ( struct bufferevent * , const struct sockaddr * , int )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`bufferevent_socket_connect`](../net.lm2#L12339):**

```lm2
net\event\libevent\bufferevent_socket_connect(input_arg1 input_arg2 input_arg3)
```

<details>
<summary>Details from the library documentation</summary>

When the connect succeeds, the eventcb will be invoked with
BEV_EVENT_CONNECTED set.

If the bufferevent does not already have a socket set, we allocate a new
socket here and make it nonblocking before we begin.

If no address is provided, we assume that the socket is already connecting,
and configure the bufferevent so that a BEV_EVENT_CONNECTED event will be
yielded when it is done connecting.

</details>

**C implementation:** [bufferevent_sock.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-384)

Source: [bufferevent.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-192) · [LMX adapter: net.lm2:12328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12328) · [bufferevent.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-212) · [LMX adapter: net.lm2:12328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12328) · [bufferevent_sock.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-384)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_af1c99d06144c004"></a>
## `bufferevent_socket_connect_hostname`

Resolve the hostname 'hostname' and connect to it as with bufferevent_socket_connect().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |
| `arg2` | `@struct_evdns_base` | Asynchronous DNS resolver context. † |
| `arg3` | `int` | Address family requested for hostname resolution. † |
| `arg4` | `const: @char` | Host name or network address of the peer. † |
| `arg5` | `int` | Network port number for the endpoint. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_socket_connect_hostname ( struct bufferevent * , struct evdns_base * , int , const char * , int )
```

**Result:** 0 if successful, -1 on failure.

Recognized hostname formats are:

www.example.com	(hostname)
1.2.3.4		(ipv4address)
::1		(ipv6address)
[::1]		([ipv6address])

Performance note: If you do not provide an evdns_base, this function
may block while it waits for a DNS response.	 This is probably not
what you want.

**Call shape [`bufferevent_socket_connect_hostname`](../net.lm2#L12427):**

```lm2
net\event\libevent\bufferevent_socket_connect_hostname(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**C implementation:** [bufferevent_sock.c:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-501)

Source: [bufferevent.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-215) · [LMX adapter: net.lm2:12410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12410) · [bufferevent.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-242) · [LMX adapter: net.lm2:12410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12410) · [bufferevent_sock.c:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-501)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_efd64d25a278d60a"></a>
## `bufferevent_socket_get_dns_error`

Return the error code for the last failed DNS lookup attempt made by bufferevent_socket_connect_hostname().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | The bufferevent object. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_socket_get_dns_error ( struct bufferevent * bev )
```

**Result:** DNS error code.

**Call shape [`bufferevent_socket_get_dns_error`](../net.lm2#L16018):**

```lm2
net\event\libevent\bufferevent_socket_get_dns_error(input_bev)
```

<details>
<summary>Details from the library documentation</summary>

see: evutil_gai_strerror()

</details>

**C implementation:** [bufferevent_sock.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-535)

Source: [bufferevent.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-245) · [LMX adapter: net.lm2:15999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15999) · [bufferevent.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-254) · [LMX adapter: net.lm2:15999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15999)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_51690e70e7eca968"></a>
## `bufferevent_socket_new`

Create a new socket bufferevent over an existing socket.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | the event base to associate with the new bufferevent. |
| `fd` | `evutil_socket_t` | the file descriptor from which data is read and written to. This file descriptor is not allowed to be a pipe(2). It is safe to set the fd to -1, so long as you later set it with bufferevent_setfd or bufferevent_socket_connect(). |
| `options` | `int` | Zero or more BEV_OPT_* flags |

**LMX result type:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_socket_new ( struct event_base * base , evutil_socket_t fd , int options )
```

**Result:** a pointer to a newly allocated bufferevent struct, or NULL if an
error occurred

**Call shape [`bufferevent_socket_new`](../net.lm2#L13875):**

```lm2
net\event\libevent\bufferevent_socket_new(input_base input_fd input_options)
```

<details>
<summary>Details from the library documentation</summary>

see: bufferevent_free()

</details>

**C implementation:** [bufferevent_sock.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=en#line-348)

Source: [bufferevent.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-176) · [LMX adapter: net.lm2:13862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13862) · [bufferevent.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-190) · [LMX adapter: net.lm2:13862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13862)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4c97194268e08c2e"></a>
## `bufferevent_ssl_renegotiate`

Tells a bufferevent to begin SSL renegotiation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_ssl_renegotiate ( struct bufferevent * bev )
```

**Native result:** `int`.

**Call shape [`bufferevent_ssl_renegotiate`](../net.lm2#L16024):**

```lm2
net\event\libevent\bufferevent_ssl_renegotiate(input_bev)
```

Source: [bufferevent_ssl.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-120) · [LMX adapter: net.lm2:15999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15999) · [bufferevent_ssl.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=en#line-122) · [LMX adapter: net.lm2:15999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15999)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_142aef84ecf6949d"></a>
## `bufferevent_trigger`

Triggers bufferevent data callbacks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent object |
| `iotype` | `short` | either EV_READ or EV_WRITE or both. |
| `options` | `int` | Callback-trigger options, including deferred invocation where selected. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_trigger ( struct bufferevent * bufev , short iotype , int options )
```

**Native result:** `void`.

**Call shape [`bufferevent_trigger`](../net.lm2#L12479):**

```lm2
net\event\libevent\bufferevent_trigger(input_bufev input_iotype input_options)
```

<details>
<summary>Details from the library documentation</summary>

The function will honor watermarks unless options contain
BEV_TRIG_IGNORE_WATERMARKS. If the options contain BEV_OPT_DEFER_CALLBACKS,
the callbacks are deferred.

</details>

**C implementation:** [bufferevent.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-277)

Source: [bufferevent.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-637) · [LMX adapter: net.lm2:12470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12470) · [bufferevent.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-649) · [LMX adapter: net.lm2:12470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12470)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_492b387935babc8f"></a>
## `bufferevent_trigger_event`

Triggers the bufferevent event callback.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent object |
| `what` | `short` | the flags to pass onto the event callback |
| `options` | `int` | Callback-trigger options, including deferred invocation where selected. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_trigger_event ( struct bufferevent * bufev , short what , int options )
```

**Native result:** `void`.

**Call shape [`bufferevent_trigger_event`](../net.lm2#L12492):**

```lm2
net\event\libevent\bufferevent_trigger_event(input_bufev input_what input_options)
```

<details>
<summary>Details from the library documentation</summary>

If the options contain BEV_OPT_DEFER_CALLBACKS, the callbacks are deferred.

</details>

**C implementation:** [bufferevent.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-301)

Source: [bufferevent.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-652) · [LMX adapter: net.lm2:12483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12483) · [bufferevent.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-662) · [LMX adapter: net.lm2:12483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12483)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_47ed4d90ae9b532c"></a>
## `bufferevent_unlock`

Release the lock on a bufferevent. Has no effect if locking was not enabled with BEV_OPT_THREADSAFE.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | Buffered I/O connection with read/write buffers and callbacks. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_unlock ( struct bufferevent * bufev )
```

**Native result:** `void`.

**Call shape [`bufferevent_unlock`](../net.lm2#L16144):**

```lm2
net\event\libevent\bufferevent_unlock(input_bufev)
```

**C implementation:** [bufferevent.c:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-1033)

Source: [bufferevent.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-561) · [LMX adapter: net.lm2:16120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16120) · [bufferevent.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-566) · [LMX adapter: net.lm2:16120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16120)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_764036394060779f"></a>
## `bufferevent_write`

Write data to a bufferevent buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent to be written to |
| `data` | `const: @` | a pointer to the data to be written |
| `size` | `size_t` | the length of the data, in bytes |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_write ( struct bufferevent * bufev , const void * data , size_t size )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`bufferevent_write`](../net.lm2#L12154):**

```lm2
net\event\libevent\bufferevent_write(input_bufev input_data input_size)
```

<details>
<summary>Details from the library documentation</summary>

The bufferevent_write() function can be used to write data to the file
descriptor.  The data is appended to the output buffer and written to the
descriptor automatically as it becomes available for writing.

see: bufferevent_write_buffer()

</details>

**C implementation:** [bufferevent.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-452)

Source: [bufferevent.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-372) · [LMX adapter: net.lm2:12143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12143) · [bufferevent.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-386) · [LMX adapter: net.lm2:12143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12143)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_34adc39941e45758"></a>
## `bufferevent_write_buffer`

Write data from an evbuffer to a bufferevent buffer. The evbuffer is being drained as a result.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bufev` | `@struct_bufferevent` | the bufferevent to be written to |
| `buf` | `@struct_evbuffer` | the evbuffer to be written |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_write_buffer ( struct bufferevent * bufev , struct evbuffer * buf )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`bufferevent_write_buffer`](../net.lm2#L12405):**

```lm2
net\event\libevent\bufferevent_write_buffer(input_bufev input_buf)
```

<details>
<summary>Details from the library documentation</summary>

see: bufferevent_write()

</details>

**C implementation:** [bufferevent.c:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=en#line-461)

Source: [bufferevent.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-390) · [LMX adapter: net.lm2:12388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12388) · [bufferevent.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-400) · [LMX adapter: net.lm2:12388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12388)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2634b817fef112ed"></a>
## `ev_token_bucket_cfg_free`

Free all storage held in 'cfg'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `@struct_ev_token_bucket_cfg` | Token-bucket configuration with read/write rates, burst limits and replenishment interval. † |

```c
EVENT2_EXPORT_SYMBOL void ev_token_bucket_cfg_free ( struct ev_token_bucket_cfg * cfg )
```

**Native result:** `void`.

**Call shape [`ev_token_bucket_cfg_free`](../net.lm2#L16196):**

```lm2
net\event\libevent\ev_token_bucket_cfg_free(input_cfg)
```

<details>
<summary>Details from the library documentation</summary>

Note: 'cfg' is not currently reference-counted; it is not safe to free it
until no bufferevent is using it.

</details>

**C implementation:** [bufferevent_ratelim.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-176)

Source: [bufferevent.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-788) · [LMX adapter: net.lm2:16190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16190) · [bufferevent.h:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-794) · [LMX adapter: net.lm2:16190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16190)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f0f94c534d83c796"></a>
## `ev_token_bucket_cfg_new`

Initialize and return a new object to configure the rate-limiting behavior of bufferevents.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `read_rate` | `size_t` | The maximum number of bytes to read per tick on average. |
| `read_burst` | `size_t` | The maximum number of bytes to read in any single tick. |
| `write_rate` | `size_t` | The maximum number of bytes to write per tick on average. |
| `write_burst` | `size_t` | The maximum number of bytes to write in any single tick. |
| `tick_len` | `const: @struct_timeval` | The length of a single tick.	 Defaults to one second. Any fractions of a millisecond are ignored.  Note that all rate-limits hare are currently best-effort: future versions of Libevent may implement them more tightly. |

**LMX result type:** `@struct_ev_token_bucket_cfg`.

```c
EVENT2_EXPORT_SYMBOL struct ev_token_bucket_cfg * ev_token_bucket_cfg_new ( size_t read_rate , size_t read_burst , size_t write_rate , size_t write_burst , const struct timeval * tick_len )
```

**Native result:** `struct ev_token_bucket_cfg *`.

**Call shape [`ev_token_bucket_cfg_new`](../net.lm2#L15385):**

```lm2
net\event\libevent\ev_token_bucket_cfg_new(input_read_rate input_read_burst input_write_rate input_write_burst input_tick_len)
```

**C implementation:** [bufferevent_ratelim.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=en#line-143)

Source: [bufferevent.h:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-766) · [LMX adapter: net.lm2:15372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15372) · [bufferevent.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=en#line-783) · [LMX adapter: net.lm2:15372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15372)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b0e425fd988ccb6a"></a>
## `evbuffer_add`

Append data to the end of an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | the evbuffer to be appended to |
| `data` | `const: @` | pointer to the beginning of the data buffer |
| `datlen` | `size_t` | the number of bytes to be copied from the data buffer |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add ( struct evbuffer * buf , const void * data , size_t datlen )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evbuffer_add`](../net.lm2#L12633):**

```lm2
net\event\libevent\evbuffer_add(input_buf input_data input_datlen)
```

<details>
<summary>Details from the library documentation</summary>

Adds data to an event buffer

</details>

**C implementation:** [buffer.c:1735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1735)

Source: [buffer.c:1732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1732) · [buffer.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-327) · [LMX adapter: net.lm2:12622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12622) · [buffer.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-336) · [LMX adapter: net.lm2:12622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12622)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7802a076827cbab9"></a>
## `evbuffer_add_buffer`

Move all data from one evbuffer into another evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `outbuf` | `@struct_evbuffer` | the output buffer |
| `inbuf` | `@struct_evbuffer` | the input buffer |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_buffer ( struct evbuffer * outbuf , struct evbuffer * inbuf )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evbuffer_add_buffer`](../net.lm2#L16262):**

```lm2
net\event\libevent\evbuffer_add_buffer(input_outbuf input_inbuf)
```

<details>
<summary>Details from the library documentation</summary>

This is a destructive add.  The data from one buffer moves into
the other buffer.  However, no unnecessary memory copies occur.

see: evbuffer_remove_buffer()

</details>

**C implementation:** [buffer.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-966)

Source: [buffer.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-441) · [LMX adapter: net.lm2:16254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16254) · [buffer.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-454) · [LMX adapter: net.lm2:16254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16254)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2d9b4a1cbd5ad969"></a>
## `evbuffer_add_buffer_reference`

Copy data from one evbuffer into another evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `outbuf` | `@struct_evbuffer` | the output buffer |
| `inbuf` | `@struct_evbuffer` | the input buffer |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_buffer_reference ( struct evbuffer * outbuf , struct evbuffer * inbuf )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evbuffer_add_buffer_reference`](../net.lm2#L16270):**

```lm2
net\event\libevent\evbuffer_add_buffer_reference(input_outbuf input_inbuf)
```

<details>
<summary>Details from the library documentation</summary>

This is a non-destructive add.  The data from one buffer is copied
into the other buffer.  However, no unnecessary memory copies occur.

Note that buffers already containing buffer references can't be added
to other buffers.

</details>

**C implementation:** [buffer.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1012)

Source: [buffer.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-456) · [LMX adapter: net.lm2:16254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16254) · [buffer.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-470) · [LMX adapter: net.lm2:16254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16254)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1d1e1a9cfb4eee91"></a>
## `evbuffer_add_cb`

Add a new callback to an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer to be monitored |
| `cb` | `evbuffer_cb_func` | the callback function to invoke when the evbuffer is modified, or NULL to remove all callbacks. |
| `cbarg` | `@` | an argument to be provided to the callback function |

**LMX result type:** `@struct_evbuffer_cb_entry`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_cb_entry * evbuffer_add_cb ( struct evbuffer * buffer , evbuffer_cb_func cb , void * cbarg )
```

**Result:** a handle to the callback on success, or NULL on failure.

**Call shape [`evbuffer_add_cb`](../net.lm2#L12959):**

```lm2
net\event\libevent\evbuffer_add_cb(input_buffer input_cb input_cbarg)
```

<details>
<summary>Details from the library documentation</summary>

Subsequent calls to evbuffer_add_cb() add new callbacks.  To remove this
callback, call evbuffer_remove_cb or evbuffer_remove_cb_entry.

</details>

**C implementation:** [buffer.c:3339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3339)

Source: [buffer.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-895) · [LMX adapter: net.lm2:12947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12947) · [buffer.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-907) · [LMX adapter: net.lm2:12947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12947)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_624540f1d381286f"></a>
## `evbuffer_add_file`

Copy data from a file into the evbuffer for writing to a socket.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `outbuf` | `@struct_evbuffer` | the output buffer |
| `fd` | `int` | the file descriptor |
| `offset` | `ev_off_t` | the offset from which to read data |
| `length` | `ev_off_t` | how much data to read, or -1 to read as much as possible. (-1 requires that 'fd' support fstat.) |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_file ( struct evbuffer * outbuf , int fd , ev_off_t offset , ev_off_t length )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evbuffer_add_file`](../net.lm2#L13079):**

```lm2
net\event\libevent\evbuffer_add_file(input_outbuf input_fd input_offset input_length)
```

<details>
<summary>Details from the library documentation</summary>

This function avoids unnecessary data copies between userland and
kernel.  If sendfile is available and the EVBUFFER_FLAG_DRAINS_TO_FD
flag is set, it uses those functions.  Otherwise, it tries to use
mmap (or CreateFileMapping on Windows).

The function owns the resulting file descriptor and will close it
when finished transferring data.

The results of using evbuffer_remove() or evbuffer_pullup() on
evbuffers whose data was added using this function are undefined.

For more fine-grained control, use evbuffer_add_file_segment.

</details>

**C implementation:** [buffer.c:3301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3301)

Source: [buffer.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-502) · [LMX adapter: net.lm2:13066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13066) · [buffer.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-527) · [LMX adapter: net.lm2:13066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13066)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f66bed401731c3e7"></a>
## `evbuffer_add_file_segment`

Insert some or all of an evbuffer_file_segment at the end of an evbuffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | the evbuffer to append to |
| `seg` | `@struct_evbuffer_file_segment` | the segment to add |
| `offset` | `ev_off_t` | the offset within the segment to start from |
| `length` | `ev_off_t` | the amount of data to add, or -1 to add it all. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_file_segment ( struct evbuffer * buf , struct evbuffer_file_segment * seg , ev_off_t offset , ev_off_t length )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evbuffer_add_file_segment`](../net.lm2#L13267):**

```lm2
net\event\libevent\evbuffer_add_file_segment(input_buf input_seg input_offset input_length)
```

<details>
<summary>Details from the library documentation</summary>

Note that the offset and length parameters of this function have a
different meaning from those provided to evbuffer_file_segment_new: When
you create the segment, the offset is the offset _within the file_, and
the length is the length _of the segment_, whereas when you add a
segment to an evbuffer, the offset is _within the segment_ and the
length is the length of the _part of the segment you want to use.

In other words, if you have a 10 KiB file, and you create an
evbuffer_file_segment for it with offset 20 and length 1000, it will
refer to bytes 20..1019 inclusive.  If you then pass this segment to
evbuffer_add_file_segment and specify an offset of 20 and a length of
50, you will be adding bytes 40..99 inclusive.

</details>

**C implementation:** [buffer.c:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3199)

Source: [buffer.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-623) · [LMX adapter: net.lm2:13255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13255) · [buffer.h:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-646) · [LMX adapter: net.lm2:13255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13255)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4847650a7e057a14"></a>
## `evbuffer_add_iovec`

Append data from 1 or more iovec's to an evbuffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the destination buffer |
| `vec` | `@struct_evbuffer_iovec` | the source iovec |
| `n_vec` | `int` | the number of iovec structures. |

**LMX result type:** `size_t`.

```c
EVENT2_EXPORT_SYMBOL size_t evbuffer_add_iovec ( struct evbuffer * buffer , struct evbuffer_iovec * vec , int n_vec )
```

**Result:** the number of bytes successfully written to the output buffer.

**Call shape [`evbuffer_add_iovec`](../net.lm2#L13298):**

```lm2
net\event\libevent\evbuffer_add_iovec(input_buffer input_vec input_n_vec)
```

<details>
<summary>Details from the library documentation</summary>

Calculates the number of bytes needed for an iovec structure and guarantees
all data will fit into a single chain. Can be used in lieu of functionality
which calls evbuffer_add() constantly before being used to increase
performance.

</details>

**C implementation:** [buffer.c:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-635)

Source: [buffer.h:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1057) · [LMX adapter: net.lm2:13287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13287) · [buffer.h:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1071) · [LMX adapter: net.lm2:13287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13287)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c35aa7a491da2b58"></a>
## `evbuffer_add_printf`

Append a formatted string to the end of an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | the evbuffer that will be appended to |
| `fmt` | `const: @char` | a format string |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_printf ( struct evbuffer * buf , const char * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

**Result:** The number of bytes added if successful, or -1 if an error occurred.

**Call form `evbuffer_add_printf`:** variadic arguments require a finite typed specialization

<details>
<summary>Details from the library documentation</summary>

The string is formated as printf.

... arguments that will be passed to printf(3)

see: evutil_printf(), evbuffer_add_vprintf()

</details>

**C implementation:** [buffer.c:2913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2913)

Source: [buffer.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-649) · [LMX description: network_extra_libevent.lmx:212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_libevent.lmx&lang=en#line-212) · [buffer.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-662) · [LMX description: network_extra_libevent.lmx:212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_libevent.lmx&lang=en#line-212)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_705c425142cd951b"></a>
## `evbuffer_add_reference`

Reference memory into an evbuffer without copying.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `outbuf` | `@struct_evbuffer` | the output buffer |
| `data` | `const: @` | the memory to reference |
| `datlen` | `size_t` | how memory to reference |
| `cleanupfn` | `evbuffer_ref_cleanup_cb` | callback to be invoked when the memory is no longer referenced by this evbuffer. |
| `cleanupfn_arg` | `@` | optional argument to the cleanup callback |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_reference ( struct evbuffer * outbuf , const void * data , size_t datlen , evbuffer_ref_cleanup_cb cleanupfn , void * cleanupfn_arg )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evbuffer_add_reference`](../net.lm2#L12669):**

```lm2
net\event\libevent\evbuffer_add_reference(input_outbuf input_data input_datlen input_cleanupfn input_cleanupfn_arg)
```

<details>
<summary>Details from the library documentation</summary>

The memory needs to remain valid until all the added data has been
read.  This function keeps just a reference to the memory without
actually incurring the overhead of a copy.

</details>

**C implementation:** [buffer.c:2926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2926)

Source: [buffer.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-482) · [LMX adapter: net.lm2:12653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12653) · [buffer.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-498) · [LMX adapter: net.lm2:12653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12653)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b99905c032e28617"></a>
## `evbuffer_add_vprintf`

Append a va_list formatted string to the end of an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | the evbuffer that will be appended to |
| `fmt` | `const: @char` | a format string |
| `ap` | `va_list` | a varargs va_list argument array that will be passed to vprintf(3) |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_vprintf ( struct evbuffer * buf , const char * fmt , va_list ap ) __attribute__ ( ( format ( printf , 2 , 0 ) ) )
```

**Result:** The number of bytes added if successful, or -1 if an error occurred.

**Call shape [`evbuffer_add_vprintf`](../net.lm2#L12601):**

```lm2
net\event\libevent\evbuffer_add_vprintf(input_buf input_fmt input_ap)
```

**C implementation:** [buffer.c:2849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2849)

Source: [buffer.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-668) · [LMX adapter: net.lm2:12590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12590) · [buffer.h:677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-677) · [LMX adapter: net.lm2:12590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12590)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b8017abb69869fec"></a>
## `evbuffer_cb_clear_flags`

Change the flags that are set for a callback on a buffer by removing some

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer that the callback is watching. |
| `cb` | `@struct_evbuffer_cb_entry` | the callback whose status we want to change. |
| `flags` | `ev_uint32_t` | EVBUFFER_CB_ENABLED to disable the callback. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_cb_clear_flags ( struct evbuffer * buffer , struct evbuffer_cb_entry * cb , ev_uint32_t flags )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evbuffer_cb_clear_flags`](../net.lm2#L13241):**

```lm2
net\event\libevent\evbuffer_cb_clear_flags(input_buffer input_cb input_flags)
```

**C implementation:** [buffer.c:3394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3394)

Source: [buffer.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-948) · [LMX adapter: net.lm2:13230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13230) · [buffer.h:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-956) · [LMX adapter: net.lm2:13230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13230)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0f0d9298e468b4eb"></a>
## `evbuffer_cb_set_flags`

Change the flags that are set for a callback on a buffer by adding more.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer that the callback is watching. |
| `cb` | `@struct_evbuffer_cb_entry` | the callback whose status we want to change. |
| `flags` | `ev_uint32_t` | EVBUFFER_CB_ENABLED to re-enable the callback. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_cb_set_flags ( struct evbuffer * buffer , struct evbuffer_cb_entry * cb , ev_uint32_t flags )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evbuffer_cb_set_flags`](../net.lm2#L13250):**

```lm2
net\event\libevent\evbuffer_cb_set_flags(input_buffer input_cb input_flags)
```

**C implementation:** [buffer.c:3382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3382)

Source: [buffer.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-937) · [LMX adapter: net.lm2:13230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13230) · [buffer.h:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-945) · [LMX adapter: net.lm2:13230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13230)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8c934c0bbb0246b6"></a>
## `evbuffer_clear_flags`

Change the flags that are set for an evbuffer by removing some.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `flags` | `ev_uint64_t` | One or more EVBUFFER_FLAG_* options |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_clear_flags ( struct evbuffer * buf , ev_uint64_t flags )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evbuffer_clear_flags`](../net.lm2#L12909):**

```lm2
net\event\libevent\evbuffer_clear_flags(input_buf input_flags)
```

**C implementation:** [buffer.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-387)

Source: [buffer.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-217) · [LMX adapter: net.lm2:12900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12900) · [buffer.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-225) · [LMX adapter: net.lm2:12900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12900)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1237d10fcae842ab"></a>
## `evbuffer_commit_space`

Commits previously reserved space.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | the evbuffer in which to reserve space. |
| `vec` | `@struct_evbuffer_iovec` | one or two extents returned by evbuffer_reserve_space. |
| `n_vecs` | `int` | the number of extents. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_commit_space ( struct evbuffer * buf , struct evbuffer_iovec * vec , int n_vecs )
```

**Result:** 0 on success, -1 on error

**Call shape [`evbuffer_commit_space`](../net.lm2#L13283):**

```lm2
net\event\libevent\evbuffer_commit_space(input_buf input_vec input_n_vecs)
```

<details>
<summary>Details from the library documentation</summary>

Commits some of the space previously reserved with
evbuffer_reserve_space().  It then becomes available for reading.

This function may return an error if the pointer in the extents do
not match those returned from evbuffer_reserve_space, or if data
has been added to the buffer since the space was reserved.

If you want to commit less data than you got reserved space for,
modify the iov_len pointer of the appropriate extent to a smaller
value.  Note that you may have received more space than you
requested if it was available!

see: evbuffer_reserve_space()

</details>

**C implementation:** [buffer.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-724)

Source: [buffer.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-302) · [LMX adapter: net.lm2:13272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13272) · [buffer.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-324) · [LMX adapter: net.lm2:13272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13272)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_028e2337c95b04e3"></a>
## `evbuffer_copyout`

Read data from an evbuffer, and leave the buffer unchanged.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | the evbuffer to be read from |
| `data_out` | `@` | the destination buffer to store the result |
| `datlen` | `size_t` | the maximum size of the destination buffer |

**LMX result type:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t evbuffer_copyout ( struct evbuffer * buf , void * data_out , size_t datlen )
```

**Result:** the number of bytes read, or -1 if we can't drain the buffer.

**Call shape [`evbuffer_copyout`](../net.lm2#L13124):**

```lm2
net\event\libevent\evbuffer_copyout(input_buf input_data_out input_datlen)
```

<details>
<summary>Details from the library documentation</summary>

If more bytes are requested than are available in the evbuffer, we
only extract as many bytes as were available.

</details>

**C implementation:** [buffer.c:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1189)

Source: [buffer.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-353) · [LMX adapter: net.lm2:13113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13113) · [buffer.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-365) · [LMX adapter: net.lm2:13113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13113)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2f8e510e096b3774"></a>
## `evbuffer_copyout_from`

Read data from the middle of an evbuffer, and leave the buffer unchanged.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | the evbuffer to be read from |
| `pos` | `const: @struct_evbuffer_ptr` | the position to start reading from |
| `data_out` | `@` | the destination buffer to store the result |
| `datlen` | `size_t` | the maximum size of the destination buffer |

**LMX result type:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t evbuffer_copyout_from ( struct evbuffer * buf , const struct evbuffer_ptr * pos , void * data_out , size_t datlen )
```

**Result:** the number of bytes read, or -1 if we can't drain the buffer.

**Call shape [`evbuffer_copyout_from`](../net.lm2#L13142):**

```lm2
net\event\libevent\evbuffer_copyout_from(input_buf input_pos input_data_out input_datlen)
```

<details>
<summary>Details from the library documentation</summary>

If more bytes are requested than are available in the evbuffer, we
only extract as many bytes as were available.

</details>

**C implementation:** [buffer.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1195)

Source: [buffer.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-367) · [LMX adapter: net.lm2:13129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13129) · [buffer.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-380) · [LMX adapter: net.lm2:13129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13129)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d63eb49f4194c8ef"></a>
## `evbuffer_defer_callbacks`

Force all the callbacks on an evbuffer to be run, not immediately after the evbuffer is altered, but instead from inside the event loop.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `base` | `@struct_event_base` | Event-loop instance managing registered events. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_defer_callbacks ( struct evbuffer * buffer , struct event_base * base )
```

**Native result:** `int`.

**Call shape [`evbuffer_defer_callbacks`](../net.lm2#L13365):**

```lm2
net\event\libevent\evbuffer_defer_callbacks(input_buffer input_base)
```

<details>
<summary>Details from the library documentation</summary>

This can be used to serialize all the callbacks to a single thread
of execution.

</details>

**C implementation:** [buffer.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-411)

Source: [buffer.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1047) · [LMX adapter: net.lm2:13356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13356) · [buffer.h:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1055) · [LMX adapter: net.lm2:13356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13356)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4b059911dfbbe405"></a>
## `evbuffer_drain`

Remove a specified number of bytes data from the beginning of an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | the evbuffer to be drained |
| `len` | `size_t` | the number of bytes to drain from the beginning of the buffer |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_drain ( struct evbuffer * buf , size_t len )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evbuffer_drain`](../net.lm2#L13392):**

```lm2
net\event\libevent\evbuffer_drain(input_buf input_len)
```

**C implementation:** [buffer.c:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1106)

Source: [buffer.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-684) · [LMX adapter: net.lm2:13383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13383) · [buffer.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-692) · [LMX adapter: net.lm2:13383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13383)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c44610cd7f8a0f1d"></a>
## `evbuffer_enable_locking`

Enable locking on an evbuffer so that it can safely be used by multiple threads at the same time.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | An evbuffer to make lockable. |
| `lock` | `@` | A lock object, or NULL if we should allocate our own. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_enable_locking ( struct evbuffer * buf , void * lock )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evbuffer_enable_locking`](../net.lm2#L13093):**

```lm2
net\event\libevent\evbuffer_enable_locking(input_buf input_lock)
```

<details>
<summary>Details from the library documentation</summary>

NOTE: when locking is enabled, the lock will be held when callbacks are
invoked.  This could result in deadlock if you aren't careful.  Plan
accordingly!

</details>

**C implementation:** [buffer.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-424)

Source: [buffer.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-161) · [LMX adapter: net.lm2:13084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13084) · [buffer.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-174) · [LMX adapter: net.lm2:13084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13084)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0389714bb2b23d99"></a>
## `evbuffer_expand`

Expands the available space in an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | the evbuffer to be expanded |
| `datlen` | `size_t` | the new minimum length requirement |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_expand ( struct evbuffer * buf , size_t datlen )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evbuffer_expand`](../net.lm2#L13379):**

```lm2
net\event\libevent\evbuffer_expand(input_buf input_datlen)
```

<details>
<summary>Details from the library documentation</summary>

Expands the available space in the evbuffer to at least datlen, so that
appending datlen additional bytes will not require any new allocations.

</details>

**C implementation:** [buffer.c:2166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2166)

Source: [buffer.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-251) · [LMX adapter: net.lm2:13370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13370) · [buffer.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-262) · [LMX adapter: net.lm2:13370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13370)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ae09cfaa3780e092"></a>
## `evbuffer_file_segment_add_cleanup_cb`

Add cleanup callback and argument for the callback to an evbuffer_file_segment.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seg` | `@struct_evbuffer_file_segment` | File region referenced by an event buffer, with its offset, length and cleanup state. † |
| `cb` | `evbuffer_file_segment_cleanup_cb` | Callback invoked when the referenced file segment is no longer needed. † |
| `arg` | `@` | Application context passed to the file-segment cleanup callback. † |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_file_segment_add_cleanup_cb ( struct evbuffer_file_segment * seg , evbuffer_file_segment_cleanup_cb cb , void * arg )
```

**Native result:** `void`.

**Call shape [`evbuffer_file_segment_add_cleanup_cb`](../net.lm2#L13038):**

```lm2
net\event\libevent\evbuffer_file_segment_add_cleanup_cb(input_seg input_cb input_arg)
```

<details>
<summary>Details from the library documentation</summary>

The cleanup callback will be invoked when no more references to the
evbuffer_file_segment exist.

</details>

**C implementation:** [buffer.c:3151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3151)

Source: [buffer.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-612) · [LMX adapter: net.lm2:13028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13028) · [buffer.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-620) · [LMX adapter: net.lm2:13028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13028)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6ded1e3a9fff4faf"></a>
## `evbuffer_file_segment_free`

Free an evbuffer_file_segment

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seg` | `@struct_evbuffer_file_segment` | File region referenced by an event buffer, with its offset, length and cleanup state. † |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_file_segment_free ( struct evbuffer_file_segment * seg )
```

**Native result:** `void`.

**Call shape [`evbuffer_file_segment_free`](../net.lm2#L16281):**

```lm2
net\event\libevent\evbuffer_file_segment_free(input_seg)
```

<details>
<summary>Details from the library documentation</summary>

It is safe to call this function even if the segment has been added to
one or more evbuffers.  The evbuffer_file_segment will not be freed
until no more references to it exist.

</details>

**C implementation:** [buffer.c:3160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3160)

Source: [buffer.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-602) · [LMX adapter: net.lm2:16275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16275) · [buffer.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-610) · [LMX adapter: net.lm2:16275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16275)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7cbec1fceb92412f"></a>
## `evbuffer_file_segment_new`

Create and return a new evbuffer_file_segment for reading data from a file and sending it out via an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `int` | an open file to read from. |
| `offset` | `ev_off_t` | an index within the file at which to start reading |
| `length` | `ev_off_t` | how much data to read, or -1 to read as much as possible. (-1 requires that 'fd' support fstat.) |
| `flags` | `uint` | any number of the EVBUF_FS_* flags |

**LMX result type:** `@struct_evbuffer_file_segment`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_file_segment * evbuffer_file_segment_new ( int fd , ev_off_t offset , ev_off_t length , unsigned flags )
```

**Result:** a new evbuffer_file_segment, or NULL on failure.

**Call shape [`evbuffer_file_segment_new`](../net.lm2#L11848):**

```lm2
net\event\libevent\evbuffer_file_segment_new(input_fd input_offset input_length input_flags)
```

<details>
<summary>Details from the library documentation</summary>

This function avoids unnecessary data copies between userland and
kernel.  Where available, it uses sendfile or splice.

The file descriptor must not be closed so long as any evbuffer is using
this segment.

The results of using evbuffer_remove() or evbuffer_pullup() or any other
function that reads bytes from an evbuffer on any evbuffer containing
the newly returned segment are undefined, unless you pass the
EVBUF_FS_DISABLE_SENDFILE flag to this function.

TODO(niels): we may want to add to automagically convert to mmap, in
case evbuffer_remove() or evbuffer_pullup() are being used.

</details>

**C implementation:** [buffer.c:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2969)

Source: [buffer.c:2965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2965) · [buffer.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-576) · [LMX adapter: net.lm2:11835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11835) · [buffer.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-599) · [LMX adapter: net.lm2:11835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11835)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_643d7c7ed8f34ea6"></a>
## `evbuffer_find`

Find a string within an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer to be searched |
| `what` | `const: @uchar` | the string to be searched for |
| `len` | `size_t` | the length of the search string |

**LMX result type:** `@uchar`.

```c
EVENT2_EXPORT_SYMBOL unsigned char * evbuffer_find ( struct evbuffer * buffer , const unsigned char * what , size_t len )
```

**Result:** a pointer to the beginning of the search string, or NULL if the search failed.

**Call shape [`evbuffer_find`](../net.lm2#L12617):**

```lm2
net\event\libevent\evbuffer_find(input_buffer input_what input_len)
```

**C implementation:** [buffer.c:2583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2583)

Source: [buffer_compat.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=en#line-99) · [LMX adapter: net.lm2:12606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12606) · [buffer_compat.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=en#line-108) · [LMX adapter: net.lm2:12606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12606)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_11158103da0a59d2"></a>
## `evbuffer_free`

Deallocate storage for an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | pointer to the evbuffer to be freed |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_free ( struct evbuffer * buf )
```

**Native result:** `void`.

**Call shape [`evbuffer_free`](../net.lm2#L16206):**

```lm2
net\event\libevent\evbuffer_free(input_buf)
```

**C implementation:** [buffer.c:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-588)

Source: [buffer.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-153) · [LMX adapter: net.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16201) · [buffer.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-159) · [LMX adapter: net.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16201)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e943363c3a6fc5d9"></a>
## `evbuffer_freeze`

Prevent calls that modify an evbuffer from succeeding. A buffer may frozen at the front, at the back, or at both the front and the back.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | The buffer to freeze |
| `at_front` | `int` | If true, we freeze the front of the buffer.  If false, we freeze the back. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_freeze ( struct evbuffer * buf , int at_front )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evbuffer_freeze`](../net.lm2#L13053):**

```lm2
net\event\libevent\evbuffer_freeze(input_buf input_at_front)
```

<details>
<summary>Details from the library documentation</summary>

If the front of a buffer is frozen, operations that drain data from
the front of the buffer, or that prepend data to the buffer, will
fail until it is unfrozen.   If the back a buffer is frozen, operations
that append data from the buffer will fail until it is unfrozen.

</details>

**C implementation:** [buffer.c:3406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3406)

Source: [buffer.h:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1019) · [LMX adapter: net.lm2:13043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13043) · [buffer.h:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1034) · [LMX adapter: net.lm2:13043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13043)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b4d4af7d8f99346d"></a>
## `evbuffer_get_contiguous_space`

Returns the number of contiguous available bytes in the first buffer chain.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const: @struct_evbuffer` | pointer to the evbuffer |

**LMX result type:** `size_t`.

```c
EVENT2_EXPORT_SYMBOL size_t evbuffer_get_contiguous_space ( const struct evbuffer * buf )
```

**Result:** 0 if no data is available, otherwise the number of available bytes
in the first buffer chain.

**Call shape [`evbuffer_get_contiguous_space`](../net.lm2#L15694):**

```lm2
net\event\libevent\evbuffer_get_contiguous_space(input_buf)
```

<a id="worked-capi_b4d4af7d8f99346d"></a>
**LMX example · `evbuffer_get_contiguous_space`**

Compare the result of `evbuffer_get_contiguous_space` with a reference value `expected` of the same type.

```lm2
size_t: observed := net\event\libevent\evbuffer_get_contiguous_space(buf)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

This is useful when processing data that might be split into multiple
chains, or that might all be in the first chain.  Calls to
evbuffer_pullup() that cause reallocation and copying of data can thus be
avoided.

</details>

**C implementation:** [buffer.c:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-621)

Source: [buffer.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-236) · [LMX adapter: net.lm2:15687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15687) · [buffer.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-249) · [LMX adapter: net.lm2:15687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15687)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_72cf4e02aeee7df6"></a>
## `evbuffer_get_length`

Returns the total number of bytes stored in the evbuffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const: @struct_evbuffer` | pointer to the evbuffer |

**LMX result type:** `size_t`.

```c
EVENT2_EXPORT_SYMBOL size_t evbuffer_get_length ( const struct evbuffer * buf )
```

**Result:** the number of bytes stored in the evbuffer

**Call shape [`evbuffer_get_length`](../net.lm2#L15701):**

```lm2
net\event\libevent\evbuffer_get_length(input_buf)
```

**C implementation:** [buffer.c:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-607)

Source: [buffer.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-227) · [LMX adapter: net.lm2:15687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15687) · [buffer.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-234) · [LMX adapter: net.lm2:15687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15687)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ab5f7f8fca590f64"></a>
## `evbuffer_lock`

Acquire the lock on an evbuffer. Has no effect if locking was not enabled with evbuffer_enable_locking.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_lock ( struct evbuffer * buf )
```

**Native result:** `void`.

**Call shape [`evbuffer_lock`](../net.lm2#L16212):**

```lm2
net\event\libevent\evbuffer_lock(input_buf)
```

**C implementation:** [buffer.c:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-595)

Source: [buffer.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-176) · [LMX adapter: net.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16201) · [buffer.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-181) · [LMX adapter: net.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16201)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a3988625fe2c8b6e"></a>
## `evbuffer_new`

Allocate storage for a new evbuffer.

### Arguments

No arguments.

**LMX result type:** `@struct_evbuffer`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * evbuffer_new ( void )
```

**Result:** a pointer to a newly allocated evbuffer struct, or NULL if an error
occurred

**Call shape [`evbuffer_new`](../net.lm2#L15533):**

```lm2
net\event\libevent\evbuffer_new()
```

**C implementation:** [buffer.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-362)

Source: [buffer.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-145) · [LMX adapter: net.lm2:15526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15526) · [buffer.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-152) · [LMX adapter: net.lm2:15526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15526)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)

<a id="scenario-more_systems_event_split_lines"></a>
**Read lines whose delimiter arrives in pieces**

An evbuffer first receives “alpha” and a carriage return, then a line feed and “beta”. Strict CRLF mode waits for both delimiter bytes.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/network_extra_libevent.lm2"

MoreSystemsEventSplitLines:
    return: int
    run:
        @net\event\libevent\struct_evbuffer: buffer := net\event\libevent\evbuffer_new()
        Standard\assert(buffer != 0)
        Standard\assert(net\event\libevent\evbuffer_add(buffer "alpha\r" 6) = 0)
        size_t: length := 0
        Standard\assert(net\event\libevent\evbuffer_readln(buffer @length EventNative\EVBUFFER_EOL_CRLF_STRICT()) = 0)
        Standard\assert(net\event\libevent\evbuffer_add(buffer "\nbeta\r\n" 7) = 0)
        @char: line := net\event\libevent\evbuffer_readln(buffer @length EventNative\EVBUFFER_EOL_CRLF_STRICT())
        Standard\assert(line != 0 && length = 5 && Standard\strcmp(line "alpha") = 0)
        Standard\free(line)
        line := net\event\libevent\evbuffer_readln(buffer @length EventNative\EVBUFFER_EOL_CRLF_STRICT())
        Standard\assert(line != 0 && length = 4 && Standard\strcmp(line "beta") = 0)
        Standard\free(line)
        Standard\assert(net\event\libevent\evbuffer_get_length(buffer) = 0)
        net\event\libevent\evbuffer_free(buffer)
        Standard\puts("buffered lines = alpha, beta; remaining = 0")
        return: 0
```

No complete line is available before LF arrives. The next reads return “alpha” and “beta”, leaving the buffer empty.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_event_split_lines.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_event_split_lines.lm3&lang=en&ref=main#line-1)


<a id="method-capi_5660f15d3f8efe3e"></a>
## `evbuffer_peek`

Function to peek at data inside an evbuffer without removing it or copying it out.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer to peek into, |
| `len` | `ev_ssize_t` | the number of bytes to try to peek.  If len is negative, we will try to fill as much of vec_out as we can.  If len is negative and vec_out is not provided, we return the number of evbuffer_iovecs that would be needed to get all the data in the buffer. |
| `start_at` | `@struct_evbuffer_ptr` | an evbuffer_ptr indicating the point at which we should start looking for data.  NULL means, "At the start of the buffer." |
| `vec_out` | `@struct_evbuffer_iovec` | an array of evbuffer_iovec |
| `n_vec` | `int` | the length of vec_out.  If 0, we only count how many extents would be necessary to point to the requested amount of data. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_peek ( struct evbuffer * buffer , ev_ssize_t len , struct evbuffer_ptr * start_at , struct evbuffer_iovec * vec_out , int n_vec )
```

**Result:** The number of extents needed.  This may be less than n_vec
if we didn't need all the evbuffer_iovecs we were given, or more
than n_vec if we would need more to return all the data that was
requested.

**Call shape [`evbuffer_peek`](../net.lm2#L12729):**

```lm2
net\event\libevent\evbuffer_peek(input_buffer input_len input_start_at input_vec_out input_n_vec)
```

<details>
<summary>Details from the library documentation</summary>

Pointers to the data are returned by filling the 'vec_out' array
with pointers to one or more extents of data inside the buffer.

The total data in the extents that you get back may be more than
you requested (if there is more data last extent than you asked
for), or less (if you do not provide enough evbuffer_iovecs, or if
the buffer does not have as much data as you asked to see).

</details>

**C implementation:** [buffer.c:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2790)

Source: [buffer.h:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-825) · [LMX adapter: net.lm2:12709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12709) · [buffer.h:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-854) · [LMX adapter: net.lm2:12709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12709)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_648ced87792f0757"></a>
## `evbuffer_prepend`

Prepends data to the beginning of the evbuffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | the evbuffer to which to prepend data |
| `data` | `const: @` | a pointer to the memory to prepend |
| `size` | `size_t` | the number of bytes to prepend |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_prepend ( struct evbuffer * buf , const void * data , size_t size )
```

**Result:** 0 if successful, or -1 otherwise

**Call shape [`evbuffer_prepend`](../net.lm2#L12648):**

```lm2
net\event\libevent\evbuffer_prepend(input_buf input_data input_size)
```

**C implementation:** [buffer.c:1832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1832)

Source: [buffer.h:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-996) · [LMX adapter: net.lm2:12637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12637) · [buffer.h:1006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1006) · [LMX adapter: net.lm2:12637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12637)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_34e127f50a504c0d"></a>
## `evbuffer_prepend_buffer`

Prepends all data from the src evbuffer to the beginning of the dst evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@struct_evbuffer` | the evbuffer to which to prepend data |
| `src` | `@struct_evbuffer` | the evbuffer to prepend; it will be emptied as a result |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_prepend_buffer ( struct evbuffer * dst , struct evbuffer * src )
```

**Result:** 0 if successful, or -1 otherwise

**Call shape [`evbuffer_prepend_buffer`](../net.lm2#L16241):**

```lm2
net\event\libevent\evbuffer_prepend_buffer(input_dst input_src)
```

**C implementation:** [buffer.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1060)

Source: [buffer.h:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1008) · [LMX adapter: net.lm2:16233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16233) · [buffer.h:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1017) · [LMX adapter: net.lm2:16233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16233)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5c1392d6294477ea"></a>
## `evbuffer_ptr_set`

Sets the search pointer in the buffer to position.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer to be search |
| `ptr` | `@struct_evbuffer_ptr` | a pointer to a struct evbuffer_ptr |
| `position` | `size_t` | the position at which to start the next search |
| `how` | `enum_evbuffer_ptr_how` | determines how the pointer should be manipulated. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_ptr_set ( struct evbuffer * buffer , struct evbuffer_ptr * ptr , size_t position , enum evbuffer_ptr_how how )
```

**Result:** 0 on success or -1 otherwise

**Call shape [`evbuffer_ptr_set`](../net.lm2#L13335):**

```lm2
net\event\libevent\evbuffer_ptr_set(input_buffer input_ptr input_position input_how)
```

<details>
<summary>Details from the library documentation</summary>

There are two ways to use this function: you can call
evbuffer_ptr_set(buf, &pos, N, EVBUFFER_PTR_SET)
to move 'pos' to a position 'N' bytes after the start of the buffer, or
evbuffer_ptr_set(buf, &pos, N, EVBUFFER_PTR_ADD)
to move 'pos' forward by 'N' bytes.

If evbuffer_ptr is not initialized, this function can only be called
with EVBUFFER_PTR_SET.

An evbuffer_ptr can represent any position from the start of the buffer to
a position immediately after the end of the buffer.

</details>

**C implementation:** [buffer.c:2628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2628)

Source: [buffer.h:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-780) · [LMX adapter: net.lm2:13322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13322) · [buffer.h:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-803) · [LMX adapter: net.lm2:13322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13322)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0a56f3c7e1d0dd23"></a>
## `evbuffer_pullup`

Makes the data at the beginning of an evbuffer contiguous.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | the evbuffer to make contiguous |
| `size` | `ev_ssize_t` | the number of bytes to make contiguous, or -1 to make the entire buffer contiguous. |

**LMX result type:** `@uchar`.

```c
EVENT2_EXPORT_SYMBOL unsigned char * evbuffer_pullup ( struct evbuffer * buf , ev_ssize_t size )
```

**Result:** a pointer to the contiguous memory array, or NULL if param size
requested more data than is present in the buffer.

**Call shape [`evbuffer_pullup`](../net.lm2#L12684):**

```lm2
net\event\libevent\evbuffer_pullup(input_buf input_size)
```

**C implementation:** [buffer.c:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1355)

Source: [buffer.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-983) · [LMX adapter: net.lm2:12674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12674) · [buffer.h:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-994) · [LMX adapter: net.lm2:12674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12674)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_949c8ef7e4a95156"></a>
## `evbuffer_read`

Read from a file descriptor and store the result in an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer to store the result |
| `fd` | `evutil_socket_t` | the file descriptor to read from |
| `howmuch` | `int` | the number of bytes to be read. If the given number is negative or out of maximum bytes per one read, as many bytes as we can will be read. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_read ( struct evbuffer * buffer , evutil_socket_t fd , int howmuch )
```

**Result:** the number of bytes read, or -1 if an error occurred

**Call shape [`evbuffer_read`](../net.lm2#L13023):**

```lm2
net\event\libevent\evbuffer_read(input_buffer input_fd input_howmuch)
```

<details>
<summary>Details from the library documentation</summary>

TODO(niels): should this function return ev_ssize_t and take ev_ssize_t
as howmuch?

see: evbuffer_write()

</details>

**C implementation:** [buffer.c:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2289)

Source: [buffer.c:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2286) · [buffer.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-724) · [LMX adapter: net.lm2:13011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13011) · [buffer.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-735) · [LMX adapter: net.lm2:13011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13011)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_86c5f9075ffbefcc"></a>
## `evbuffer_readline`

Obsolete alias for evbuffer_readln(buffer, NULL, EVBUFFER_EOL_ANY).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer to read from |

**LMX result type:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evbuffer_readline ( struct evbuffer * buffer )
```

**Result:** pointer to a single line, or NULL if an error occurred

**Call shape [`evbuffer_readline`](../net.lm2#L16229):**

```lm2
net\event\libevent\evbuffer_readline(input_buffer)
```

<details>
<summary>Details from the library documentation</summary>

Reads a line terminated by either '\r\n', '\n\r' or '\r' or '\n'.
The returned buffer needs to be freed by the called.

deprecated: This function is deprecated because its behavior is not correct
for almost any protocol, and also because it's wholly subsumed by
evbuffer_readln().

</details>

**C implementation:** [buffer.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1473)

Source: [buffer.c:1468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1468) · [buffer_compat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=en#line-39) · [LMX adapter: net.lm2:16222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16222) · [buffer_compat.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=en#line-51) · [LMX adapter: net.lm2:16222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16222)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ba96eb7180da3634"></a>
## `evbuffer_readln`

Read a single line from an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer to read from |
| `n_read_out` | `@size_t` | if non-NULL, points to a size_t that is set to the number of characters in the returned string.  This is useful for strings that can contain NUL characters. |
| `eol_style` | `enum_evbuffer_eol_style` | the style of line-ending to use. |

**LMX result type:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evbuffer_readln ( struct evbuffer * buffer , size_t * n_read_out , enum evbuffer_eol_style eol_style )
```

**Result:** pointer to a single line, or NULL if an error occurred

**Call shape [`evbuffer_readln`](../net.lm2#L13211):**

```lm2
net\event\libevent\evbuffer_readln(input_buffer input_n_read_out input_eol_style)
```

<details>
<summary>Details from the library documentation</summary>

Reads a line terminated by an EOL as determined by the evbuffer_eol_style
argument.  Returns a newly allocated nul-terminated string; the caller must
free the returned value.  The EOL is not included in the returned string.

</details>

**C implementation:** [buffer.c:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1692)

Source: [buffer.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-423) · [LMX adapter: net.lm2:13199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13199) · [buffer.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-438) · [LMX adapter: net.lm2:13199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13199)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c4b2d2df298741c6"></a>
## `evbuffer_remove`

Read data from an evbuffer and drain the bytes read.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | the evbuffer to be read from |
| `data` | `@` | the destination buffer to store the result |
| `datlen` | `size_t` | the maximum size of the destination buffer |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_remove ( struct evbuffer * buf , void * data , size_t datlen )
```

**Result:** the number of bytes read, or -1 if we can't drain the buffer.

**Call shape [`evbuffer_remove`](../net.lm2#L13109):**

```lm2
net\event\libevent\evbuffer_remove(input_buf input_data input_datlen)
```

<details>
<summary>Details from the library documentation</summary>

If more bytes are requested than are available in the evbuffer, we
only extract as many bytes as were available.

Reads data from an event buffer and drains the bytes read

</details>

**C implementation:** [buffer.c:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1175)

Source: [buffer.c:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1173) · [buffer.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-339) · [LMX adapter: net.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13098) · [buffer.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-351) · [LMX adapter: net.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13098)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_814884cfe44fb79e"></a>
## `evbuffer_remove_buffer`

Read data from an evbuffer into another evbuffer, draining the bytes from the source buffer. This function avoids copy operations to the extent possible.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@struct_evbuffer` | the evbuffer to be read from |
| `dst` | `@struct_evbuffer` | the destination evbuffer to store the result into |
| `datlen` | `size_t` | the maximum numbers of bytes to transfer |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_remove_buffer ( struct evbuffer * src , struct evbuffer * dst , size_t datlen )
```

**Result:** the number of bytes read

**Call shape [`evbuffer_remove_buffer`](../net.lm2#L13351):**

```lm2
net\event\libevent\evbuffer_remove_buffer(input_src input_dst input_datlen)
```

<details>
<summary>Details from the library documentation</summary>

If more bytes are requested than are available in src, the src
buffer is drained completely.

XXXX should return ev_ssize_t

</details>

**C implementation:** [buffer.c:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1265)

Source: [buffer.c:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1263) · [buffer.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-382) · [LMX adapter: net.lm2:13340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13340) · [buffer.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-396) · [LMX adapter: net.lm2:13340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13340)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d842805fe012271c"></a>
## `evbuffer_remove_cb`

Remove a callback from an evbuffer, given the function and argument used to add it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `cb` | `evbuffer_cb_func` | Previously registered buffer-change callback to remove. † |
| `cbarg` | `@` | Registered callback context used together with the function to identify the entry. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_remove_cb ( struct evbuffer * buffer , evbuffer_cb_func cb , void * cbarg )
```

**Result:** 0 if a callback was removed, or -1 if no matching callback was
found.

**Call shape [`evbuffer_remove_cb`](../net.lm2#L12943):**

```lm2
net\event\libevent\evbuffer_remove_cb(input_buffer input_cb input_cbarg)
```

**C implementation:** [buffer.c:3365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3365)

Source: [buffer.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-921) · [LMX adapter: net.lm2:12932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12932) · [buffer.h:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-928) · [LMX adapter: net.lm2:12932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9e885280a6afc133"></a>
## `evbuffer_remove_cb_entry`

Remove a callback from an evbuffer, given a handle returned from evbuffer_add_cb.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `ent` | `@struct_evbuffer_cb_entry` | Registered event-buffer change callback entry. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_remove_cb_entry ( struct evbuffer * buffer , struct evbuffer_cb_entry * ent )
```

**Result:** 0 if a callback was removed, or -1 if no matching callback was
found.

**Call shape [`evbuffer_remove_cb_entry`](../net.lm2#L13225):**

```lm2
net\event\libevent\evbuffer_remove_cb_entry(input_buffer input_ent)
```

<details>
<summary>Details from the library documentation</summary>

Calling this function invalidates the handle.

</details>

**C implementation:** [buffer.c:3354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3354)

Source: [buffer.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-909) · [LMX adapter: net.lm2:13216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13216) · [buffer.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-918) · [LMX adapter: net.lm2:13216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13216)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6dc354419e0f524e"></a>
## `evbuffer_reserve_space`

Reserves space in the last chain or chains of an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | the evbuffer in which to reserve space. |
| `size` | `ev_ssize_t` | how much space to make available, at minimum.  The total length of the extents may be greater than the requested length. |
| `vec` | `@struct_evbuffer_iovec` | an array of one or more evbuffer_iovec structures to hold pointers to the reserved extents of memory. |
| `n_vec` | `int` | The length of the vec array.  Must be at least 1; 2 is more efficient. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_reserve_space ( struct evbuffer * buf , ev_ssize_t size , struct evbuffer_iovec * vec , int n_vec )
```

**Result:** the number of provided extents, or -1 on error.

**Call shape [`evbuffer_reserve_space`](../net.lm2#L12704):**

```lm2
net\event\libevent\evbuffer_reserve_space(input_buf input_size input_vec input_n_vec)
```

<details>
<summary>Details from the library documentation</summary>

Makes space available in the last chain or chains of an evbuffer that can
be arbitrarily written to by a user.  The space does not become
available for reading until it has been committed with
evbuffer_commit_space().

The space is made available as one or more extents, represented by
an initial pointer and a length.  You can force the memory to be
available as only one extent.  Allowing more extents, however, makes the
function more efficient.

Multiple subsequent calls to this function will make the same space
available until evbuffer_commit_space() has been called.

It is an error to do anything that moves around the buffer's internal
memory structures before committing the space.

NOTE: The code currently does not ever use more than two extents.
This may change in future versions.

see: evbuffer_commit_space()

</details>

**C implementation:** [buffer.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-671)

Source: [buffer.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-264) · [LMX adapter: net.lm2:12689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12689) · [buffer.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-299) · [LMX adapter: net.lm2:12689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12689)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c0a03c7647626e96"></a>
## `evbuffer_search`

Search for a string within an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer to be searched |
| `what` | `const: @char` | the string to be searched for |
| `len` | `size_t` | the length of the search string |
| `start` | `const: @struct_evbuffer_ptr` | NULL or a pointer to a valid struct evbuffer_ptr. |

**LMX result type:** `struct_evbuffer_ptr`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_ptr evbuffer_search ( struct evbuffer * buffer , const char * what , size_t len , const struct evbuffer_ptr * start )
```

**Result:** a struct evbuffer_ptr whose 'pos' field has the offset of the
first occurrence of the string in the buffer after 'start'.  The 'pos'
field of the result is -1 if the string was not found.

**Call shape [`evbuffer_search`](../net.lm2#L12585):**

```lm2
net\event\libevent\evbuffer_search(input_buffer input_what input_len input_start)
```

**C implementation:** [buffer.c:2720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2720)

Source: [buffer.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-737) · [LMX adapter: net.lm2:12571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12571) · [buffer.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-749) · [LMX adapter: net.lm2:12571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12571)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d1d5fe817e5b8610"></a>
## `evbuffer_search_eol`

Search for an end-of-line string within an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer to be searched |
| `start` | `@struct_evbuffer_ptr` | NULL or a pointer to a valid struct evbuffer_ptr to start searching at. |
| `eol_len_out` | `@size_t` | If non-NULL, the pointed-to value will be set to the length of the end-of-line string. |
| `eol_style` | `enum_evbuffer_eol_style` | The kind of EOL to look for; see evbuffer_readln() for more information |

**LMX result type:** `struct_evbuffer_ptr`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_ptr evbuffer_search_eol ( struct evbuffer * buffer , struct evbuffer_ptr * start , size_t * eol_len_out , enum evbuffer_eol_style eol_style )
```

**Result:** a struct evbuffer_ptr whose 'pos' field has the offset of the
first occurrence EOL in the buffer after 'start'.  The 'pos'
field of the result is -1 if the string was not found.

**Call shape [`evbuffer_search_eol`](../net.lm2#L13317):**

```lm2
net\event\libevent\evbuffer_search_eol(input_buffer input_start input_eol_len_out input_eol_style)
```

**C implementation:** [buffer.c:1602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-1602)

Source: [buffer.h:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-806) · [LMX adapter: net.lm2:13303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13303) · [buffer.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-821) · [LMX adapter: net.lm2:13303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13303)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eed07744eba6205b"></a>
## `evbuffer_search_range`

Search for a string within part of an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer to be searched |
| `what` | `const: @char` | the string to be searched for |
| `len` | `size_t` | the length of the search string |
| `start` | `const: @struct_evbuffer_ptr` | NULL or a pointer to a valid struct evbuffer_ptr that indicates where we should start searching. |
| `end` | `const: @struct_evbuffer_ptr` | NULL or a pointer to a valid struct evbuffer_ptr that indicates where we should stop searching. |

**LMX result type:** `struct_evbuffer_ptr`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_ptr evbuffer_search_range ( struct evbuffer * buffer , const char * what , size_t len , const struct evbuffer_ptr * start , const struct evbuffer_ptr * end )
```

**Result:** a struct evbuffer_ptr whose 'pos' field has the offset of the
first occurrence of the string in the buffer after 'start'.  The 'pos'
field of the result is -1 if the string was not found.

**Call shape [`evbuffer_search_range`](../net.lm2#L12566):**

```lm2
net\event\libevent\evbuffer_search_range(input_buffer input_what input_len input_start input_end)
```

**C implementation:** [buffer.c:2726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2726)

Source: [buffer.h:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-751) · [LMX adapter: net.lm2:12549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12549) · [buffer.h:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-766) · [LMX adapter: net.lm2:12549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12549)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e02238133067da18"></a>
## `evbuffer_set_flags`

Change the flags that are set for an evbuffer by adding more.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `flags` | `ev_uint64_t` | One or more EVBUFFER_FLAG_* options |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_set_flags ( struct evbuffer * buf , ev_uint64_t flags )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evbuffer_set_flags`](../net.lm2#L12917):**

```lm2
net\event\libevent\evbuffer_set_flags(input_buf input_flags)
```

**C implementation:** [buffer.c:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-378)

Source: [buffer.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-208) · [LMX adapter: net.lm2:12900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12900) · [buffer.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-216) · [LMX adapter: net.lm2:12900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12900)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c3661f1613d8897d"></a>
## `evbuffer_setcb`

Replace all callbacks on an evbuffer with a single new callback, or remove them.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer to be monitored |
| `cb` | `evbuffer_cb` | the callback function to invoke when the evbuffer is modified, or NULL to remove all callbacks. |
| `cbarg` | `@` | an argument to be provided to the callback function |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_setcb ( struct evbuffer * buffer , evbuffer_cb cb , void * cbarg )
```

**Result:** 0 if successful, or -1 on error

**Call shape [`evbuffer_setcb`](../net.lm2#L12976):**

```lm2
net\event\libevent\evbuffer_setcb(input_buffer input_cb input_cbarg)
```

<details>
<summary>Details from the library documentation</summary>

Subsequent calls to evbuffer_setcb() replace callbacks set by previous
calls.  Setting the callback to NULL removes any previously set callback.

deprecated: This function is deprecated because it clears all previous
callbacks set on the evbuffer, which can cause confusing behavior if
multiple parts of the code all want to add their own callbacks on a
buffer.  Instead, use evbuffer_add(), evbuffer_del(), and
evbuffer_setflags() to manage your own evbuffer callbacks without
interfering with callbacks set by others.

</details>

**C implementation:** [buffer.c:3317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3317)

Source: [buffer_compat.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=en#line-75) · [LMX adapter: net.lm2:12964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12964) · [buffer_compat.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=en#line-96) · [LMX adapter: net.lm2:12964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12964)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c21ce1dd972764a5"></a>
## `evbuffer_unfreeze`

Re-enable calls that modify an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | The buffer to un-freeze |
| `at_front` | `int` | If true, we unfreeze the front of the buffer.  If false, we unfreeze the back. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_unfreeze ( struct evbuffer * buf , int at_front )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evbuffer_unfreeze`](../net.lm2#L13061):**

```lm2
net\event\libevent\evbuffer_unfreeze(input_buf input_at_front)
```

**C implementation:** [buffer.c:3418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-3418)

Source: [buffer.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1035) · [LMX adapter: net.lm2:13043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13043) · [buffer.h:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-1044) · [LMX adapter: net.lm2:13043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13043)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_63bb26fa61d84ce3"></a>
## `evbuffer_unlock`

Release the lock on an evbuffer. Has no effect if locking was not enabled with evbuffer_enable_locking.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_unlock ( struct evbuffer * buf )
```

**Native result:** `void`.

**Call shape [`evbuffer_unlock`](../net.lm2#L16218):**

```lm2
net\event\libevent\evbuffer_unlock(input_buf)
```

**C implementation:** [buffer.c:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-601)

Source: [buffer.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-183) · [LMX adapter: net.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16201) · [buffer.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-188) · [LMX adapter: net.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16201)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_592aa37cf267c117"></a>
## `evbuffer_write`

Write the contents of an evbuffer to a file descriptor.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer to be written and drained |
| `fd` | `evutil_socket_t` | the file descriptor to be written to |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_write ( struct evbuffer * buffer , evutil_socket_t fd )
```

**Result:** the number of bytes written, or -1 if an error occurred

**Call shape [`evbuffer_write`](../net.lm2#L12990):**

```lm2
net\event\libevent\evbuffer_write(input_buffer input_fd)
```

<details>
<summary>Details from the library documentation</summary>

The evbuffer will be drained after the bytes have been successfully written.

see: evbuffer_read()

</details>

**C implementation:** [buffer.c:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2577)

Source: [buffer.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-695) · [LMX adapter: net.lm2:12981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12981) · [buffer.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-706) · [LMX adapter: net.lm2:12981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12981)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5fc51324cb92d00d"></a>
## `evbuffer_write_atmost`

Write some of the contents of an evbuffer to a file descriptor.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@struct_evbuffer` | the evbuffer to be written and drained |
| `fd` | `evutil_socket_t` | the file descriptor to be written to |
| `howmuch` | `ev_ssize_t` | the largest allowable number of bytes to write, or -1 to write as many bytes as we can. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_write_atmost ( struct evbuffer * buffer , evutil_socket_t fd , ev_ssize_t howmuch )
```

**Result:** the number of bytes written, or -1 if an error occurred

**Call shape [`evbuffer_write_atmost`](../net.lm2#L13006):**

```lm2
net\event\libevent\evbuffer_write_atmost(input_buffer input_fd input_howmuch)
```

<details>
<summary>Details from the library documentation</summary>

The evbuffer will be drained after the bytes have been successfully written.

see: evbuffer_read()

</details>

**C implementation:** [buffer.c:2529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=en#line-2529)

Source: [buffer.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-708) · [LMX adapter: net.lm2:12995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12995) · [buffer.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=en#line-721) · [LMX adapter: net.lm2:12995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12995)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9dbdf34711134aa9"></a>
## `evconnlistener_disable`

Stop listening for connections on an evconnlistener.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lev` | `@struct_evconnlistener` | Listener that accepts incoming network connections. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evconnlistener_disable ( struct evconnlistener * lev )
```

**Native result:** `int`.

**Call shape [`evconnlistener_disable`](../net.lm2#L16302):**

```lm2
net\event\libevent\evconnlistener_disable(input_lev)
```

**C implementation:** [listener.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-307)

Source: [listener.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-163) · [LMX adapter: net.lm2:16296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16296) · [listener.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-167) · [LMX adapter: net.lm2:16296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16296)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b5d470def06317ef"></a>
## `evconnlistener_enable`

Re-enable an evconnlistener that has been disabled.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lev` | `@struct_evconnlistener` | Listener that accepts incoming network connections. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evconnlistener_enable ( struct evconnlistener * lev )
```

**Native result:** `int`.

**Call shape [`evconnlistener_enable`](../net.lm2#L16308):**

```lm2
net\event\libevent\evconnlistener_enable(input_lev)
```

<a id="worked-capi_b5d470def06317ef"></a>
**LMX example · `evconnlistener_enable`**

Compare the result of `evconnlistener_enable` with a reference value `expected` of the same type.

```lm2
int:
    observed := net\event\libevent\evconnlistener_enable(lev)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [listener.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-293)

Source: [listener.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-158) · [LMX adapter: net.lm2:16296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16296) · [listener.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-162) · [LMX adapter: net.lm2:16296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16296)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_bd4cc8834e9ca45a"></a>
## `evconnlistener_free`

Disable and deallocate an evconnlistener.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lev` | `@struct_evconnlistener` | Listener that accepts incoming network connections. † |

```c
EVENT2_EXPORT_SYMBOL void evconnlistener_free ( struct evconnlistener * lev )
```

**Native result:** `void`.

**Call shape [`evconnlistener_free`](../net.lm2#L16327):**

```lm2
net\event\libevent\evconnlistener_free(input_lev)
```

**C implementation:** [listener.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-270)

Source: [listener.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-153) · [LMX adapter: net.lm2:16322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16322) · [listener.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-157) · [LMX adapter: net.lm2:16322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16322)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7194d1849c432b97"></a>
## `evconnlistener_get_base`

Return an evconnlistener's associated event_base.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lev` | `@struct_evconnlistener` | Listener that accepts incoming network connections. † |

**LMX result type:** `@struct_event_base`.

```c
EVENT2_EXPORT_SYMBOL struct event_base * evconnlistener_get_base ( struct evconnlistener * lev )
```

**Native result:** `struct event_base *`.

**Call shape [`evconnlistener_get_base`](../net.lm2#L16318):**

```lm2
net\event\libevent\evconnlistener_get_base(input_lev)
```

**C implementation:** [listener.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-352)

Source: [listener.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-169) · [LMX adapter: net.lm2:16312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16312) · [listener.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-171) · [LMX adapter: net.lm2:16312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16312)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ce52c2ea240c76f3"></a>
## `evconnlistener_get_fd`

Return the socket that an evconnlistner is listening on.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lev` | `@struct_evconnlistener` | Listener that accepts incoming network connections. † |

**LMX result type:** `evutil_socket_t`.

```c
EVENT2_EXPORT_SYMBOL evutil_socket_t evconnlistener_get_fd ( struct evconnlistener * lev )
```

**Native result:** `evutil_socket_t`.

**Call shape [`evconnlistener_get_fd`](../net.lm2#L16292):**

```lm2
net\event\libevent\evconnlistener_get_fd(input_lev)
```

**C implementation:** [listener.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-334)

Source: [listener.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-173) · [LMX adapter: net.lm2:16286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16286) · [listener.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-175) · [LMX adapter: net.lm2:16286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16286)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_73d6553b008a99e0"></a>
## `evconnlistener_new`

Allocate a new evconnlistener object to listen for incoming TCP connections on a given file descriptor.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | The event base to associate the listener with. |
| `cb` | `evconnlistener_cb` | A callback to be invoked when a new connection arrives.  If the callback is NULL, the listener will be treated as disabled until the callback is set. |
| `ptr` | `@` | A user-supplied pointer to give to the callback. |
| `flags` | `uint` | Any number of LEV_OPT_* flags |
| `backlog` | `int` | Passed to the listen() call to determine the length of the acceptable connection backlog.  Set to -1 for a reasonable default. Set to 0 if the socket is already listening. |
| `fd` | `evutil_socket_t` | The file descriptor to listen on.  It must be a nonblocking file descriptor, and it should already be bound to an appropriate port and address. |

**LMX result type:** `@struct_evconnlistener`.

```c
EVENT2_EXPORT_SYMBOL struct evconnlistener * evconnlistener_new ( struct event_base * base , evconnlistener_cb cb , void * ptr , unsigned flags , int backlog , evutil_socket_t fd )
```

**Native result:** `struct evconnlistener *`.

**Call shape [`evconnlistener_new`](../net.lm2#L13815):**

```lm2
net\event\libevent\evconnlistener_new(input_base input_cb input_ptr input_flags input_backlog input_fd)
```

<a id="worked-capi_73d6553b008a99e0"></a>
**LMX example · `evconnlistener_new`**

Save the address returned by `evconnlistener_new` and check it before accessing the data.

```lm2
@net\event\libevent\struct_evconnlistener: address := net\event\libevent\evconnlistener_new(base cb ptr flags backlog fd)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [listener.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-157)

Source: [listener.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-113) · [LMX adapter: net.lm2:13796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13796) · [listener.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-131) · [LMX adapter: net.lm2:13796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13796)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_27184447febf8ebe"></a>
## `evconnlistener_new_bind`

Allocate a new evconnlistener object to listen for incoming TCP connections on a given address.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | The event base to associate the listener with. |
| `cb` | `evconnlistener_cb` | A callback to be invoked when a new connection arrives. If the callback is NULL, the listener will be treated as disabled until the callback is set. |
| `ptr` | `@` | A user-supplied pointer to give to the callback. |
| `flags` | `uint` | Any number of LEV_OPT_* flags |
| `backlog` | `int` | Passed to the listen() call to determine the length of the acceptable connection backlog.  Set to -1 for a reasonable default. |
| `sa` | `const: @struct_sockaddr` | Local socket address on which incoming connections are accepted. † |
| `socklen` | `int` | The length of the address. |

**LMX result type:** `@struct_evconnlistener`.

```c
EVENT2_EXPORT_SYMBOL struct evconnlistener * evconnlistener_new_bind ( struct event_base * base , evconnlistener_cb cb , void * ptr , unsigned flags , int backlog , const struct sockaddr * sa , int socklen )
```

**Native result:** `struct evconnlistener *`.

**Call shape [`evconnlistener_new_bind`](../net.lm2#L13840):**

```lm2
net\event\libevent\evconnlistener_new_bind(input_base input_cb input_ptr input_flags input_backlog input_sa input_socklen)
```

**C implementation:** [listener.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-211)

Source: [listener.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-134) · [LMX adapter: net.lm2:13820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13820) · [listener.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-150) · [LMX adapter: net.lm2:13820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13820)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_80573c199290c681"></a>
## `evconnlistener_set_cb`

Change the callback on the listener to cb and its user_data to arg.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lev` | `@struct_evconnlistener` | Listener that accepts incoming network connections. † |
| `cb` | `evconnlistener_cb` | Callback handling each newly accepted connection. † |
| `arg` | `@` | Application context passed to the accept callback. † |

```c
EVENT2_EXPORT_SYMBOL void evconnlistener_set_cb ( struct evconnlistener * lev , evconnlistener_cb cb , void * arg )
```

**Native result:** `void`.

**Call shape [`evconnlistener_set_cb`](../net.lm2#L13406):**

```lm2
net\event\libevent\evconnlistener_set_cb(input_lev input_cb input_arg)
```

**C implementation:** [listener.c:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-370)

Source: [listener.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-177) · [LMX adapter: net.lm2:13397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13397) · [listener.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-180) · [LMX adapter: net.lm2:13397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13397)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a43d430d05ffdc5e"></a>
## `evconnlistener_set_error_cb`

Set an evconnlistener's error callback.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lev` | `@struct_evconnlistener` | Listener that accepts incoming network connections. † |
| `errorcb` | `evconnlistener_errorcb` | Callback notified of errors on the connection listener. † |

```c
EVENT2_EXPORT_SYMBOL void evconnlistener_set_error_cb ( struct evconnlistener * lev , evconnlistener_errorcb errorcb )
```

**Native result:** `void`.

**Call shape [`evconnlistener_set_error_cb`](../net.lm2#L13418):**

```lm2
net\event\libevent\evconnlistener_set_error_cb(input_lev input_errorcb)
```

**C implementation:** [listener.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=en#line-385)

Source: [listener.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-183) · [LMX adapter: net.lm2:13411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13411) · [listener.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Flistener.h&lang=en#line-185) · [LMX adapter: net.lm2:13411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13411)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8fa483fc2c17b195"></a>
## `evdns_add_server_port`

As evdns_server_new_with_base.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `socket` | `evutil_socket_t` | UDP socket on which the DNS server listens for requests. † |
| `flags` | `int` | DNS server/record setup flags defined for this particular libevent DNS operation. † |
| `callback` | `evdns_request_callback_fn_type` | Callback handling DNS requests received on the server socket. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `@struct_evdns_server_port`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_server_port * evdns_add_server_port ( evutil_socket_t socket , int flags , evdns_request_callback_fn_type callback , void * user_data )
```

**Native result:** `struct evdns_server_port *`.

**Call shape [`evdns_add_server_port`](../net.lm2#L11748):**

```lm2
net\event\libevent\evdns_add_server_port(input_socket input_flags input_callback input_user_data)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: This function is deprecated because it does not allow the
caller to specify which even_base it uses.  The recommended
function is evdns_add_server_port_with_base().

</details>

**C implementation:** [evdns.c:1757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1757)

Source: [dns_compat.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-335) · [LMX adapter: net.lm2:11736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11736) · [dns_compat.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-345) · [LMX adapter: net.lm2:11736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11736)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_799f57d505f061f5"></a>
## `evdns_add_server_port_with_base`

Create a new DNS server port.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | The event base to handle events for the server port. |
| `socket` | `evutil_socket_t` | A UDP socket to accept DNS requests. |
| `flags` | `int` | Always 0 for now. |
| `callback` | `evdns_request_callback_fn_type` | A function to invoke whenever we get a DNS request on the socket. |
| `user_data` | `@` | Data to pass to the callback. |

**LMX result type:** `@struct_evdns_server_port`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_server_port * evdns_add_server_port_with_base ( struct event_base * base , evutil_socket_t socket , int flags , evdns_request_callback_fn_type callback , void * user_data )
```

**Result:** an evdns_server_port structure for this server port or NULL if
an error occurred.

**Call shape [`evdns_add_server_port_with_base`](../net.lm2#L13895):**

```lm2
net\event\libevent\evdns_add_server_port_with_base(input_base input_socket input_flags input_callback input_user_data)
```

<details>
<summary>Details from the library documentation</summary>

exported function

</details>

**C implementation:** [evdns.c:1726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1726)

Source: [evdns.c:1724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1724) · [dns.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-643) · [LMX adapter: net.lm2:13880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13880) · [dns.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-655) · [LMX adapter: net.lm2:13880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13880)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_006dd407b75d3f05"></a>
## `evdns_base_clear_host_addresses`

Remove all hosts entries that have been loaded into the event_base via evdns_base_load_hosts or via event_base_resolv_conf_parse.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | Asynchronous DNS resolver context. † |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_clear_host_addresses ( struct evdns_base * base )
```

**Native result:** `void`.

**Call shape [`evdns_base_clear_host_addresses`](../net.lm2#L16374):**

```lm2
net\event\libevent\evdns_base_clear_host_addresses(input_base)
```

**C implementation:** [evdns.c:4173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4173)

Source: [dns.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-276) · [LMX adapter: net.lm2:16368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16368) · [dns.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-283) · [LMX adapter: net.lm2:16368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16368)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d945bf513b071b85"></a>
## `evdns_base_clear_nameservers_and_suspend`

Remove all configured nameservers, and suspend all pending resolves.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | the evdns_base to which to apply this operation |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_clear_nameservers_and_suspend ( struct evdns_base * base )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_base_clear_nameservers_and_suspend`](../net.lm2#L16350):**

```lm2
net\event\libevent\evdns_base_clear_nameservers_and_suspend(input_base)
```

<details>
<summary>Details from the library documentation</summary>

Resolves will not necessarily be re-attempted until evdns_base_resume() is called.

exported function

see: evdns_base_resume()

</details>

**C implementation:** [evdns.c:2416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2416)

Source: [evdns.c:2414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2414) · [dns.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-325) · [LMX adapter: net.lm2:16343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16343) · [dns.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-335) · [LMX adapter: net.lm2:16343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16343)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e1fe4c94a7706979"></a>
## `evdns_base_config_windows_nameservers`

Obtain nameserver information using the Windows API.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_evdns_base` | Asynchronous DNS resolver context. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_config_windows_nameservers ( struct evdns_base * )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_base_config_windows_nameservers`](../net.lm2#L16339):**

```lm2
net\event\libevent\evdns_base_config_windows_nameservers(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

Attempt to configure a set of nameservers based on platform settings on
a win32 host.  Preferentially tries to use GetNetworkParams; if that fails,
looks in the registry.

see: evdns_resolv_conf_parse()

</details>

**C implementation:** [evdns.c:3928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3928)

Source: [dns.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-515) · [LMX adapter: net.lm2:16332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16332) · [dns.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-526) · [LMX adapter: net.lm2:16332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16332) · [evdns.c:3928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3928)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_34eb19bbe7fc2b7f"></a>
## `evdns_base_count_nameservers`

Get the number of configured nameservers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | the evdns_base to which to apply this operation |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_count_nameservers ( struct evdns_base * base )
```

**Result:** the number of configured nameservers

**Call shape [`evdns_base_count_nameservers`](../net.lm2#L16357):**

```lm2
net\event\libevent\evdns_base_count_nameservers(input_base)
```

<a id="worked-capi_34eb19bbe7fc2b7f"></a>
**LMX example · `evdns_base_count_nameservers`**

Compare the result of `evdns_base_count_nameservers` with a threshold of 16, including the boundary.

```lm2
int:
    measured := net\event\libevent\evdns_base_count_nameservers(base)
    atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

This returns the number of configured nameservers (not necessarily the
number of running nameservers).  This is useful for double-checking
whether our calls to the various nameserver configuration functions
have been successful.

exported function

see: evdns_base_nameserver_add()

</details>

**C implementation:** [evdns.c:2390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2390)

Source: [evdns.c:2388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2388) · [dns.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-310) · [LMX adapter: net.lm2:16343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16343) · [dns.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-323) · [LMX adapter: net.lm2:16343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16343)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5c3183154252f58f"></a>
## `evdns_base_free`

Shut down the asynchronous DNS resolver and terminate all active requests.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | Asynchronous DNS resolver context. † |
| `fail_requests` | `int` | if zero, active requests will be aborted; if non-zero, active requests will return DNS_ERR_SHUTDOWN. |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_free ( struct evdns_base * base , int fail_requests )
```

**Native result:** `void`.

**Call shape [`evdns_base_free`](../net.lm2#L13547):**

```lm2
net\event\libevent\evdns_base_free(input_base input_fail_requests)
```

<details>
<summary>Details from the library documentation</summary>

If the 'fail_requests' option is enabled, all active requests will return
an empty result with the error flag set to DNS_ERR_SHUTDOWN. Otherwise,
the requests will be silently discarded.

see: evdns_base_new()

</details>

**C implementation:** [evdns.c:4166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4166)

Source: [dns.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-261) · [LMX adapter: net.lm2:13539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13539) · [dns.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-274) · [LMX adapter: net.lm2:13539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13539)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5cc04eb8f8ad92bb"></a>
## `evdns_base_get_nameserver_addr`

Retrieve the address of the 'idx'th configured nameserver.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | The evdns_base to examine. |
| `idx` | `int` | The index of the nameserver to get the address of. |
| `sa` | `@struct_sockaddr` | A location to receive the server's address. |
| `len` | `ev_socklen_t` | The number of bytes available at sa. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_get_nameserver_addr ( struct evdns_base * base , int idx , struct sockaddr * sa , ev_socklen_t len )
```

**Result:** the number of bytes written into sa on success.  On failure, returns
-1 if idx is greater than the number of configured nameservers, or a
value greater than 'len' if len was not high enough.

**Call shape [`evdns_base_get_nameserver_addr`](../net.lm2#L13583):**

```lm2
net\event\libevent\evdns_base_get_nameserver_addr(input_base input_idx input_sa input_len)
```

**C implementation:** [evdns.c:2691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2691)

Source: [dns.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-731) · [LMX adapter: net.lm2:13569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13569) · [dns.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-744) · [LMX adapter: net.lm2:13569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13569)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4fade54cf054025b"></a>
## `evdns_base_load_hosts`

Load an /etc/hosts-style file from 'hosts_fname' into 'base'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | Asynchronous DNS resolver context. † |
| `hosts_fname` | `const: @char` | Local hosts-file path whose name/address mappings are loaded. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_load_hosts ( struct evdns_base * base , const char * hosts_fname )
```

**Native result:** `int`.

**Call shape [`evdns_base_load_hosts`](../net.lm2#L13442):**

```lm2
net\event\libevent\evdns_base_load_hosts(input_base input_hosts_fname)
```

<details>
<summary>Details from the library documentation</summary>

If hosts_fname is NULL, add minimal entries for localhost, and nothing
else.

Note that only evdns_getaddrinfo uses the /etc/hosts entries.

This function does not replace previously loaded hosts entries; to do that,
call evdns_base_clear_host_addresses first.

Return 0 on success, negative on failure.

</details>

**C implementation:** [evdns.c:4289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4289)

Source: [dns.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-498) · [LMX adapter: net.lm2:13434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13434) · [dns.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-512) · [LMX adapter: net.lm2:13434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13434)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cf5d9cd26e0346cc"></a>
## `evdns_base_nameserver_add`

Add a nameserver.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | the evdns_base to which to add the name server |
| `address` | `ulong` | an IP address in network byte order |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_nameserver_add ( struct evdns_base * base , unsigned long int address )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_base_nameserver_add`](../net.lm2#L13666):**

```lm2
net\event\libevent\evdns_base_nameserver_add(input_base input_address)
```

<details>
<summary>Details from the library documentation</summary>

The address should be an IPv4 address in network byte order.
The type of address is chosen so that it matches in_addr.s_addr.

exported function

see: evdns_base_nameserver_ip_add()

</details>

**C implementation:** [evdns.c:2605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2605)

Source: [evdns.c:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2603) · [dns.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-295) · [LMX adapter: net.lm2:13657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13657) · [dns.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-307) · [LMX adapter: net.lm2:13657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13657)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3824488bd37c7c83"></a>
## `evdns_base_nameserver_ip_add`

Add a nameserver by string address.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | the evdns_base to which to apply this operation |
| `ip_as_string` | `const: @char` | DNS nameserver IP address, optionally with an explicit port, in textual form. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_nameserver_ip_add ( struct evdns_base * base , const char * ip_as_string )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_base_nameserver_ip_add`](../net.lm2#L13455):**

```lm2
net\event\libevent\evdns_base_nameserver_ip_add(input_base input_ip_as_string)
```

<details>
<summary>Details from the library documentation</summary>

This function parses a n IPv4 or IPv6 address from a string and adds it as a
nameserver.  It supports the following formats:
- [IPv6Address]:port
- [IPv6Address]
- IPv6Address
- IPv4Address:port
- IPv4Address

If no port is specified, it defaults to 53.

exported function

see: evdns_base_nameserver_add()

</details>

**C implementation:** [evdns.c:2650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2650)

Source: [evdns.c:2648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2648) · [dns.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-351) · [LMX adapter: net.lm2:13446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13446) · [dns.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-369) · [LMX adapter: net.lm2:13446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13446)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7f24a65f8ff2e9d7"></a>
## `evdns_base_nameserver_sockaddr_add`

Add a nameserver by sockaddr.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | Asynchronous DNS resolver context. † |
| `sa` | `const: @struct_sockaddr` | DNS nameserver socket address to add to the resolver. † |
| `len` | `ev_socklen_t` | Size of the nameserver socket-address structure in bytes. † |
| `flags` | `uint` | DNS server/record setup flags defined for this particular libevent DNS operation. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_nameserver_sockaddr_add ( struct evdns_base * base , const struct sockaddr * sa , ev_socklen_t len , unsigned flags )
```

**Native result:** `int`.

**Call shape [`evdns_base_nameserver_sockaddr_add`](../net.lm2#L13640):**

```lm2
net\event\libevent\evdns_base_nameserver_sockaddr_add(input_base input_sa input_len input_flags)
```

**C implementation:** [evdns.c:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2679)

Source: [dns.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-372) · [LMX adapter: net.lm2:13628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13628) · [dns.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-377) · [LMX adapter: net.lm2:13628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13628)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1bcfab65d6580d34"></a>
## `evdns_base_new`

Initialize the asynchronous DNS library.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event_base` | `@struct_event_base` | the event base to associate the dns client with |
| `initialize_nameservers` | `int` | Whether to load the system nameserver configuration when creating the DNS base. † |

**LMX result type:** `@struct_evdns_base`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_base * evdns_base_new ( struct event_base * event_base , int initialize_nameservers )
```

**Result:** evdns_base object if successful, or NULL if an error occurred.

**Call shape [`evdns_base_new`](../net.lm2#L14017):**

```lm2
net\event\libevent\evdns_base_new(input_event_base input_initialize_nameservers)
```

<details>
<summary>Details from the library documentation</summary>

This function initializes support for non-blocking name resolution by
calling evdns_resolv_conf_parse() on UNIX and
evdns_config_windows_nameservers() on Windows.

see: evdns_base_free()

</details>

**C implementation:** [evdns.c:3966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3966)

Source: [dns.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-244) · [LMX adapter: net.lm2:14008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14008) · [dns.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-258) · [LMX adapter: net.lm2:14008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14008)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9ab972531dc51df6"></a>
## `evdns_base_resolv_conf_parse`

Parse a resolv.conf file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | the evdns_base to which to apply this operation |
| `flags` | `int` | any of DNS_OPTION_NAMESERVERS\|DNS_OPTION_SEARCH\|DNS_OPTION_MISC\| DNS_OPTION_HOSTSFILE\|DNS_OPTIONS_ALL\|DNS_OPTION_NAMESERVERS_NO_DEFAULT |
| `filename` | `const: @char` | the path to the resolv.conf file |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_resolv_conf_parse ( struct evdns_base * base , int flags , const char * const filename )
```

**Result:** 0 if successful, or various positive error codes if an error
occurred (see above)

**Call shape [`evdns_base_resolv_conf_parse`](../net.lm2#L13564):**

```lm2
net\event\libevent\evdns_base_resolv_conf_parse(input_base input_flags input_filename)
```

<details>
<summary>Details from the library documentation</summary>

The 'flags' parameter determines what information is parsed from the
resolv.conf file. See the man page for resolv.conf for the format of this
file.

The following directives are not parsed from the file: sortlist, rotate,
no-check-names, inet6, debug.

If this function encounters an error, the possible return values are: 1 =
failed to open file, 2 = failed to stat file, 3 = file too large, 4 = out of
memory, 5 = short read from file, 6 = no nameservers listed in the file

5 short read from file

see: resolv.conf(3), evdns_config_windows_nameservers()

</details>

**C implementation:** [evdns.c:3632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3632)

Source: [evdns.c:3630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3630) · [dns.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-473) · [LMX adapter: net.lm2:13552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13552) · [dns.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-496) · [LMX adapter: net.lm2:13552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13552)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_02cc02a7111188e2"></a>
## `evdns_base_resolve_ipv4`

Lookup an A record for a given name.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | the evdns_base to which to apply this operation |
| `name` | `const: @char` | a DNS hostname |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `@` | an argument to pass to the callback function |

**LMX result type:** `@struct_evdns_request`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_request * evdns_base_resolve_ipv4 ( struct evdns_base * base , const char * name , int flags , evdns_callback_type callback , void * ptr )
```

**Result:** an evdns_request object if successful, or NULL if an error occurred.

**Call shape [`evdns_base_resolve_ipv4`](../net.lm2#L13511):**

```lm2
net\event\libevent\evdns_base_resolve_ipv4(input_base input_name input_flags input_callback input_ptr)
```

<details>
<summary>Details from the library documentation</summary>

exported function

see: evdns_resolve_ipv6(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6(), evdns_cancel_request()

</details>

**C implementation:** [evdns.c:2918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2918)

Source: [evdns.c:2916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2916) · [dns.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-382) · [LMX adapter: net.lm2:13496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13496) · [dns.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-394) · [LMX adapter: net.lm2:13496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13496)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_fbac7dc5f8b88385"></a>
## `evdns_base_resolve_ipv6`

Lookup an AAAA record for a given name.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | the evdns_base to which to apply this operation |
| `name` | `const: @char` | a DNS hostname |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `@` | an argument to pass to the callback function |

**LMX result type:** `@struct_evdns_request`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_request * evdns_base_resolve_ipv6 ( struct evdns_base * base , const char * name , int flags , evdns_callback_type callback , void * ptr )
```

**Result:** an evdns_request object if successful, or NULL if an error occurred.

**Call shape [`evdns_base_resolve_ipv6`](../net.lm2#L13522):**

```lm2
net\event\libevent\evdns_base_resolve_ipv6(input_base input_name input_flags input_callback input_ptr)
```

<details>
<summary>Details from the library documentation</summary>

exported function

see: evdns_resolve_ipv4(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6(), evdns_cancel_request()

</details>

**C implementation:** [evdns.c:2955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2955)

Source: [evdns.c:2953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2953) · [dns.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-396) · [LMX adapter: net.lm2:13496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13496) · [dns.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-408) · [LMX adapter: net.lm2:13496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13496)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8eddfd2058a04b44"></a>
## `evdns_base_resolve_reverse`

Lookup a PTR record for a given IP address.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | the evdns_base to which to apply this operation |
| `in` | `const: @struct_in_addr` | an IPv4 address |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `@` | an argument to pass to the callback function |

**LMX result type:** `@struct_evdns_request`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_request * evdns_base_resolve_reverse ( struct evdns_base * base , const struct in_addr * in , int flags , evdns_callback_type callback , void * ptr )
```

**Result:** an evdns_request object if successful, or NULL if an error occurred.

**Call shape [`evdns_base_resolve_reverse`](../net.lm2#L13623):**

```lm2
net\event\libevent\evdns_base_resolve_reverse(input_base input_in input_flags input_callback input_ptr)
```

<details>
<summary>Details from the library documentation</summary>

see: evdns_resolve_reverse_ipv6(), evdns_cancel_request()

</details>

**C implementation:** [evdns.c:2990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2990)

Source: [dns.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-413) · [LMX adapter: net.lm2:13608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13608) · [dns.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-425) · [LMX adapter: net.lm2:13608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13608)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_225bcf2b3c13c06d"></a>
## `evdns_base_resolve_reverse_ipv6`

Lookup a PTR record for a given IPv6 address.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | the evdns_base to which to apply this operation |
| `in` | `const: @struct_in6_addr` | an IPv6 address |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `@` | an argument to pass to the callback function |

**LMX result type:** `@struct_evdns_request`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_request * evdns_base_resolve_reverse_ipv6 ( struct evdns_base * base , const struct in6_addr * in , int flags , evdns_callback_type callback , void * ptr )
```

**Result:** an evdns_request object if successful, or NULL if an error occurred.

**Call shape [`evdns_base_resolve_reverse_ipv6`](../net.lm2#L13603):**

```lm2
net\event\libevent\evdns_base_resolve_reverse_ipv6(input_base input_in input_flags input_callback input_ptr)
```

<details>
<summary>Details from the library documentation</summary>

see: evdns_resolve_reverse_ipv6(), evdns_cancel_request()

</details>

**C implementation:** [evdns.c:3024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3024)

Source: [dns.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-428) · [LMX adapter: net.lm2:13588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13588) · [dns.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-440) · [LMX adapter: net.lm2:13588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13588)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2b924d11610d13b9"></a>
## `evdns_base_resume`

Resume normal operation and continue any suspended resolve requests.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | the evdns_base to which to apply this operation |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_resume ( struct evdns_base * base )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_base_resume`](../net.lm2#L16364):**

```lm2
net\event\libevent\evdns_base_resume(input_base)
```

<details>
<summary>Details from the library documentation</summary>

Re-attempt resolves left in limbo after an earlier call to
evdns_base_clear_nameservers_and_suspend().

exported function

see: evdns_base_clear_nameservers_and_suspend()

</details>

**C implementation:** [evdns.c:2489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2489)

Source: [evdns.c:2487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2487) · [dns.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-338) · [LMX adapter: net.lm2:16343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16343) · [dns.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-349) · [LMX adapter: net.lm2:16343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16343)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_46bd7f292c672611"></a>
## `evdns_base_search_add`

Add a domain to the list of search domains

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | Asynchronous DNS resolver context. † |
| `domain` | `const: @char` | the domain to be added to the search list |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_search_add ( struct evdns_base * base , const char * domain )
```

**Native result:** `void`.

**Call shape [`evdns_base_search_add`](../net.lm2#L13430):**

```lm2
net\event\libevent\evdns_base_search_add(input_base input_domain)
```

<details>
<summary>Details from the library documentation</summary>

exported function

</details>

**C implementation:** [evdns.c:3175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3175)

Source: [evdns.c:3173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3173) · [dns.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-538) · [LMX adapter: net.lm2:13423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13423) · [dns.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-544) · [LMX adapter: net.lm2:13423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13423)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f0510649d1dafadd"></a>
## `evdns_base_search_clear`

Clear the list of search domains.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | Asynchronous DNS resolver context. † |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_search_clear ( struct evdns_base * base )
```

**Native result:** `void`.

**Call shape [`evdns_base_search_clear`](../net.lm2#L16380):**

```lm2
net\event\libevent\evdns_base_search_clear(input_base)
```

<details>
<summary>Details from the library documentation</summary>

exported function

</details>

**C implementation:** [evdns.c:3123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3123)

Source: [evdns.c:3121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3121) · [dns.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-531) · [LMX adapter: net.lm2:16368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16368) · [dns.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-535) · [LMX adapter: net.lm2:16368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16368)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f9cdd4c5d977a792"></a>
## `evdns_base_search_ndots_set`

Set the 'ndots' parameter for searches.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | Asynchronous DNS resolver context. † |
| `ndots` | `const: int` | the new ndots parameter |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_search_ndots_set ( struct evdns_base * base , const int ndots )
```

**Native result:** `void`.

**Call shape [`evdns_base_search_ndots_set`](../net.lm2#L13534):**

```lm2
net\event\libevent\evdns_base_search_ndots_set(input_base input_ndots)
```

<details>
<summary>Details from the library documentation</summary>

Sets the number of dots which, when found in a name, causes
the first query to be without any search domain.

exported function

</details>

**C implementation:** [evdns.c:3187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3187)

Source: [evdns.c:3185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3185) · [dns.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-547) · [LMX adapter: net.lm2:13527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13527) · [dns.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-556) · [LMX adapter: net.lm2:13527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13527)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a4c06117174516a3"></a>
## `evdns_base_set_option`

Set the value of a configuration option.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | the evdns_base to which to apply this operation |
| `option` | `const: @char` | the name of the configuration option to be modified |
| `val` | `const: @char` | the value to be set |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_set_option ( struct evdns_base * base , const char * option , const char * val )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_base_set_option`](../net.lm2#L13470):**

```lm2
net\event\libevent\evdns_base_set_option(input_base input_option input_val)
```

<details>
<summary>Details from the library documentation</summary>

The currently available configuration options are:

ndots, timeout, max-timeouts, max-inflight, attempts, randomize-case,
bind-to, initial-probe-timeout, getaddrinfo-allow-skew,
so-rcvbuf, so-sndbuf.

In versions before Libevent 2.0.3-alpha, the option name needed to end with
a colon.

exported function

</details>

**C implementation:** [evdns.c:3461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3461)

Source: [evdns.c:3459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3459) · [dns.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-452) · [LMX adapter: net.lm2:13460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13460) · [dns.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-470) · [LMX adapter: net.lm2:13460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13460)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_54500d07803e88fa"></a>
## `evdns_cancel_request`

Cancels a pending DNS resolution request.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evdns_base` | the evdns_base that was used to make the request |
| `req` | `@struct_evdns_request` | the evdns_request that was returned by calling a resolve function |

```c
EVENT2_EXPORT_SYMBOL void evdns_cancel_request ( struct evdns_base * base , struct evdns_request * req )
```

**Native result:** `void`.

**Call shape [`evdns_cancel_request`](../net.lm2#L13652):**

```lm2
net\event\libevent\evdns_cancel_request(input_base input_req)
```

<details>
<summary>Details from the library documentation</summary>

exported function

see: evdns_base_resolve_ipv4(), evdns_base_resolve_ipv6, evdns_base_resolve_reverse

</details>

**C implementation:** [evdns.c:2882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2882)

Source: [evdns.c:2880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2880) · [dns.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-442) · [LMX adapter: net.lm2:13645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13645) · [dns.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-450) · [LMX adapter: net.lm2:13645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13645)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3380e5269ae40c3e"></a>
## `evdns_clear_nameservers_and_suspend`

Remove all configured nameservers, and suspend all pending resolves.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_clear_nameservers_and_suspend ( void )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_clear_nameservers_and_suspend`](../net.lm2#L15459):**

```lm2
net\event\libevent\evdns_clear_nameservers_and_suspend()
```

<details>
<summary>Details from the library documentation</summary>

Resolves will not necessarily be re-attempted until evdns_resume() is called.

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_clear_nameservers_and_suspend().

see: evdns_resume()

</details>

**C implementation:** [evdns.c:2481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2481)

Source: [dns_compat.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-137) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [dns_compat.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-150) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_039eb0cadd5352fe"></a>
## `evdns_close_server_port`

Close down a DNS server port, and free associated structures.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `port` | `@struct_evdns_server_port` | Listening DNS server endpoint with its socket and request callback. † |

```c
EVENT2_EXPORT_SYMBOL void evdns_close_server_port ( struct evdns_server_port * port )
```

**Native result:** `void`.

**Call shape [`evdns_close_server_port`](../net.lm2#L16401):**

```lm2
net\event\libevent\evdns_close_server_port(input_port)
```

<details>
<summary>Details from the library documentation</summary>

exported function

</details>

**C implementation:** [evdns.c:1764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1764)

Source: [evdns.c:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1762) · [dns.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-656) · [LMX adapter: net.lm2:16396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16396) · [dns.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-658) · [LMX adapter: net.lm2:16396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16396)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ee87eee98a881e67"></a>
## `evdns_config_windows_nameservers`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_config_windows_nameservers ( void )
```

**Native result:** `int`.

**Call shape [`evdns_config_windows_nameservers`](../net.lm2#L15464):**

```lm2
net\event\libevent\evdns_config_windows_nameservers()
```

**C implementation:** [evdns.c:3954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3954)

Source: [dns_compat.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-350) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_de13133b74486fb3"></a>
## `evdns_count_nameservers`

Get the number of configured nameservers.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_count_nameservers ( void )
```

**Result:** the number of configured nameservers

**Call shape [`evdns_count_nameservers`](../net.lm2#L15471):**

```lm2
net\event\libevent\evdns_count_nameservers()
```

<details>
<summary>Details from the library documentation</summary>

This returns the number of configured nameservers (not necessarily the
number of running nameservers).  This is useful for double-checking
whether our calls to the various nameserver configuration functions
have been successful.

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_count_nameservers().

see: evdns_nameserver_add()

</details>

**C implementation:** [evdns.c:2409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2409)

Source: [dns_compat.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-119) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [dns_compat.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-135) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8cfa2f49ac4f6674"></a>
## `evdns_err_to_string`

Convert a DNS error code to a string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `int` | the DNS error code |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * evdns_err_to_string ( int err )
```

**Result:** a string containing an explanation of the error code

**Call shape [`evdns_err_to_string`](../net.lm2#L11439):**

```lm2
net\event\libevent\evdns_err_to_string(input_err)
```

**C implementation:** [evdns.c:4067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4067)

Source: [dns.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-285) · [LMX adapter: net.lm2:11432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11432) · [dns.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-292) · [LMX adapter: net.lm2:11432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11432)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c28b906639162a8c"></a>
## `evdns_get_global_base`

Return the global evdns_base created by event_init() and used by the other deprecated functions.

### Arguments

No arguments.

**LMX result type:** `@struct_evdns_base`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_base * evdns_get_global_base ( void )
```

**Native result:** `struct evdns_base *`.

**Call shape [`evdns_get_global_base`](../net.lm2#L15542):**

```lm2
net\event\libevent\evdns_get_global_base()
```

<details>
<summary>Details from the library documentation</summary>

deprecated: This function is deprecated because use of the global
evdns_base is error-prone.

</details>

**C implementation:** [evdns.c:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-383)

Source: [dns_compat.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-74) · [LMX adapter: net.lm2:15536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15536) · [dns_compat.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-82) · [LMX adapter: net.lm2:15536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15536)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cce549c09fbf80d3"></a>
## `evdns_getaddrinfo`

Make a non-blocking getaddrinfo request using the dns_base in 'dns_base'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_base` | `@struct_evdns_base` | Asynchronous DNS resolver context. † |
| `nodename` | `const: @char` | Host name or numeric host address to resolve. † |
| `servname` | `const: @char` | Service name or numeric port text to resolve for the requested host. † |
| `hints_in` | `const: @struct_evutil_addrinfo` | Address-resolution constraints: address family, socket type, protocol and resolution flags. † |
| `cb` | `evdns_getaddrinfo_cb` | Callback receiving the completed asynchronous address-resolution result. † |
| `arg` | `@` | Application context passed to the address-resolution callback. † |

**LMX result type:** `@struct_evdns_getaddrinfo_request`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_getaddrinfo_request * evdns_getaddrinfo ( struct evdns_base * dns_base , const char * nodename , const char * servname , const struct evutil_addrinfo * hints_in , evdns_getaddrinfo_cb cb , void * arg )
```

**Native result:** `struct evdns_getaddrinfo_request *`.

**Call shape [`evdns_getaddrinfo`](../net.lm2#L13491):**

```lm2
net\event\libevent\evdns_getaddrinfo(input_dns_base input_nodename input_servname input_hints_in input_cb input_arg)
```

<details>
<summary>Details from the library documentation</summary>

If we can answer the request immediately (with an error or not!), then we
invoke cb immediately and return NULL.  Otherwise we return
an evdns_getaddrinfo_request and invoke cb later.

When the callback is invoked, we pass as its first argument the error code
that getaddrinfo would return (or 0 for no error).  As its second argument,
we pass the evutil_addrinfo structures we found (or NULL on error).  We
pass 'arg' as the third argument.

Limitations:

- The AI_V4MAPPED and AI_ALL flags are not currently implemented.
- For ai_socktype, we only handle SOCKTYPE_STREAM, SOCKTYPE_UDP, and 0.
- For ai_protocol, we only handle IPPROTO_TCP, IPPROTO_UDP, and 0.

</details>

**C implementation:** [evdns.c:4704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4704)

Source: [dns.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-701) · [LMX adapter: net.lm2:13475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13475) · [dns.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-719) · [LMX adapter: net.lm2:13475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13475)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3b87e7b31e4110b3"></a>
## `evdns_getaddrinfo_cancel`

Cancel an in-progress evdns_getaddrinfo. This MUST NOT be called after the getaddrinfo's callback has been invoked. The resolves will be canceled, and the callback will be invoked with the error EVUTIL_EAI_CANCEL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evdns_getaddrinfo_request` | Pending asynchronous hostname/service-resolution request. † |

```c
EVENT2_EXPORT_SYMBOL void evdns_getaddrinfo_cancel ( struct evdns_getaddrinfo_request * req )
```

**Native result:** `void`.

**Call shape [`evdns_getaddrinfo_cancel`](../net.lm2#L16391):**

```lm2
net\event\libevent\evdns_getaddrinfo_cancel(input_req)
```

<a id="worked-capi_3b87e7b31e4110b3"></a>
**LMX example · `evdns_getaddrinfo_cancel`**

Count calls to `evdns_getaddrinfo_cancel` while processing the next item.

```lm2
if: hasItem
    net\event\libevent\evdns_getaddrinfo_cancel(req)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [evdns.c:4836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4836)

Source: [dns.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-725) · [LMX adapter: net.lm2:16385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16385) · [dns.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-729) · [LMX adapter: net.lm2:16385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16385)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ed1be4a534686786"></a>
## `evdns_init`

Initialize the asynchronous DNS library.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_init ( void )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_init`](../net.lm2#L15478):**

```lm2
net\event\libevent\evdns_init()
```

<details>
<summary>Details from the library documentation</summary>

This function initializes support for non-blocking name resolution by
calling evdns_resolv_conf_parse() on UNIX and
evdns_config_windows_nameservers() on Windows.

deprecated: This function is deprecated because it always uses the current
event base, and is easily confused by multiple calls to event_init(), and
so is not safe for multithreaded use.  Additionally, it allocates a global
structure that only one thread can use. The replacement is
evdns_base_new().

see: evdns_shutdown()

</details>

**C implementation:** [evdns.c:4055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4055)

Source: [dns_compat.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-54) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [dns_compat.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-71) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0a8e0a2dc3c013b7"></a>
## `evdns_nameserver_add`

Add a nameserver.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `ulong` | an IP address in network byte order |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_nameserver_add ( unsigned long int address )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_nameserver_add`](../net.lm2#L17381):**

```lm2
net\event\libevent\evdns_nameserver_add(input_address)
```

<details>
<summary>Details from the library documentation</summary>

The address should be an IPv4 address in network byte order.
The type of address is chosen so that it matches in_addr.s_addr.

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_nameserver_add().

see: evdns_nameserver_ip_add()

</details>

**C implementation:** [evdns.c:2620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2620)

Source: [dns_compat.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-102) · [LMX adapter: net.lm2:17374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-17374) · [dns_compat.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-117) · [LMX adapter: net.lm2:17374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-17374)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_85c60de4273b12f6"></a>
## `evdns_nameserver_ip_add`

Add a nameserver.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip_as_string` | `const: @char` | DNS nameserver IP address, optionally with an explicit port, in textual form. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_nameserver_ip_add ( const char * ip_as_string )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_nameserver_ip_add`](../net.lm2#L10371):**

```lm2
net\event\libevent\evdns_nameserver_ip_add(input_ip_as_string)
```

<details>
<summary>Details from the library documentation</summary>

This wraps the evdns_nameserver_add() function by parsing a string as an IP
address and adds it as a nameserver.

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_nameserver_ip_add().

see: evdns_nameserver_add()

</details>

**C implementation:** [evdns.c:2672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2672)

Source: [dns_compat.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-168) · [LMX adapter: net.lm2:10364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10364) · [dns_compat.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-182) · [LMX adapter: net.lm2:10364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10364)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b64b653ea7facd00"></a>
## `evdns_resolv_conf_parse`

Parse a resolv.conf file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flags` | `int` | any of DNS_OPTION_NAMESERVERS\|DNS_OPTION_SEARCH\|DNS_OPTION_MISC\| DNS_OPTIONS_ALL |
| `filename` | `const: @char` | the path to the resolv.conf file |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_resolv_conf_parse ( int flags , const char * const filename )
```

**Result:** 0 if successful, or various positive error codes if an error
occurred (see above)

**Call shape [`evdns_resolv_conf_parse`](../net.lm2#L11781):**

```lm2
net\event\libevent\evdns_resolv_conf_parse(input_flags input_filename)
```

<details>
<summary>Details from the library documentation</summary>

The 'flags' parameter determines what information is parsed from the
resolv.conf file. See the man page for resolv.conf for the format of this
file.

The following directives are not parsed from the file: sortlist, rotate,
no-check-names, inet6, debug.

If this function encounters an error, the possible return values are: 1 =
failed to open file, 2 = failed to stat file, 3 = file too large, 4 = out of
memory, 5 = short read from file, 6 = no nameservers listed in the file

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_resolv_conf_parse().

see: resolv.conf(3), evdns_config_windows_nameservers()

</details>

**C implementation:** [evdns.c:3728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3728)

Source: [dns_compat.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-270) · [LMX adapter: net.lm2:11772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11772) · [dns_compat.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-296) · [LMX adapter: net.lm2:11772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11772)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_040544eb9f3899d0"></a>
## `evdns_resolve_ipv4`

Lookup an A record for a given name.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const: @char` | a DNS hostname |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `@` | an argument to pass to the callback function |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_resolve_ipv4 ( const char * name , int flags , evdns_callback_type callback , void * ptr )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_resolve_ipv4`](../net.lm2#L11574):**

```lm2
net\event\libevent\evdns_resolve_ipv4(input_name input_flags input_callback input_ptr)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_resolve_ipv4().

see: evdns_resolve_ipv6(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6()

</details>

**C implementation:** [evdns.c:2945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2945)

Source: [dns_compat.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-184) · [LMX adapter: net.lm2:11561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11561) · [dns_compat.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-199) · [LMX adapter: net.lm2:11561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11561)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e0a3d05a8394a85c"></a>
## `evdns_resolve_ipv6`

Lookup an AAAA record for a given name.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const: @char` | a DNS hostname |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `@` | an argument to pass to the callback function |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_resolve_ipv6 ( const char * name , int flags , evdns_callback_type callback , void * ptr )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_resolve_ipv6`](../net.lm2#L11584):**

```lm2
net\event\libevent\evdns_resolve_ipv6(input_name input_flags input_callback input_ptr)
```

<details>
<summary>Details from the library documentation</summary>

see: evdns_resolve_ipv4(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6()

</details>

**C implementation:** [evdns.c:2983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2983)

Source: [dns_compat.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-201) · [LMX adapter: net.lm2:11561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11561) · [dns_compat.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-212) · [LMX adapter: net.lm2:11561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11561)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_01dc36860f7d1a5b"></a>
## `evdns_resolve_reverse`

Lookup a PTR record for a given IP address.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `const: @struct_in_addr` | an IPv4 address |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `@` | an argument to pass to the callback function |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_resolve_reverse ( const struct in_addr * in , int flags , evdns_callback_type callback , void * ptr )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_resolve_reverse`](../net.lm2#L12082):**

```lm2
net\event\libevent\evdns_resolve_reverse(input_in input_flags input_callback input_ptr)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_resolve_reverse().

see: evdns_resolve_reverse_ipv6()

</details>

**C implementation:** [evdns.c:3018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3018)

Source: [dns_compat.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-217) · [LMX adapter: net.lm2:12069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12069) · [dns_compat.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-232) · [LMX adapter: net.lm2:12069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12069)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9fb0ad58aaf8746d"></a>
## `evdns_resolve_reverse_ipv6`

Lookup a PTR record for a given IPv6 address.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `const: @struct_in6_addr` | an IPv6 address |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `@` | an argument to pass to the callback function |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_resolve_reverse_ipv6 ( const struct in6_addr * in , int flags , evdns_callback_type callback , void * ptr )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_resolve_reverse_ipv6`](../net.lm2#L12064):**

```lm2
net\event\libevent\evdns_resolve_reverse_ipv6(input_in input_flags input_callback input_ptr)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_resolve_reverse_ipv6().

see: evdns_resolve_reverse_ipv6()

</details>

**C implementation:** [evdns.c:3058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3058)

Source: [dns_compat.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-234) · [LMX adapter: net.lm2:12051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12051) · [dns_compat.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-249) · [LMX adapter: net.lm2:12051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12051)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_981755167c6bbbd1"></a>
## `evdns_resume`

Resume normal operation and continue any suspended resolve requests.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_resume ( void )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_resume`](../net.lm2#L15485):**

```lm2
net\event\libevent\evdns_resume()
```

<details>
<summary>Details from the library documentation</summary>

Re-attempt resolves left in limbo after an earlier call to
evdns_clear_nameservers_and_suspend().

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_resume().

see: evdns_clear_nameservers_and_suspend()

</details>

**C implementation:** [evdns.c:2499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2499)

Source: [dns_compat.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-152) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [dns_compat.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-166) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eb6a83188878671b"></a>
## `evdns_search_add`

Add a domain to the list of search domains

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `domain` | `const: @char` | the domain to be added to the search list |

```c
EVENT2_EXPORT_SYMBOL void evdns_search_add ( const char * domain )
```

**Native result:** `void`.

**Call shape [`evdns_search_add`](../net.lm2#L10349):**

```lm2
net\event\libevent\evdns_search_add(input_domain)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_search_add().

</details>

**C implementation:** [evdns.c:3181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3181)

Source: [dns_compat.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-308) · [LMX adapter: net.lm2:10344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10344) · [dns_compat.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-318) · [LMX adapter: net.lm2:10344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10344)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_afe93db6ce0b69e1"></a>
## `evdns_search_clear`

Clear the list of search domains.

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL void evdns_search_clear ( void )
```

**Native result:** `void`.

**Call shape [`evdns_search_clear`](../net.lm2#L15613):**

```lm2
net\event\libevent\evdns_search_clear()
```

<details>
<summary>Details from the library documentation</summary>

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_search_clear().

</details>

**C implementation:** [evdns.c:3131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3131)

Source: [dns_compat.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-298) · [LMX adapter: net.lm2:15600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600) · [dns_compat.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-306) · [LMX adapter: net.lm2:15600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f2e3f52ddc9703a3"></a>
## `evdns_search_ndots_set`

Set the 'ndots' parameter for searches.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndots` | `const: int` | the new ndots parameter |

```c
EVENT2_EXPORT_SYMBOL void evdns_search_ndots_set ( const int ndots )
```

**Native result:** `void`.

**Call shape [`evdns_search_ndots_set`](../net.lm2#L10429):**

```lm2
net\event\libevent\evdns_search_ndots_set(input_ndots)
```

<details>
<summary>Details from the library documentation</summary>

Sets the number of dots which, when found in a name, causes
the first query to be without any search domain.

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_search_ndots_set().

</details>

**C implementation:** [evdns.c:3195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3195)

Source: [dns_compat.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-320) · [LMX adapter: net.lm2:10424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10424) · [dns_compat.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-333) · [LMX adapter: net.lm2:10424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10424)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_381cc6042d1846c0"></a>
## `evdns_server_request_add_a_reply`

exported function

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Incoming DNS query handled by the DNS server callback. † |
| `name` | `const: @char` | DNS owner name of the reply record. † |
| `n` | `int` | Number of IP addresses included in the DNS reply. † |
| `addrs` | `const: @` | Array of binary IPv4/IPv6 addresses returned in the DNS answer. † |
| `ttl` | `int` | Time to live in seconds attached to the DNS reply record. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_a_reply ( struct evdns_server_request * req , const char * name , int n , const void * addrs , int ttl )
```

**Native result:** `int`.

**Call shape [`evdns_server_request_add_a_reply`](../net.lm2#L13701):**

```lm2
net\event\libevent\evdns_server_request_add_a_reply(input_req input_name input_n input_addrs input_ttl)
```

**C implementation:** [evdns.c:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1851)

Source: [evdns.c:1849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1849) · [dns.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-671) · [LMX adapter: net.lm2:13687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13687)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2e5760c67a7bafc9"></a>
## `evdns_server_request_add_aaaa_reply`

exported function

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Incoming DNS query handled by the DNS server callback. † |
| `name` | `const: @char` | DNS owner name of the reply record. † |
| `n` | `int` | Number of IP addresses included in the DNS reply. † |
| `addrs` | `const: @` | Array of binary IPv4/IPv6 addresses returned in the DNS answer. † |
| `ttl` | `int` | Time to live in seconds attached to the DNS reply record. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_aaaa_reply ( struct evdns_server_request * req , const char * name , int n , const void * addrs , int ttl )
```

**Native result:** `int`.

**Call shape [`evdns_server_request_add_aaaa_reply`](../net.lm2#L13711):**

```lm2
net\event\libevent\evdns_server_request_add_aaaa_reply(input_req input_name input_n input_addrs input_ttl)
```

**C implementation:** [evdns.c:1860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1860)

Source: [evdns.c:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1858) · [dns.h:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-673) · [LMX adapter: net.lm2:13687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13687)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b81c8bbe519985c0"></a>
## `evdns_server_request_add_cname_reply`

exported function

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Incoming DNS query handled by the DNS server callback. † |
| `name` | `const: @char` | DNS owner name of the reply record. † |
| `cname` | `const: @char` | Canonical DNS name used as the CNAME record target. † |
| `ttl` | `int` | Time to live in seconds attached to the DNS reply record. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_cname_reply ( struct evdns_server_request * req , const char * name , const char * cname , int ttl )
```

**Native result:** `int`.

**Call shape [`evdns_server_request_add_cname_reply`](../net.lm2#L13682):**

```lm2
net\event\libevent\evdns_server_request_add_cname_reply(input_req input_name input_cname input_ttl)
```

**C implementation:** [evdns.c:1893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1893)

Source: [evdns.c:1891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1891) · [dns.h:677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-677) · [LMX adapter: net.lm2:13671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13671)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_66b6066da8cddcab"></a>
## `evdns_server_request_add_ptr_reply`

exported function

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Incoming DNS query handled by the DNS server callback. † |
| `in` | `@struct_in_addr` | IPv4 address for which the reverse PTR answer is constructed. † |
| `inaddr_name` | `const: @char` | Reverse-DNS name supplied for the PTR answer. † |
| `hostname` | `const: @char` | Host name or network address of the peer. † |
| `ttl` | `int` | Time to live in seconds attached to the DNS reply record. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_ptr_reply ( struct evdns_server_request * req , struct in_addr * in , const char * inaddr_name , const char * hostname , int ttl )
```

**Native result:** `int`.

**Call shape [`evdns_server_request_add_ptr_reply`](../net.lm2#L13776):**

```lm2
net\event\libevent\evdns_server_request_add_ptr_reply(input_req input_in input_inaddr_name input_hostname input_ttl)
```

**C implementation:** [evdns.c:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1869)

Source: [evdns.c:1867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1867) · [dns.h:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-675) · [LMX adapter: net.lm2:13763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13763)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_43ea2308600523bd"></a>
## `evdns_server_request_add_reply`

Functions to add an answer to an in-progress DNS reply.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Incoming DNS query handled by the DNS server callback. † |
| `section` | `int` | DNS reply section into which the record is inserted. † |
| `name` | `const: @char` | DNS owner name of the reply record. † |
| `type` | `int` | DNS resource-record type of the inserted answer. † |
| `dns_class` | `int` | DNS class of the inserted answer. † |
| `ttl` | `int` | Time to live in seconds attached to the DNS reply record. † |
| `datalen` | `int` | Length or extent of the data referenced by `data`. † |
| `is_name` | `int` | Whether the record payload should be encoded as a DNS name. † |
| `data` | `const: @char` | Type-specific DNS record payload to include in the answer. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_reply ( struct evdns_server_request * req , int section , const char * name , int type , int dns_class , int ttl , int datalen , int is_name , const char * data )
```

**Native result:** `int`.

**Call shape [`evdns_server_request_add_reply`](../net.lm2#L13758):**

```lm2
net\event\libevent\evdns_server_request_add_reply(input_req input_section input_name input_type input_dns_class input_ttl input_datalen input_is_name input_data)
```

<details>
<summary>Details from the library documentation</summary>

exported function

</details>

**C implementation:** [evdns.c:1778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1778)

Source: [evdns.c:1776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1776) · [dns.h:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-666) · [LMX adapter: net.lm2:13740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13740) · [dns.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-669) · [LMX adapter: net.lm2:13740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13740)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ac091d22e584d78b"></a>
## `evdns_server_request_drop`

Free a DNS request without sending back a reply.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Incoming DNS query handled by the DNS server callback. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_drop ( struct evdns_server_request * req )
```

**Native result:** `int`.

**Call shape [`evdns_server_request_drop`](../net.lm2#L16412):**

```lm2
net\event\libevent\evdns_server_request_drop(input_req)
```

<a id="worked-capi_ac091d22e584d78b"></a>
**LMX example · `evdns_server_request_drop`**

Compare the result of `evdns_server_request_drop` with a reference value `expected` of the same type.

```lm2
int:
    observed := net\event\libevent\evdns_server_request_drop(req)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

exported function

</details>

**C implementation:** [evdns.c:2156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2156)

Source: [evdns.c:2154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2154) · [dns.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-684) · [LMX adapter: net.lm2:16406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16406) · [dns.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-688) · [LMX adapter: net.lm2:16406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16406)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0cbbb6b3e89a932b"></a>
## `evdns_server_request_get_requesting_addr`

Get the address that made a DNS request.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Incoming DNS query handled by the DNS server callback. † |
| `sa` | `@struct_sockaddr` | Destination for the DNS requester socket address. † |
| `addr_len` | `int` | Capacity of the destination socket-address buffer in bytes. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_get_requesting_addr ( struct evdns_server_request * req , struct sockaddr * sa , int addr_len )
```

**Native result:** `int`.

**Call shape [`evdns_server_request_get_requesting_addr`](../net.lm2#L13791):**

```lm2
net\event\libevent\evdns_server_request_get_requesting_addr(input_req input_sa input_addr_len)
```

<details>
<summary>Details from the library documentation</summary>

exported function

</details>

**C implementation:** [evdns.c:2165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2165)

Source: [evdns.c:2163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2163) · [dns.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-690) · [LMX adapter: net.lm2:13781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13781) · [dns.h:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-694) · [LMX adapter: net.lm2:13781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13781)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a1a786dcc153bc7a"></a>
## `evdns_server_request_respond`

Send back a response to a DNS request, and free the request structure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Incoming DNS query handled by the DNS server callback. † |
| `err` | `int` | DNS response error/status code to send to the requester. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_respond ( struct evdns_server_request * req , int err )
```

**Native result:** `int`.

**Call shape [`evdns_server_request_respond`](../net.lm2#L13724):**

```lm2
net\event\libevent\evdns_server_request_respond(input_req input_err)
```

<details>
<summary>Details from the library documentation</summary>

exported function

</details>

**C implementation:** [evdns.c:2008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2008)

Source: [evdns.c:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-2006) · [dns.h:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-679) · [LMX adapter: net.lm2:13716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13716) · [dns.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-683) · [LMX adapter: net.lm2:13716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13716)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_10e2d0e9ad3ea970"></a>
## `evdns_server_request_set_flags`

Sets some flags in a reply we're building. Allows setting of the AA or RD flags

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Incoming DNS query handled by the DNS server callback. † |
| `flags` | `int` | DNS server/record setup flags defined for this particular libevent DNS operation. † |

```c
EVENT2_EXPORT_SYMBOL void evdns_server_request_set_flags ( struct evdns_server_request * req , int flags )
```

**Native result:** `void`.

**Call shape [`evdns_server_request_set_flags`](../net.lm2#L13735):**

```lm2
net\event\libevent\evdns_server_request_set_flags(input_req input_flags)
```

<details>
<summary>Details from the library documentation</summary>

exported function

</details>

**C implementation:** [evdns.c:1902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1902)

Source: [evdns.c:1900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1900) · [dns.h:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-660) · [LMX adapter: net.lm2:13728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13728) · [dns.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-664) · [LMX adapter: net.lm2:13728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13728)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_14a2f8295f36de73"></a>
## `evdns_set_log_fn`

Set the callback function to handle DNS log messages. If this callback is not set, evdns log messages are handled with the regular Libevent logging system.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `evdns_debug_log_fn_type` | the callback to be invoked when a log message is generated |

```c
EVENT2_EXPORT_SYMBOL void evdns_set_log_fn ( evdns_debug_log_fn_type fn )
```

**Native result:** `void`.

**Call shape [`evdns_set_log_fn`](../net.lm2#L10728):**

```lm2
net\event\libevent\evdns_set_log_fn(input_fn)
```

**C implementation:** [evdns.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-439)

Source: [dns.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-567) · [LMX adapter: net.lm2:10722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10722) · [dns.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-575) · [LMX adapter: net.lm2:10722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10722)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7bc999be1e9ea6bd"></a>
## `evdns_set_option`

Set the value of a configuration option.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `option` | `const: @char` | the name of the configuration option to be modified |
| `val` | `const: @char` | the value to be set |
| `flags` | `int` | Ignored. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_set_option ( const char * option , const char * val , int flags )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`evdns_set_option`](../net.lm2#L11479):**

```lm2
net\event\libevent\evdns_set_option(input_option input_val input_flags)
```

<details>
<summary>Details from the library documentation</summary>

The currently available configuration options are:

ndots, timeout, max-timeouts, max-inflight, and attempts

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_set_option().

</details>

**C implementation:** [evdns.c:3576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-3576)

Source: [dns_compat.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-251) · [LMX adapter: net.lm2:11469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11469) · [dns_compat.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-268) · [LMX adapter: net.lm2:11469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11469)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e681641ccf39b6aa"></a>
## `evdns_set_random_bytes_fn`

Set a callback used to generate random bytes. By default, we use the same function as passed to evdns_set_transaction_id_fn to generate bytes two at a time. If a function is provided here, it's also used to generate transaction IDs.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `evdns_set_random_bytes_fn_fn_callback` | Random-byte generator used for DNS request randomization. † |

```c
EVENT2_EXPORT_SYMBOL void evdns_set_random_bytes_fn ( void ( * fn ) ( char * , size_t ) )
```

**Native result:** `void`.

**Call shape [`evdns_set_random_bytes_fn`](../net.lm2#L10776):**

```lm2
net\event\libevent\evdns_set_random_bytes_fn(input_fn)
```

<details>
<summary>Details from the library documentation</summary>

NOTE: This function has no effect in Libevent 2.0.4-alpha and later,
since Libevent now provides its own secure RNG.

</details>

**C implementation:** [evdns.c:1327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1327)

Source: [dns.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-590) · [LMX adapter: net.lm2:10769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10769) · [dns.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-600) · [LMX adapter: net.lm2:10769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10769)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_95dccda8052e2146"></a>
## `evdns_set_transaction_id_fn`

Set a callback that will be invoked to generate transaction IDs. By default, we pick transaction IDs based on the current clock time, which is bad for security.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `evdns_set_transaction_id_fn_fn_callback` | the new callback, or NULL to use the default.  NOTE: This function has no effect in Libevent 2.0.4-alpha and later, since Libevent now provides its own secure RNG. |

```c
EVENT2_EXPORT_SYMBOL void evdns_set_transaction_id_fn ( ev_uint16_t ( * fn ) ( void ) )
```

**Native result:** `void`.

**Call shape [`evdns_set_transaction_id_fn`](../net.lm2#L10800):**

```lm2
net\event\libevent\evdns_set_transaction_id_fn(input_fn)
```

**C implementation:** [evdns.c:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-1322)

Source: [dns.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-577) · [LMX adapter: net.lm2:10793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10793) · [dns.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns.h&lang=en#line-588) · [LMX adapter: net.lm2:10793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10793)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b761cb3f5bd608a4"></a>
## `evdns_shutdown`

Shut down the asynchronous DNS resolver and terminate all active requests.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fail_requests` | `int` | if zero, active requests will be aborted; if non-zero, active requests will return DNS_ERR_SHUTDOWN. |

```c
EVENT2_EXPORT_SYMBOL void evdns_shutdown ( int fail_requests )
```

**Native result:** `void`.

**Call shape [`evdns_shutdown`](../net.lm2#L11464):**

```lm2
net\event\libevent\evdns_shutdown(input_fail_requests)
```

<details>
<summary>Details from the library documentation</summary>

If the 'fail_requests' option is enabled, all active requests will return
an empty result with the error flag set to DNS_ERR_SHUTDOWN. Otherwise,
the requests will be silently discarded.

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_shutdown().

see: evdns_init()

</details>

**C implementation:** [evdns.c:4185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=en#line-4185)

Source: [dns_compat.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-84) · [LMX adapter: net.lm2:11458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11458) · [dns_compat.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fdns_compat.h&lang=en#line-100) · [LMX adapter: net.lm2:11458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11458)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_aa37703d68629e10"></a>
## `event_active`

Make an event active.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ev` | `@struct_event` | an event to make active. |
| `res` | `int` | a set of flags to pass to the event's callback. |
| `ncalls` | `short` | an obsolete argument: this is ignored. |

```c
EVENT2_EXPORT_SYMBOL void event_active ( struct event * ev , int res , short ncalls )
```

**Native result:** `void`.

**Call shape [`event_active`](../net.lm2#L14367):**

```lm2
net\event\libevent\active(input_ev input_res input_ncalls)
```

<details>
<summary>Details from the library documentation</summary>

You can use this function on a pending or a non-pending event to make it
active, so that its callback will be run by event_base_dispatch() or
event_base_loop().

One common use in multithreaded programs is to wake the thread running
event_base_loop() from another thread.

</details>

**C implementation:** [event.c:2915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2915)

Source: [event.h:1276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1276) · [LMX adapter: net.lm2:14358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14358) · [event.h:1291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1291) · [LMX adapter: net.lm2:14358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14358)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2778bef8bf38c4f4"></a>
## `event_add`

Add an event to the set of pending events.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ev` | `@struct_event` | an event struct initialized via event_assign() or event_new() |
| `timeout` | `const: @struct_timeval` | the maximum amount of time to wait for the event, or NULL to wait forever |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_add ( struct event * ev , const struct timeval * timeout )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`event_add`](../net.lm2#L14381):**

```lm2
net\event\libevent\add(input_ev input_timeout)
```

<details>
<summary>Details from the library documentation</summary>

The function event_add() schedules the execution of the event 'ev' when the
condition specified by event_assign() or event_new() occurs, or when the time
specified in timeout has elapsed.  If a timeout is NULL, no timeout
occurs and the function will only be
called if a matching event occurs.  The event in the
ev argument must be already initialized by event_assign() or event_new()
and may not be used
in calls to event_assign() until it is no longer pending.

If the event in the ev argument already has a scheduled timeout, calling
event_add() replaces the old timeout with the new one if tv is non-NULL.

see: event_del(), event_assign(), event_new()

</details>

**C implementation:** [event.c:2498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2498)

Source: [event.h:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1211) · [LMX adapter: net.lm2:14372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14372) · [event.h:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1233) · [LMX adapter: net.lm2:14372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14372)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_51b37fa35eef5070"></a>
## `event_assign`

Prepare a new, already-allocated event structure to be added.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event` | Registered event containing its trigger and callback state. † |
| `arg2` | `@struct_event_base` | Event-loop instance managing registered events. † |
| `arg3` | `evutil_socket_t` | Socket descriptor or signal number associated with the event. † |
| `arg4` | `short` | Read/write/signal/persistence event flags to register. † |
| `arg5` | `event_callback_fn` | Callback invoked when the assigned event becomes active. † |
| `arg6` | `@` | Application context passed to the assigned event callback. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_assign ( struct event * , struct event_base * , evutil_socket_t , short , event_callback_fn , void * )
```

**Result:** 0 if success, or -1 on invalid arguments.

**Call shape [`event_assign`](../net.lm2#L14403):**

```lm2
net\event\libevent\assign(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

<details>
<summary>Details from the library documentation</summary>

The function event_assign() prepares the event structure ev to be used
in future calls to event_add() and event_del().  Unlike event_new(), it
doesn't allocate memory itself: it requires that you have already
allocated a struct event, probably on the heap.  Doing this will
typically make your code depend on the size of the event structure, and
thereby create incompatibility with future versions of Libevent.

The easiest way to avoid this problem is just to use event_new() and
event_free() instead.

A slightly harder way to future-proof your code is to use
event_get_struct_event_size() to determine the required size of an event
at runtime.

Note that it is NOT safe to call this function on an event that is
active or pending.  Doing so WILL corrupt internal data structures in
Libevent, and lead to strange, hard-to-diagnose bugs.  You _can_ use
event_assign to change an existing event, but only if it is not active
or pending!

The arguments for this function, and the behavior of the events that it
makes, are as for event_new().

see: event_new(), event_add(), event_del(), event_base_once(),
event_get_struct_event_size()

</details>

**C implementation:** [event.c:2127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2127)

Source: [event.h:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1093) · [LMX adapter: net.lm2:14386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14386) · [event.h:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1132) · [LMX adapter: net.lm2:14386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14386)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cfa23c3fd857adaf"></a>
## `event_base_active_by_fd`

Activates all pending events for the given fd and event mask.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | the event_base on which to activate the events. |
| `fd` | `evutil_socket_t` | An fd to active events on. |
| `events` | `short` | One or more of EV_{READ,WRITE,TIMEOUT}. |

```c
EVENT2_EXPORT_SYMBOL void event_base_active_by_fd ( struct event_base * base , evutil_socket_t fd , short events )
```

**Native result:** `void`.

**Call shape [`event_base_active_by_fd`](../net.lm2#L13929):**

```lm2
net\event\libevent\base_active_by_fd(input_base input_fd input_events)
```

<details>
<summary>Details from the library documentation</summary>

This function activates pending events only.  Events which have not been
added will not become active.

</details>

**C implementation:** [event.c:3840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3840)

Source: [event.h:1562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1562) · [LMX adapter: net.lm2:13920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13920) · [event.h:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1573) · [LMX adapter: net.lm2:13920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13920)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_62734ad1bcca81ce"></a>
## `event_base_active_by_signal`

Activates all pending signals with a given signal number

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | the event_base on which to activate the events. |
| `sig` | `int` | Signal number whose registered events should be activated. † |

```c
EVENT2_EXPORT_SYMBOL void event_base_active_by_signal ( struct event_base * base , int sig )
```

**Native result:** `void`.

**Call shape [`event_base_active_by_signal`](../net.lm2#L14004):**

```lm2
net\event\libevent\base_active_by_signal(input_base input_sig)
```

<a id="worked-capi_62734ad1bcca81ce"></a>
**LMX example · `event_base_active_by_signal`**

Count calls to `base_active_by_signal` while processing the next item.

```lm2
if: hasItem
    net\event\libevent\base_active_by_signal(base sig)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

<details>
<summary>Details from the library documentation</summary>

This function activates pending events only.  Events which have not been
added will not become active.

</details>

**C implementation:** [event.c:3876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3876)

Source: [event.h:1575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1575) · [LMX adapter: net.lm2:13997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13997) · [event.h:1585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1585) · [LMX adapter: net.lm2:13997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13997)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_32409816402c5b1f"></a>
## `event_base_dispatch`

Event dispatching loop

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_dispatch ( struct event_base * )
```

**Result:** 0 if successful, -1 if an error occurred, or 1 if we exited because
no events were pending or active.

**Call shape [`event_base_dispatch`](../net.lm2#L16477):**

```lm2
net\event\libevent\base_dispatch(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

This loop will run the event base until either there are no more pending or
active, or until something calls event_base_loopbreak() or
event_base_loopexit().

see: event_base_loop()

</details>

**C implementation:** [event.c:1829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1829)

Source: [event.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-359) · [LMX adapter: net.lm2:16470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-373) · [LMX adapter: net.lm2:16470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.c:1829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1829)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c84316023cb6570f"></a>
## `event_base_dump_events`

Writes a human-readable description of all inserted and/or active events to a provided stdio stream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |
| `arg2` | `@FILE` | C file stream used by the operation. † |

```c
EVENT2_EXPORT_SYMBOL void event_base_dump_events ( struct event_base * , FILE * )
```

**Native result:** `void`.

**Call shape [`event_base_dump_events`](../net.lm2#L14046):**

```lm2
net\event\libevent\base_dump_events(input_arg1 input_arg2)
```

<details>
<summary>Details from the library documentation</summary>

This is intended for debugging; its format is not guaranteed to be the same
between libevent versions.

</details>

**C implementation:** [event.c:3828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3828)

Source: [event.h:1548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1548) · [LMX adapter: net.lm2:14039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14039) · [event.h:1559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1559) · [LMX adapter: net.lm2:14039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14039) · [event.c:3828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3828)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_16e4f7480de8b912"></a>
## `event_base_foreach_event`

Iterate over all added or active events events in an event loop, and invoke a given callback on each one.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | An event_base on which to scan the events. |
| `fn` | `event_base_foreach_event_cb` | A callback function to receive the events. |
| `arg` | `@` | An argument passed to the callback function. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_foreach_event ( struct event_base * base , event_base_foreach_event_cb fn , void * arg )
```

**Result:** 0 if we iterated over every event, or the value returned by the
callback function if the loop exited early.

**Call shape [`event_base_foreach_event`](../net.lm2#L13857):**

```lm2
net\event\libevent\base_foreach_event(input_base input_fn input_arg)
```

<details>
<summary>Details from the library documentation</summary>

The callback must not call any function that modifies the event base, that
modifies any event in the event base, or that adds or removes any event to
the event base.  Doing so is unsupported and will lead to undefined
behavior -- likely, to crashes.

event_base_foreach_event() holds a lock on the event_base() for the whole
time it's running: slow callbacks are not advisable.

Note that Libevent adds some events of its own to make pieces of its
functionality work.  You must not assume that the only events you'll
encounter will be the ones you added yourself.

The callback function must return 0 to continue iteration, or some other
integer to stop iterating.

</details>

**C implementation:** [event.c:3813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3813)

Source: [event.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1592) · [LMX adapter: net.lm2:13845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13845) · [event.h:1618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1618) · [LMX adapter: net.lm2:13845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13845)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4a48b24cff169686"></a>
## `event_base_free`

Deallocate all memory associated with an event_base, and free the base.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |

```c
EVENT2_EXPORT_SYMBOL void event_base_free ( struct event_base * )
```

**Native result:** `void`.

**Call shape [`event_base_free`](../net.lm2#L16514):**

```lm2
net\event\libevent\base_free(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

Note that this function will not close any fds or free any memory passed
to event_new as the argument to callback.

If there are any pending finalizer callbacks, this function will invoke
them.

</details>

**C implementation:** [event.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-955)

Source: [event.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-680) · [LMX adapter: net.lm2:16509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16509) · [event.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-692) · [LMX adapter: net.lm2:16509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16509) · [event.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-955)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_09bd217470e59479"></a>
## `event_base_free_nofinalize`

As event_base_free, but do not run finalizers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |

```c
EVENT2_EXPORT_SYMBOL void event_base_free_nofinalize ( struct event_base * )
```

**Native result:** `void`.

**Call shape [`event_base_free_nofinalize`](../net.lm2#L16520):**

```lm2
net\event\libevent\base_free_nofinalize(input_arg1)
```

**C implementation:** [event.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-949)

Source: [event.h:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-694) · [LMX adapter: net.lm2:16509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16509) · [event.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-698) · [LMX adapter: net.lm2:16509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16509) · [event.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-949)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_92c9cde96a6fb1d2"></a>
## `event_base_get_features`

Return a bitmask of the features implemented by an event base. This will be a bitwise OR of one or more of the values of event_method_feature

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `const: @struct_event_base` | Event-loop instance managing registered events. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_get_features ( const struct event_base * base )
```

**Native result:** `int`.

**Call shape [`event_base_get_features`](../net.lm2#L15792):**

```lm2
net\event\libevent\base_get_features(input_base)
```

<details>
<summary>Details from the library documentation</summary>

see: event_method_feature

</details>

**C implementation:** [event.c:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-564)

Source: [event.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-576) · [LMX adapter: net.lm2:15785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15785) · [event.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-584) · [LMX adapter: net.lm2:15785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15785)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2b7b0bbd45a3ad46"></a>
## `event_base_get_max_events`

Get the maximum number of events in a given event_base as specified in the flags.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |
| `arg2` | `uint` | Mask selecting which registered/active/virtual event categories to count. † |
| `arg3` | `int` | Whether to reset the recorded maximum after querying it. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_get_max_events ( struct event_base * , unsigned int , int )
```

**Result:** the number of events specified in the flags

**Call shape [`event_base_get_max_events`](../net.lm2#L14240):**

```lm2
net\event\libevent\base_get_max_events(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [event.c:1315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1315)

Source: [event.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-443) · [LMX adapter: net.lm2:14229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14229) · [event.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-454) · [LMX adapter: net.lm2:14229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14229) · [event.c:1315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1315)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_59469cea266f6a57"></a>
## `event_base_get_method`

Get the kernel event notification mechanism used by Libevent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @struct_event_base` | Event-loop instance managing registered events. † |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * event_base_get_method ( const struct event_base * )
```

**Result:** a string identifying the kernel event mechanism (kqueue, epoll, etc.)

**Call shape [`event_base_get_method`](../net.lm2#L15781):**

```lm2
net\event\libevent\base_get_method(input_arg1)
```

**C implementation:** [event.c:1835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1835)

Source: [event.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-375) · [LMX adapter: net.lm2:15774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15774) · [event.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-382) · [LMX adapter: net.lm2:15774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15774) · [event.c:1835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1835)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_908f177a39f2cda5"></a>
## `event_base_get_npriorities`

Get the number of different event priorities.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `eb` | `@struct_event_base` | the event_base structure returned by event_base_new() |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_get_npriorities ( struct event_base * eb )
```

**Result:** Number of different event priorities

**Call shape [`event_base_get_npriorities`](../net.lm2#L16589):**

```lm2
net\event\libevent\base_get_npriorities(input_eb)
```

<details>
<summary>Details from the library documentation</summary>

see: event_base_priority_init()

</details>

**C implementation:** [event.c:1280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1280)

Source: [event.h:1471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1471) · [LMX adapter: net.lm2:16582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16582) · [event.h:1479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1479) · [LMX adapter: net.lm2:16582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16582)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f39065169f2b00fa"></a>
## `event_base_get_num_events`

Gets the number of events in event_base, as specified in the flags.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |
| `arg2` | `uint` | Mask selecting which registered/active/virtual event categories to count. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_get_num_events ( struct event_base * , unsigned int )
```

**Result:** the number of events specified in the flags

**Call shape [`event_base_get_num_events`](../net.lm2#L14224):**

```lm2
net\event\libevent\base_get_num_events(input_arg1 input_arg2)
```

<a id="worked-capi_f39065169f2b00fa"></a>
**LMX example · `event_base_get_num_events`**

Compare the result of `base_get_num_events` with a threshold of 16, including the boundary.

```lm2
int:
    measured := net\event\libevent\base_get_num_events(inputStructEventBase1 inputUint2)
    atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

Since event base has some internal events added to make some of its
functionalities work, EVENT_BASE_COUNT_ADDED may return more than the
number of events you added using event_add().

If you pass EVENT_BASE_COUNT_ACTIVE and EVENT_BASE_COUNT_ADDED together, an
active event will be counted twice. However, this might not be the case in
future libevent versions.  The return value is an indication of the work
load, but the user shouldn't rely on the exact value as this may change in
the future.

</details>

**C implementation:** [event.c:1294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1294)

Source: [event.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-422) · [LMX adapter: net.lm2:14215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14215) · [event.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-441) · [LMX adapter: net.lm2:14215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14215) · [event.c:1294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1294)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6dda938c70b4c28b"></a>
## `event_base_get_running_event`

If called from within the callback for an event, returns that event.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | Event-loop instance managing registered events. † |

**LMX result type:** `@struct_event`.

```c
EVENT2_EXPORT_SYMBOL struct event * event_base_get_running_event ( struct event_base * base )
```

**Native result:** `struct event *`.

**Call shape [`event_base_get_running_event`](../net.lm2#L16555):**

```lm2
net\event\libevent\base_get_running_event(input_base)
```

<details>
<summary>Details from the library documentation</summary>

The behavior of this function is not defined when called from outside the
callback function for an event.

</details>

**C implementation:** [event.c:2208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2208)

Source: [event.h:1309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1309) · [LMX adapter: net.lm2:16549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16549) · [event.h:1316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1316) · [LMX adapter: net.lm2:16549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16549)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1076e3ce8a395c35"></a>
## `event_base_gettimeofday_cached`

Sets 'tv' to the current time (as returned by gettimeofday()), looking at the cached value in 'base' if possible, and calling gettimeofday() or clock_gettime() as appropriate if there is no cached time.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | Event-loop instance managing registered events. † |
| `tv` | `@struct_timeval` | Receives the event loop cached wall-clock time. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_gettimeofday_cached ( struct event_base * base , struct timeval * tv )
```

**Native result:** `int`.

**Call shape [`event_base_gettimeofday_cached`](../net.lm2#L14210):**

```lm2
net\event\libevent\base_gettimeofday_cached(input_base input_tv)
```

<details>
<summary>Details from the library documentation</summary>

Generally, this value will only be cached while actually
processing event callbacks, and may be very inaccurate if your
callbacks take a long time to execute.

Returns 0 on success, negative on failure.

</details>

**C implementation:** [event.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-438)

Source: [event.h:1621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1621) · [LMX adapter: net.lm2:14201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14201) · [event.h:1633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1633) · [LMX adapter: net.lm2:14201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14201)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f4c02001c59e8b83"></a>
## `event_base_got_break`

Checks if the event loop was told to abort immediately by event_base_loopbreak().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_got_break ( struct event_base * )
```

**Result:** true if event_base_loopbreak() was called on this event base,
or 0 otherwise

**Call shape [`event_base_got_break`](../net.lm2#L16484):**

```lm2
net\event\libevent\base_got_break(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

This function will return true for an event_base at every point after
event_base_loopbreak() is called, until the event loop is next entered.

see: event_base_loopbreak()
see: event_base_got_exit()

</details>

**C implementation:** [event.c:1909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1909)

Source: [event.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-897) · [LMX adapter: net.lm2:16470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.h:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-910) · [LMX adapter: net.lm2:16470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.c:1909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1909)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_31fd4ec49747bbb6"></a>
## `event_base_got_exit`

Checks if the event loop was told to exit by event_base_loopexit().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_got_exit ( struct event_base * )
```

**Result:** true if event_base_loopexit() was called on this event base,
or 0 otherwise

**Call shape [`event_base_got_exit`](../net.lm2#L16491):**

```lm2
net\event\libevent\base_got_exit(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

This function will return true for an event_base at every point after
event_loopexit() is called, until the event loop is next entered.

see: event_base_loopexit()
see: event_base_got_break()

</details>

**C implementation:** [event.c:1919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1919)

Source: [event.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-882) · [LMX adapter: net.lm2:16470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-895) · [LMX adapter: net.lm2:16470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.c:1919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1919)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4fef9bfbb6a0040c"></a>
## `event_base_init_common_timeout`

Prepare an event_base to use a large number of timeouts with the same duration.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | Event-loop instance managing registered events. † |
| `duration` | `const: @struct_timeval` | Timeout interval to share efficiently among many events. † |

**LMX result type:** `const: @struct_timeval`.

```c
EVENT2_EXPORT_SYMBOL const struct timeval * event_base_init_common_timeout ( struct event_base * base , const struct timeval * duration )
```

**Native result:** `const struct timeval *`.

**Call shape [`event_base_init_common_timeout`](../net.lm2#L14091):**

```lm2
net\event\libevent\base_init_common_timeout(input_base input_duration)
```

<details>
<summary>Details from the library documentation</summary>

Libevent's default scheduling algorithm is optimized for having a large
number of timeouts with their durations more or less randomly
distributed.  But if you have a large number of timeouts that all have
the same duration (for example, if you have a large number of
connections that all have a 10-second timeout), then you can improve
Libevent's performance by telling Libevent about it.

To do this, call this function with the common duration.  It will return a
pointer to a different, opaque timeout value.  (Don't depend on its actual
contents!)  When you use this timeout value in event_add(), Libevent will
schedule the event more efficiently.

(This optimization probably will not be worthwhile until you have thousands
or tens of thousands of events with the same timeout.)

</details>

**C implementation:** [event.c:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1501)

Source: [event.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1492) · [LMX adapter: net.lm2:14083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14083) · [event.h:1512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1512) · [LMX adapter: net.lm2:14083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14083)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_078414b9fe964ae4"></a>
## `event_base_loop`

Wait for events to become active, and run their callbacks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |
| `arg2` | `int` | Event-loop run flags such as a single iteration or nonblocking dispatch. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_loop ( struct event_base * , int )
```

**Result:** 0 if successful, -1 if an error occurred, or 1 if we exited because
no events were pending or active.

**Call shape [`event_base_loop`](../net.lm2#L13985):**

```lm2
net\event\libevent\base_loop(input_arg1 input_arg2)
```

<details>
<summary>Details from the library documentation</summary>

This is a more flexible version of event_base_dispatch().

By default, this loop will run the event base until either there are no more
pending or active events, or until something calls event_base_loopbreak() or
event_base_loopexit().  You can override this behavior with the 'flags'
argument.

see: event_base_loopexit(), event_base_dispatch(), EVLOOP_ONCE,
EVLOOP_NONBLOCK

</details>

**C implementation:** [event.c:1937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1937)

Source: [event.h:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-807) · [LMX adapter: net.lm2:13976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13976) · [event.h:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-826) · [LMX adapter: net.lm2:13976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13976) · [event.c:1937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1937)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_484f1091a0b8b1ba"></a>
## `event_base_loopbreak`

Abort the active event_base_loop() immediately.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_loopbreak ( struct event_base * )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`event_base_loopbreak`](../net.lm2#L16498):**

```lm2
net\event\libevent\base_loopbreak(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

event_base_loop() will abort the loop after the next event is completed;
event_base_loopbreak() is typically invoked from this event's callback.
This behavior is analogous to the "break;" statement.

Subsequent invocations of event_base_loop() will proceed normally.

see: event_base_loopexit()

</details>

**C implementation:** [event.c:1871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1871)

Source: [event.h:846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-846) · [LMX adapter: net.lm2:16470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.h:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-860) · [LMX adapter: net.lm2:16470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.c:1871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1871)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cfa33e90186fe5db"></a>
## `event_base_loopcontinue`

Tell the active event_base_loop() to scan for new events immediately.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_loopcontinue ( struct event_base * )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`event_base_loopcontinue`](../net.lm2#L16505):**

```lm2
net\event\libevent\base_loopcontinue(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

Calling this function makes the currently active event_base_loop()
start the loop over again (scanning for new events) after the current
event callback finishes.  If the event loop is not running, this
function has no effect.

event_base_loopbreak() is typically invoked from this event's callback.
This behavior is analogous to the "continue;" statement.

Subsequent invocations of event loop will proceed normally.

see: event_base_loopbreak()

</details>

**C implementation:** [event.c:1890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1890)

Source: [event.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-862) · [LMX adapter: net.lm2:16470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-880) · [LMX adapter: net.lm2:16470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16470) · [event.c:1890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1890)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6198be5e3c1b5d10"></a>
## `event_base_loopexit`

Exit the event loop after the specified time

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |
| `arg2` | `const: @struct_timeval` | Delay after which the event loop should exit; a missing interval requests exit after the current callbacks. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_loopexit ( struct event_base * , const struct timeval * )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`event_base_loopexit`](../net.lm2#L14079):**

```lm2
net\event\libevent\base_loopexit(input_arg1 input_arg2)
```

<details>
<summary>Details from the library documentation</summary>

The next event_base_loop() iteration after the given timer expires will
complete normally (handling all queued events) then exit without
blocking for events again.

Subsequent invocations of event_base_loop() will proceed normally.

see: event_base_loopbreak()

</details>

**C implementation:** [event.c:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1858)

Source: [event.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-828) · [LMX adapter: net.lm2:14069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14069) · [event.h:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-844) · [LMX adapter: net.lm2:14069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14069) · [event.c:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1858)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_085861865ad929fa"></a>
## `event_base_new`

Create and return a new event_base to use with the rest of Libevent.

### Arguments

No arguments.

**LMX result type:** `@struct_event_base`.

```c
EVENT2_EXPORT_SYMBOL struct event_base * event_base_new ( void )
```

**Result:** a new event_base on success, or NULL on failure.

**Call shape [`event_base_new`](../net.lm2#L15552):**

```lm2
net\event\libevent\base_new()
```

<details>
<summary>Details from the library documentation</summary>

see: event_base_free(), event_base_new_with_config()

</details>

**C implementation:** [event.c:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-520)

Source: [event.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-336) · [LMX adapter: net.lm2:15545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15545) · [event.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-344) · [LMX adapter: net.lm2:15545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15545)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ee64172afe9db741"></a>
## `event_base_new_with_config`

Initialize the event API.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @struct_event_config` | Event-loop configuration selecting backend features, dispatch limits and loop behaviour. † |

**LMX result type:** `@struct_event_base`.

```c
EVENT2_EXPORT_SYMBOL struct event_base * event_base_new_with_config ( const struct event_config * )
```

**Result:** an initialized event_base that can be used to registering events,
or NULL if no event base can be created with the requested event_config.

**Call shape [`event_base_new_with_config`](../net.lm2#L15806):**

```lm2
net\event\libevent\base_new_with_config(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

Use event_base_new_with_config() to initialize a new event base, taking
the specified configuration under consideration.  The configuration object
can currently be used to avoid certain event notification mechanisms.

see: event_base_new(), event_base_free(), event_init(), event_assign()

</details>

**C implementation:** [event.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-605)

Source: [event.h:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-665) · [LMX adapter: net.lm2:15797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15797) · [event.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-678) · [LMX adapter: net.lm2:15797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15797) · [event.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-605)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cc31fc81ea9fdc12"></a>
## `event_base_once`

Schedule a one-time event

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |
| `arg2` | `evutil_socket_t` | Socket descriptor or signal number observed by the new event. † |
| `arg3` | `short` | Event mask selecting read, write, signal, persistence and other registration flags. † |
| `arg4` | `event_callback_fn` | Callback invoked when this event becomes active. † |
| `arg5` | `@` | Application context passed to the event callback. † |
| `arg6` | `const: @struct_timeval` | Timeout interval after which the one-shot event is activated. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_once ( struct event_base * , evutil_socket_t , short , event_callback_fn , void * , const struct timeval * )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`event_base_once`](../net.lm2#L13951):**

```lm2
net\event\libevent\base_once(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

<details>
<summary>Details from the library documentation</summary>

The function event_base_once() is similar to event_new().  However, it
schedules a callback to be called exactly once, and does not require the
caller to prepare an event structure.

Note that in Libevent 2.0 and earlier, if the event is never triggered, the
internal memory used to hold it will never be freed.  In Libevent 2.1,
the internal memory will get freed by event_base_free() if the event
is never triggered.  The 'arg' value, however, will not get freed in either
case--you'll need to free that on your own if you want it to go away.

</details>

**C implementation:** [event.c:2065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2065)

Source: [event.h:1184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1184) · [LMX adapter: net.lm2:13934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13934) · [event.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1209) · [LMX adapter: net.lm2:13934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13934)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3477461d34689354"></a>
## `event_base_priority_init`

Set the number of different event priorities

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |
| `arg2` | `int` | Number of event priority queues to configure. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_priority_init ( struct event_base * , int )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`event_base_priority_init`](../net.lm2#L13993):**

```lm2
net\event\libevent\base_priority_init(input_arg1 input_arg2)
```

<details>
<summary>Details from the library documentation</summary>

By default Libevent schedules all active events with the same priority.
However, some time it is desirable to process some events with a higher
priority than others.  For that reason, Libevent supports strict priority
queues.  Active events with a lower priority are always processed before
events with a higher priority.

The number of different priorities can be set initially with the
event_base_priority_init() function.  This function should be called
before the first call to event_base_dispatch().  The
event_priority_set() function can be used to assign a priority to an
event.  By default, Libevent assigns the middle priority to all events
unless their priority is explicitly set.

Note that urgent-priority events can starve less-urgent events: after
running all urgent-priority callbacks, Libevent checks for more urgent
events again, before running less-urgent events.  Less-urgent events
will not have their callbacks run until there are no events more urgent
than them that want to be active.

see: event_priority_set()

</details>

**C implementation:** [event.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1240)

Source: [event.h:1441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1441) · [LMX adapter: net.lm2:13976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13976) · [event.h:1469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1469) · [LMX adapter: net.lm2:13976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13976) · [event.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1240)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_fcecdccc8b9e7b79"></a>
## `event_base_set`

Associate a different event base with an event.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |
| `arg2` | `@struct_event` | Registered event containing its trigger and callback state. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_set ( struct event_base * , struct event * )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`event_base_set`](../net.lm2#L14184):**

```lm2
net\event\libevent\base_set(input_arg1 input_arg2)
```

<details>
<summary>Details from the library documentation</summary>

The event to be associated must not be currently active or pending.

</details>

**C implementation:** [event.c:2178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2178)

Source: [event.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-777) · [LMX adapter: net.lm2:14175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14175) · [event.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-787) · [LMX adapter: net.lm2:14175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14175) · [event.c:2178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2178)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3ab997edb248fb3a"></a>
## `event_base_update_cache_time`

Update cached_tv in the 'base' to the current time

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | Event-loop instance managing registered events. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_update_cache_time ( struct event_base * base )
```

**Result:** 0 on success, -1 on failure

**Call shape [`event_base_update_cache_time`](../net.lm2#L16531):**

```lm2
net\event\libevent\base_update_cache_time(input_base)
```

<details>
<summary>Details from the library documentation</summary>

You can use this function is useful for selectively increasing
the accuracy of the cached time value in 'base' during callbacks
that take a long time to execute.

This function has no effect if the base is currently not in its
event loop, or if timeval caching is disabled via
EVENT_BASE_FLAG_NO_CACHE_TIME.

</details>

**C implementation:** [event.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-475)

Source: [event.h:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1636) · [LMX adapter: net.lm2:16524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16524) · [event.h:1649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1649) · [LMX adapter: net.lm2:16524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16524)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eb8d012952d41e6d"></a>
## `event_config_avoid_method`

Enters an event method that should be avoided into the configuration.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `@struct_event_config` | the event configuration object |
| `method` | `const: @char` | the name of the event method to avoid |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_config_avoid_method ( struct event_config * cfg , const char * method )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`event_config_avoid_method`](../net.lm2#L14254):**

```lm2
net\event\libevent\config_avoid_method(input_cfg input_method)
```

<details>
<summary>Details from the library documentation</summary>

This can be used to avoid event mechanisms that do not support certain
file descriptor types, or for debugging to avoid certain event
mechanisms.  An application can make use of multiple event bases to
accommodate incompatible file descriptor types.

</details>

**C implementation:** [event.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1181)

Source: [event.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-477) · [LMX adapter: net.lm2:14245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14245) · [event.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-490) · [LMX adapter: net.lm2:14245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14245)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ac141703798839e9"></a>
## `event_config_free`

Deallocates all memory associated with an event configuration object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `@struct_event_config` | the event configuration object to be freed. |

```c
EVENT2_EXPORT_SYMBOL void event_config_free ( struct event_config * cfg )
```

**Native result:** `void`.

**Call shape [`event_config_free`](../net.lm2#L16599):**

```lm2
net\event\libevent\config_free(input_cfg)
```

**C implementation:** [event.c:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1160)

Source: [event.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-469) · [LMX adapter: net.lm2:16594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16594) · [event.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-475) · [LMX adapter: net.lm2:16594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16594)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_112cf53faa61fce1"></a>
## `event_config_new`

Allocates a new event configuration object.

### Arguments

No arguments.

**LMX result type:** `@struct_event_config`.

```c
EVENT2_EXPORT_SYMBOL struct event_config * event_config_new ( void )
```

**Result:** an event_config object that can be used to store configuration, or
NULL if an error is encountered.

**Call shape [`event_config_new`](../net.lm2#L15568):**

```lm2
net\event\libevent\config_new()
```

<details>
<summary>Details from the library documentation</summary>

The event configuration object can be used to change the behavior of
an event base.

see: event_base_new_with_config(), event_config_free(), event_config

</details>

**C implementation:** [event.c:1136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1136)

Source: [event.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-456) · [LMX adapter: net.lm2:15561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15561) · [event.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-467) · [LMX adapter: net.lm2:15561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15561)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5e070aac9bcbdc0f"></a>
## `event_config_require_features`

Enters a required event method feature that the application demands.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `@struct_event_config` | the event configuration object |
| `feature` | `int` | a bitfield of one or more event_method_feature values. Replaces values from previous calls to this function. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_config_require_features ( struct event_config * cfg , int feature )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`event_config_require_features`](../net.lm2#L14283):**

```lm2
net\event\libevent\config_require_features(input_cfg input_feature)
```

<details>
<summary>Details from the library documentation</summary>

Note that not every feature or combination of features is supported
on every platform.  Code that requests features should be prepared
to handle the case where event_base_new_with_config() returns NULL, as in:

event_config_require_features(cfg, EV_FEATURE_ET);
base = event_base_new_with_config(cfg);
if (base == NULL) {
We can't get edge-triggered behavior here.
event_config_require_features(cfg, 0);
base = event_base_new_with_config(cfg);
}

see: event_method_feature, event_base_new_with_config()

</details>

**C implementation:** [event.c:1198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1198)

Source: [event.h:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-586) · [LMX adapter: net.lm2:14273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14273) · [event.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-609) · [LMX adapter: net.lm2:14273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14273)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0caeb88ecdeb45ba"></a>
## `event_config_set_flag`

Sets one or more flags to configure what parts of the eventual event_base will be initialized, and how they'll work.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `@struct_event_config` | Event-loop configuration selecting backend features, dispatch limits and loop behaviour. † |
| `flag` | `int` | Event-base configuration flag to enable. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_config_set_flag ( struct event_config * cfg , int flag )
```

**Native result:** `int`.

**Call shape [`event_config_set_flag`](../net.lm2#L14297):**

```lm2
net\event\libevent\config_set_flag(input_cfg input_flag)
```

<details>
<summary>Details from the library documentation</summary>

see: event_base_config_flags, event_base_new_with_config()

</details>

**C implementation:** [event.c:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1172)

Source: [event.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-611) · [LMX adapter: net.lm2:14287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14287) · [event.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-618) · [LMX adapter: net.lm2:14287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14287)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f9bfeda706c15992"></a>
## `event_config_set_max_dispatch_interval`

Record an interval and/or a number of callbacks after which the event base should check for new events. By default, the event base will run as many events are as activated at the highest activated priority before checking for new events. If you configure it by setting max_interval, it will check the time after each callback, and not allow more than max_interval to elapse before checking for new events. If you configure it by setting max_callbacks to a value >= 0, it will run no more than max_callbacks callbacks before checking for new events.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `@struct_event_config` | The event_base configuration object. |
| `max_interval` | `const: @struct_timeval` | An interval after which Libevent should stop running callbacks and check for more events, or NULL if there should be no such interval. |
| `max_callbacks` | `int` | A number of callbacks after which Libevent should stop running callbacks and check for more events, or -1 if there should be no such limit. |
| `min_priority` | `int` | A priority below which max_interval and max_callbacks should not be enforced.  If this is set to 0, they are enforced for events of every priority; if it's set to 1, they're enforced for events of priority 1 and above, and so on. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_config_set_max_dispatch_interval ( struct event_config * cfg , const struct timeval * max_interval , int max_callbacks , int min_priority )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`event_config_set_max_dispatch_interval`](../net.lm2#L14321):**

```lm2
net\event\libevent\config_set_max_dispatch_interval(input_cfg input_max_interval input_max_callbacks input_min_priority)
```

<details>
<summary>Details from the library documentation</summary>

This option can decrease the latency of high-priority events, and
avoid priority inversions where multiple low-priority events keep us from
polling for high-priority events, but at the expense of slightly decreasing
the throughput.  Use it with caution!

</details>

**C implementation:** [event.c:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1217)

Source: [event.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-632) · [LMX adapter: net.lm2:14302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14302) · [event.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-661) · [LMX adapter: net.lm2:14302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14302)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_04f0409438304710"></a>
## `event_config_set_num_cpus_hint`

Records a hint for the number of CPUs in the system. This is used for tuning thread pools, etc, for optimal performance. In Libevent 2.0, it is only on Windows, and only when IOCP is in use.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `@struct_event_config` | the event configuration object |
| `cpus` | `int` | the number of cpus |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_config_set_num_cpus_hint ( struct event_config * cfg , int cpus )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`event_config_set_num_cpus_hint`](../net.lm2#L14269):**

```lm2
net\event\libevent\config_set_num_cpus_hint(input_cfg input_cpus)
```

**C implementation:** [event.c:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1208)

Source: [event.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-620) · [LMX adapter: net.lm2:14259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14259) · [event.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-630) · [LMX adapter: net.lm2:14259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14259)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_119b9432b55ba9d2"></a>
## `event_debug_unassign`

When debugging mode is enabled, informs Libevent that an event should no longer be considered as assigned. When debugging mode is not enabled, does nothing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event` | Registered event containing its trigger and callback state. † |

```c
EVENT2_EXPORT_SYMBOL void event_debug_unassign ( struct event * )
```

**Native result:** `void`.

**Call shape [`event_debug_unassign`](../net.lm2#L16434):**

```lm2
net\event\libevent\debug_unassign(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

This function must only be called on a non-added event.

see: event_enable_debug_mode()

</details>

**C implementation:** [event.c:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2251)

Source: [event.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-324) · [LMX adapter: net.lm2:16428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16428) · [event.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-334) · [LMX adapter: net.lm2:16428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16428) · [event.c:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2251)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ed45d876d0d16da8"></a>
## `event_del`

Remove an event from the set of monitored events.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event` | Registered event containing its trigger and callback state. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_del ( struct event * )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`event_del`](../net.lm2#L16424):**

```lm2
net\event\libevent\del(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

The function event_del() will cancel the event in the argument ev.  If the
event has already executed or has never been added the call will have no
effect.

see: event_add()

</details>

**C implementation:** [event.c:2801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2801)

Source: [event.h:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1247) · [LMX adapter: net.lm2:16417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16417) · [event.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1259) · [LMX adapter: net.lm2:16417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16417) · [event.c:2801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2801)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_18d4867401e46262"></a>
## `event_del_block`

As event_del(), but always blocks while the event's callback is running in another thread, even if the event was constructed with the EV_FINALIZE flag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ev` | `@struct_event` | Registered event containing its trigger and callback state. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_del_block ( struct event * ev )
```

**Native result:** `int`.

**Call shape [`event_del_block`](../net.lm2#L16451):**

```lm2
net\event\libevent\del_block(input_ev)
```

**C implementation:** [event.c:2807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2807)

Source: [event.h:1268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1268) · [LMX adapter: net.lm2:16444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16444) · [event.h:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1274) · [LMX adapter: net.lm2:16444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16444)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_bdf387f0cc5f561c"></a>
## `event_del_noblock`

As event_del(), but never blocks while the event's callback is running in another thread, even if the event was constructed without the EV_FINALIZE flag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ev` | `@struct_event` | Registered event containing its trigger and callback state. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_del_noblock ( struct event * ev )
```

**Native result:** `int`.

**Call shape [`event_del_noblock`](../net.lm2#L16458):**

```lm2
net\event\libevent\del_noblock(input_ev)
```

**C implementation:** [event.c:2813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2813)

Source: [event.h:1261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1261) · [LMX adapter: net.lm2:16444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16444) · [event.h:1267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1267) · [LMX adapter: net.lm2:16444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16444)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_714cab424469dae7"></a>
## `event_dispatch`

Loop to process events.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_dispatch ( void )
```

**Native result:** `int`.

**Call shape [`event_dispatch`](../net.lm2#L15452):**

```lm2
net\event\libevent\dispatch()
```

<details>
<summary>Details from the library documentation</summary>

Like event_base_dispatch(), but uses the "current" base.

Wait continuously for events.  We exit only if no events are left.

deprecated: This function is deprecated because it is easily confused by
multiple calls to event_init(), and because it is not safe for
multithreaded use.  The replacement is event_base_dispatch().

see: event_base_dispatch(), event_init()

</details>

**C implementation:** [event.c:1823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1823)

Source: [event.c:1818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1818) · [event_compat.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-77) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [event_compat.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-89) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_efc3bbd289e3c4ab"></a>
## `event_enable_debug_logging`

Turn on debugging logs and have them sent to the default log handler.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `which` | `ev_uint32_t` | Controls which debug messages are turned on.  This option is unused for now; for forward compatibility, you must pass in the constant "EVENT_DBG_ALL" to turn debugging logs on, or "EVENT_DBG_NONE" to turn debugging logs off. |

```c
EVENT2_EXPORT_SYMBOL void event_enable_debug_logging ( ev_uint32_t which )
```

**Native result:** `void`.

**Call shape [`event_enable_debug_logging`](../net.lm2#L10597):**

```lm2
net\event\libevent\enable_debug_logging(input_which)
```

<details>
<summary>Details from the library documentation</summary>

This is a global setting; if you are going to call it, you must call this
before any calls that create an event-base.  You must call it before any
multithreaded use of Libevent.

Debug logs are verbose.

</details>

**C implementation:** [log.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flog.c&lang=en#line-76)

Source: [event.h:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-760) · [LMX adapter: net.lm2:10590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10590) · [event.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-775) · [LMX adapter: net.lm2:10590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10590)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e9b803f2008e5ae7"></a>
## `event_enable_debug_mode`

Enable some relatively expensive debugging checks in Libevent that would normally be turned off. Generally, these checks cause code that would otherwise crash mysteriously to fail earlier with an assertion failure. Note that this method MUST be called before any events or event_bases have been created.

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL void event_enable_debug_mode ( void )
```

**Native result:** `void`.

**Call shape [`event_enable_debug_mode`](../net.lm2#L15607):**

```lm2
net\event\libevent\enable_debug_mode()
```

<details>
<summary>Details from the library documentation</summary>

Debug mode can currently catch the following errors:
An event is re-assigned while it is added
Any function is called on a non-assigned event

Note that debugging mode uses memory to track every event that has been
initialized (via event_assign, event_set, or event_new) but not yet
released (via event_free or event_debug_unassign).  If you want to use
debug mode, and you find yourself running out of memory, you will need
to use event_debug_unassign to explicitly stop tracking events that
are no longer considered set-up.

see: event_debug_unassign()

</details>

**C implementation:** [event.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-570)

Source: [event.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-301) · [LMX adapter: net.lm2:15600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600) · [event.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-322) · [LMX adapter: net.lm2:15600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1f6439cc0eccf628"></a>
## `event_finalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint` | Finalization mode flags defined by the libevent API. † |
| `arg2` | `@struct_event` | Registered event containing its trigger and callback state. † |
| `arg3` | `event_finalize_callback_fn` | Callback invoked after the event is safely finalized. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_finalize ( unsigned , struct event * , event_finalize_callback_fn )
```

**Native result:** `int`.

**Call shape [`event_finalize`](../net.lm2#L15399):**

```lm2
net\event\libevent\finalize(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [event.c:2291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2291)

Source: [event.h:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1179) · [LMX adapter: net.lm2:15390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15390) · [event.c:2291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2291)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_bc8d1f5cbcad48ff"></a>
## `event_free`

Deallocate a struct event * returned by event_new().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event` | Registered event containing its trigger and callback state. † |

```c
EVENT2_EXPORT_SYMBOL void event_free ( struct event * )
```

**Native result:** `void`.

**Call shape [`event_free`](../net.lm2#L16440):**

```lm2
net\event\libevent\free(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

If the event is pending or active, this function makes it non-pending
and non-active first.

</details>

**C implementation:** [event.c:2237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2237)

Source: [event.h:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1134) · [LMX adapter: net.lm2:16428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16428) · [event.h:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1141) · [LMX adapter: net.lm2:16428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16428) · [event.c:2237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2237)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_746a868276127e3e"></a>
## `event_free_finalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint` | Finalization mode flags defined by the libevent API. † |
| `arg2` | `@struct_event` | Registered event containing its trigger and callback state. † |
| `arg3` | `event_finalize_callback_fn` | Callback invoked after the event is safely finalized. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_free_finalize ( unsigned , struct event * , event_finalize_callback_fn )
```

**Native result:** `int`.

**Call shape [`event_free_finalize`](../net.lm2#L15406):**

```lm2
net\event\libevent\free_finalize(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [event.c:2297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2297)

Source: [event.h:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1181) · [LMX adapter: net.lm2:15390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15390) · [event.c:2297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2297)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b312bc72d410bb17"></a>
## `event_get_assignment`

Extract _all_ of arguments given to construct a given event. The event_base is copied into *base_out, the fd is copied into *fd_out, and so on.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `const: @struct_event` | Registered event containing its trigger and callback state. † |
| `base_out` | `@@struct_event_base` | Event-loop instance managing registered events. † |
| `fd_out` | `@evutil_socket_t` | Receives the socket/signal descriptor assigned to the event. † |
| `events_out` | `@short` | Receives the event registration flags. † |
| `callback_out` | `@event_callback_fn` | Receives the callback registered for the event. † |
| `arg_out` | `@@` | Receives the application context registered with the callback. † |

```c
EVENT2_EXPORT_SYMBOL void event_get_assignment ( const struct event * event , struct event_base * * base_out , evutil_socket_t * fd_out , short * events_out , event_callback_fn * callback_out , void * * arg_out )
```

**Native result:** `void`.

**Call shape [`event_get_assignment`](../net.lm2#L12014):**

```lm2
net\event\libevent\get_assignment(input_event input_base_out input_fd_out input_events_out input_callback_out input_arg_out)
```

<details>
<summary>Details from the library documentation</summary>

If any of the "_out" arguments is NULL, it will be ignored.

</details>

**C implementation:** [event.c:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2433)

Source: [event.h:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1379) · [LMX adapter: net.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11998) · [event.h:1387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1387) · [LMX adapter: net.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11998)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_876d5ec66524be9a"></a>
## `event_get_base`

Get the event_base associated with an event.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ev` | `const: @struct_event` | Registered event containing its trigger and callback state. † |

**LMX result type:** `@struct_event_base`.

```c
EVENT2_EXPORT_SYMBOL struct event_base * event_get_base ( const struct event * ev )
```

**Native result:** `struct event_base *`.

**Call shape [`event_get_base`](../net.lm2#L15759):**

```lm2
net\event\libevent\get_base(input_ev)
```

**C implementation:** [event.c:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2463)

Source: [event.h:1348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1348) · [LMX adapter: net.lm2:15753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15753) · [event.h:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1352) · [LMX adapter: net.lm2:15753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15753)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2754c559ffe777be"></a>
## `event_get_callback`

Return the callback assigned to an event.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ev` | `const: @struct_event` | Registered event containing its trigger and callback state. † |

**LMX result type:** `event_callback_fn`.

```c
EVENT2_EXPORT_SYMBOL event_callback_fn event_get_callback ( const struct event * ev )
```

**Native result:** `event_callback_fn`.

**Call shape [`event_get_callback`](../net.lm2#L15712):**

```lm2
net\event\libevent\get_callback(input_ev)
```

**C implementation:** [event.c:2477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2477)

Source: [event.h:1360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1360) · [LMX adapter: net.lm2:15706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15706) · [event.h:1364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1364) · [LMX adapter: net.lm2:15706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15706)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_af6efc3fea85cb56"></a>
## `event_get_callback_arg`

Return the callback argument assigned to an event.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ev` | `const: @struct_event` | Registered event containing its trigger and callback state. † |

**LMX result type:** `@`.

```c
EVENT2_EXPORT_SYMBOL void * event_get_callback_arg ( const struct event * ev )
```

**Native result:** `void *`.

**Call shape [`event_get_callback_arg`](../net.lm2#L15749):**

```lm2
net\event\libevent\get_callback_arg(input_ev)
```

**C implementation:** [event.c:2484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2484)

Source: [event.h:1366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1366) · [LMX adapter: net.lm2:15743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15743) · [event.h:1370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1370) · [LMX adapter: net.lm2:15743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15743)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_04636c34fce4a57e"></a>
## `event_get_events`

Return the events (EV_READ, EV_WRITE, etc) assigned to an event.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ev` | `const: @struct_event` | Registered event containing its trigger and callback state. † |

**LMX result type:** `short`.

```c
EVENT2_EXPORT_SYMBOL short event_get_events ( const struct event * ev )
```

**Native result:** `short`.

**Call shape [`event_get_events`](../net.lm2#L15769):**

```lm2
net\event\libevent\get_events(input_ev)
```

**C implementation:** [event.c:2470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2470)

Source: [event.h:1354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1354) · [LMX adapter: net.lm2:15763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15763) · [event.h:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1358) · [LMX adapter: net.lm2:15763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15763)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_02b8e224202ffb03"></a>
## `event_get_fd`

Get the socket or signal assigned to an event, or -1 if the event has no socket.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ev` | `const: @struct_event` | Registered event containing its trigger and callback state. † |

**LMX result type:** `evutil_socket_t`.

```c
EVENT2_EXPORT_SYMBOL evutil_socket_t event_get_fd ( const struct event * ev )
```

**Native result:** `evutil_socket_t`.

**Call shape [`event_get_fd`](../net.lm2#L15722):**

```lm2
net\event\libevent\get_fd(input_ev)
```

**C implementation:** [event.c:2456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2456)

Source: [event.h:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1341) · [LMX adapter: net.lm2:15716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15716) · [event.h:1346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1346) · [LMX adapter: net.lm2:15716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15716)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8de02d7f0609a3eb"></a>
## `event_get_method`

Get the kernel event notification mechanism used by Libevent.

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * event_get_method ( void )
```

**Native result:** `const char *`.

**Call shape [`event_get_method`](../net.lm2#L15416):**

```lm2
net\event\libevent\get_method()
```

<details>
<summary>Details from the library documentation</summary>

No thread-safe interface needed - the information should be the same
for all threads.

deprecated: This function is obsolete, and has been replaced by
event_base_get_method(). Its use is deprecated because it relies on the
"current" base configured by event_init().

see: event_base_get_method()

</details>

**C implementation:** [event.c:3487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3487)

Source: [event.c:3481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3481) · [event_compat.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-151) · [LMX adapter: net.lm2:15410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15410) · [event_compat.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-161) · [LMX adapter: net.lm2:15410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15410)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eedf035434ef784a"></a>
## `event_get_priority`

Return the priority of an event.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ev` | `const: @struct_event` | Registered event containing its trigger and callback state. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_get_priority ( const struct event * ev )
```

**Native result:** `int`.

**Call shape [`event_get_priority`](../net.lm2#L15732):**

```lm2
net\event\libevent\get_priority(input_ev)
```

<details>
<summary>Details from the library documentation</summary>

see: event_priority_init(), event_get_priority()

</details>

**C implementation:** [event.c:2491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2491)

Source: [event.h:1372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1372) · [LMX adapter: net.lm2:15726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15726) · [event.h:1377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1377) · [LMX adapter: net.lm2:15726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15726)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ccce22e58de3d749"></a>
## `event_get_struct_event_size`

Return the size of struct event that the Libevent library was compiled with.

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
EVENT2_EXPORT_SYMBOL size_t event_get_struct_event_size ( void )
```

**Native result:** `size_t`.

**Call shape [`event_get_struct_event_size`](../net.lm2#L15597):**

```lm2
net\event\libevent\get_struct_event_size()
```

<details>
<summary>Details from the library documentation</summary>

This will be NO GREATER than sizeof(struct event) if you're running with
the same version of Libevent that your application was built with, but
otherwise might not.

Note that it might be SMALLER than sizeof(struct event) if some future
version of Libevent adds extra padding to the end of struct event.
We might do this to help ensure ABI-compatibility between different
versions of Libevent.

</details>

**C implementation:** [event.c:2450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2450)

Source: [event.h:1391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1391) · [LMX adapter: net.lm2:15591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15591) · [event.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1405) · [LMX adapter: net.lm2:15591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15591)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_565dea319d22dc70"></a>
## `event_get_supported_methods`

Gets all event notification mechanisms supported by Libevent.

### Arguments

No arguments.

**LMX result type:** `const: @@char`.

```c
EVENT2_EXPORT_SYMBOL const char * * event_get_supported_methods ( void )
```

**Result:** an array with pointers to the names of support methods.
The end of the array is indicated by a NULL pointer.  If an
error is encountered NULL is returned.

**Call shape [`event_get_supported_methods`](../net.lm2#L15434):**

```lm2
net\event\libevent\get_supported_methods()
```

<details>
<summary>Details from the library documentation</summary>

This functions returns the event mechanism in order preferred by
Libevent.  Note that this list will include all backends that
Libevent has compiled-in support for, and will not necessarily check
your OS to see whether it has the required resources.

</details>

**C implementation:** [event.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1104)

Source: [event.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-384) · [LMX adapter: net.lm2:15426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15426) · [event.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-397) · [LMX adapter: net.lm2:15426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15426)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_282483f696452efa"></a>
## `event_get_version`

Get the Libevent version.

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * event_get_version ( void )
```

**Result:** a string containing the version number of Libevent

**Call shape [`event_get_version`](../net.lm2#L15423):**

```lm2
net\event\libevent\get_version()
```

<a id="worked-capi_282483f696452efa"></a>
**LMX example · `event_get_version`**

Save the address returned by `get_version` and check it before accessing the data.

```lm2
const: @char: address := net\event\libevent\get_version()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

Note that this will give you the version of the library that you're
currently linked against, not the version of the headers that you've
compiled against.

Functions for debugging

</details>

**C implementation:** [event.c:3470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3470)

Source: [event.c:3467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3467) · [event.h:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1407) · [LMX adapter: net.lm2:15410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15410) · [event.h:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1417) · [LMX adapter: net.lm2:15410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15410)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b2418429c3610cc0"></a>
## `event_get_version_number`

Return a numeric representation of Libevent's version.

### Arguments

No arguments.

**LMX result type:** `ev_uint32_t`.

```c
EVENT2_EXPORT_SYMBOL ev_uint32_t event_get_version_number ( void )
```

**Native result:** `ev_uint32_t`.

**Call shape [`event_get_version_number`](../net.lm2#L15443):**

```lm2
net\event\libevent\get_version_number()
```

<details>
<summary>Details from the library documentation</summary>

Note that this will give you the version of the library that you're
currently linked against, not the version of the headers you've used to
compile.

The format uses one byte each for the major, minor, and patchlevel parts of
the version number.  The low-order byte is unused.  For example, version
2.0.1-alpha has a numeric representation of 0x02000100

</details>

**C implementation:** [event.c:3476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3476)

Source: [event.h:1419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1419) · [LMX adapter: net.lm2:15437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15437) · [event.h:1431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1431) · [LMX adapter: net.lm2:15437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15437)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eee68f0be5c6c451"></a>
## `event_gettime_monotonic`

Query the current monotonic time from a the timer for a struct event_base.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | Event-loop instance managing registered events. † |
| `tp` | `@struct_timeval` | Receives the current monotonic time as a timeval. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_gettime_monotonic ( struct event_base * base , struct timeval * tp )
```

**Native result:** `int`.

**Call shape [`event_gettime_monotonic`](../net.lm2#L14197):**

```lm2
net\event\libevent\gettime_monotonic(input_base input_tp)
```

<details>
<summary>Details from the library documentation</summary>

Get the monotonic time for this event_base' timer

</details>

**C implementation:** [event.c:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1090)

Source: [event.c:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1088) · [event.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-399) · [LMX adapter: net.lm2:14189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14189) · [event.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-403) · [LMX adapter: net.lm2:14189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14189)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_69f3cf2b2df44ac0"></a>
## `event_init`

Initialize the event API.

### Arguments

No arguments.

**LMX result type:** `@struct_event_base`.

```c
EVENT2_EXPORT_SYMBOL struct event_base * event_init ( void )
```

**Native result:** `struct event_base *`.

**Call shape [`event_init`](../net.lm2#L15558):**

```lm2
net\event\libevent\init()
```

<details>
<summary>Details from the library documentation</summary>

The event API needs to be initialized with event_init() before it can be
used.  Sets the global current base that gets used for events that have no
base associated with them.

deprecated: This function is deprecated because it replaces the "current"
event_base, and is totally unsafe for multithreaded use.  The replacement
is event_base_new().

see: event_base_set(), event_base_new()

</details>

**C implementation:** [event.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-505)

Source: [event_compat.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-61) · [LMX adapter: net.lm2:15545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15545) · [event_compat.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-75) · [LMX adapter: net.lm2:15545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15545)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9ac9ba8148ed8528"></a>
## `event_initialized`

Test if an event structure might be initialized.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ev` | `const: @struct_event` | an event structure to be tested |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_initialized ( const struct event * ev )
```

**Result:** 1 if the structure might be initialized, or 0 if it has not been
initialized

**Call shape [`event_initialized`](../net.lm2#L15739):**

```lm2
net\event\libevent\initialized(input_ev)
```

<details>
<summary>Details from the library documentation</summary>

The event_initialized() function can be used to check if an event has been
initialized.

Warning: This function is only useful for distinguishing a zeroed-out
piece of memory from an initialized event, it can easily be confused by
uninitialized memory.  Thus, it should ONLY be used to distinguish an
initialized event from zero.

</details>

**C implementation:** [event.c:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2424)

Source: [event.h:1318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1318) · [LMX adapter: net.lm2:15726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15726) · [event.h:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1334) · [LMX adapter: net.lm2:15726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15726)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b78a67b32c0d5076"></a>
## `event_loop`

Handle events.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Event-loop run flags such as a single iteration or nonblocking dispatch. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_loop ( int )
```

**Native result:** `int`.

**Call shape [`event_loop`](../net.lm2#L11422):**

```lm2
net\event\libevent\loop(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

This function behaves like event_base_loop(), but uses the "current" base

not thread safe

deprecated: This function is deprecated because it uses the event base from
the last call to event_init, and is therefore not safe for multithreaded
use.  The replacement is event_base_loop().

see: event_base_loop(), event_init()

</details>

**C implementation:** [event.c:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1931)

Source: [event.c:1928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1928) · [event_compat.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-91) · [LMX adapter: net.lm2:11416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11416) · [event_compat.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-103) · [LMX adapter: net.lm2:11416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11416) · [event.c:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1931)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c53d66998a1b17a8"></a>
## `event_loopbreak`

Abort the active event_loop() immediately.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_loopbreak ( void )
```

**Native result:** `int`.

**Call shape [`event_loopbreak`](../net.lm2#L15513):**

```lm2
net\event\libevent\loopbreak()
```

<details>
<summary>Details from the library documentation</summary>

This function behaves like event_base_loopbreakt(), except that it uses the
"current" base.

deprecated: This function is deprecated because it uses the event base from
the last call to event_init, and is therefore not safe for multithreaded
use.  The replacement is event_base_loopbreak().

see: event_base_loopbreak(), event_init()

</details>

**C implementation:** [event.c:1865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1865)

Source: [event_compat.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-122) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [event_compat.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-135) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3431ed0ada413295"></a>
## `event_loopexit`

Exit the event loop after the specified time.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @struct_timeval` | Delay after which the event loop should exit; a missing interval requests exit after the current callbacks. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_loopexit ( const struct timeval * )
```

**Native result:** `int`.

**Call shape [`event_loopexit`](../net.lm2#L15943):**

```lm2
net\event\libevent\loopexit(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

This function behaves like event_base_loopexit(), except that it uses the
"current" base.

deprecated: This function is deprecated because it uses the event base from
the last call to event_init, and is therefore not safe for multithreaded
use.  The replacement is event_base_loopexit().

see: event_init, event_base_loopexit()

</details>

**C implementation:** [event.c:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1851)

Source: [event_compat.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-106) · [LMX adapter: net.lm2:15936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15936) · [event_compat.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-119) · [LMX adapter: net.lm2:15936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15936) · [event.c:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1851)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_accc9cbe27e2fbae"></a>
## `event_new`

Allocate and assign a new event structure, ready to be added.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event_base` | Event-loop instance managing registered events. † |
| `arg2` | `evutil_socket_t` | Socket descriptor or signal number observed by the new event. † |
| `arg3` | `short` | Event mask selecting read, write, signal, persistence and other registration flags. † |
| `arg4` | `event_callback_fn` | Callback invoked when this event becomes active. † |
| `arg5` | `@` | Application context passed to the event callback. † |

**LMX result type:** `@struct_event`.

```c
EVENT2_EXPORT_SYMBOL struct event * event_new ( struct event_base * , evutil_socket_t , short , event_callback_fn , void * )
```

**Result:** a newly allocated struct event that must later be freed with
event_free() or NULL if an error occurred.

**Call shape [`event_new`](../net.lm2#L13971):**

```lm2
net\event\libevent\new(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

<details>
<summary>Details from the library documentation</summary>

The function event_new() returns a new event that can be used in
future calls to event_add() and event_del().  The fd and events
arguments determine which conditions will trigger the event; the
callback and callback_arg arguments tell Libevent what to do when the
event becomes active.

If events contains one of EV_READ, EV_WRITE, or EV_READ|EV_WRITE, then
fd is a file descriptor or socket that should get monitored for
readiness to read, readiness to write, or readiness for either operation
(respectively).  If events contains EV_SIGNAL, then fd is a signal
number to wait for.  If events contains none of those flags, then the
event can be triggered only by a timeout or by manual activation with
event_active(): In this case, fd must be -1.

The EV_PERSIST flag can also be passed in the events argument: it makes
event_add() persistent until event_del() is called.

The EV_ET flag is compatible with EV_READ and EV_WRITE, and supported
only by certain backends.  It tells Libevent to use edge-triggered
events.

The EV_TIMEOUT flag has no effect here.

It is okay to have multiple events all listening on the same fds; but
they must either all be edge-triggered, or all not be edge triggered.

When the event becomes active, the event loop will run the provided
callback function, with three arguments.  The first will be the provided
fd value.  The second will be a bitfield of the events that triggered:
EV_READ, EV_WRITE, or EV_SIGNAL.  Here the EV_TIMEOUT flag indicates
that a timeout occurred, and EV_ET indicates that an edge-triggered
event occurred.  The third event will be the callback_arg pointer that
you provide.

see: event_free(), event_add(), event_del(), event_assign()

</details>

**C implementation:** [event.c:2222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2222)

Source: [event.h:1041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1041) · [LMX adapter: net.lm2:13956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13956) · [event.h:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1090) · [LMX adapter: net.lm2:13956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13956)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f3a71d0a07fff951"></a>
## `event_once`

Schedule a one-time event to occur.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `evutil_socket_t` | Socket descriptor or signal number monitored by the event. † |
| `arg2` | `short` | Read/write/signal/persistence event flags to register. † |
| `arg3` | `event_once_arg3_callback` | Callback invoked when the registered event is active. † |
| `arg4` | `@` | Application context passed to the registered event callback. † |
| `arg5` | `const: @struct_timeval` | Timeout interval for the one-shot event. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_once ( evutil_socket_t , short , void ( * ) ( evutil_socket_t , short , void * ) , void * , const struct timeval * )
```

**Native result:** `int`.

**Call shape [`event_once`](../net.lm2#L11767):**

```lm2
net\event\libevent\once(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

<details>
<summary>Details from the library documentation</summary>

not threadsafe, event scheduled once.

deprecated: This function is obsolete, and has been replaced by
event_base_once(). Its use is deprecated because it relies on the
"current" base configured by event_init().

see: event_base_once()

</details>

**C implementation:** [event.c:2056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2056)

Source: [event.c:2054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2054) · [event_compat.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-137) · [LMX adapter: net.lm2:11753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11753) · [event_compat.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-147) · [LMX adapter: net.lm2:11753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11753) · [event.c:2056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2056)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3d029b55a8ce4e45"></a>
## `event_pending`

Checks if a specific event is pending or scheduled.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ev` | `const: @struct_event` | an event struct previously passed to event_add() |
| `events` | `short` | the requested event type; any of EV_TIMEOUT\|EV_READ\| EV_WRITE\|EV_SIGNAL |
| `tv` | `@struct_timeval` | if this field is not NULL, and the event has a timeout, this field is set to hold the time at which the timeout will expire. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_pending ( const struct event * ev , short events , struct timeval * tv )
```

**Result:** true if the event is pending on any of the events in 'what', (that
is to say, it has been added), or 0 if the event is not added.

**Call shape [`event_pending`](../net.lm2#L12032):**

```lm2
net\event\libevent\pending(input_ev input_events input_tv)
```

**C implementation:** [event.c:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2389)

Source: [event.h:1293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1293) · [LMX adapter: net.lm2:12019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12019) · [event.h:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1307) · [LMX adapter: net.lm2:12019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12019)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_fce1877ea7d570ea"></a>
## `event_priority_init`

Set the number of different event priorities.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Number of event priority queues to configure. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_priority_init ( int )
```

**Native result:** `int`.

**Call shape [`event_priority_init`](../net.lm2#L11428):**

```lm2
net\event\libevent\priority_init(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: This function is deprecated because it is easily confused by
multiple calls to event_init(), and because it is not safe for
multithreaded use.  The replacement is event_base_priority_init().

see: event_base_priority_init()

</details>

**C implementation:** [event.c:1234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1234)

Source: [event_compat.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-164) · [LMX adapter: net.lm2:11416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11416) · [event_compat.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-174) · [LMX adapter: net.lm2:11416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11416) · [event.c:1234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-1234)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b4a6eecfbab6efc9"></a>
## `event_priority_set`

Assign a priority to an event.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event` | Registered event containing its trigger and callback state. † |
| `arg2` | `int` | Priority-queue index assigned to the event. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_priority_set ( struct event * , int )
```

**Result:** 0 if successful, or -1 if an error occurred

**Call shape [`event_priority_set`](../net.lm2#L14353):**

```lm2
net\event\libevent\priority_set(input_arg1 input_arg2)
```

<details>
<summary>Details from the library documentation</summary>

Set's the priority of an event - if an event is already scheduled
changing the priority is going to fail.

see: event_priority_init(), event_get_priority()

</details>

**C implementation:** [event.c:2370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2370)

Source: [event.c:2364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2364) · [event.h:1481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1481) · [LMX adapter: net.lm2:14344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14344) · [event.h:1490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1490) · [LMX adapter: net.lm2:14344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14344) · [event.c:2370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2370)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_98430fd82ca93f36"></a>
## `event_reinit`

Reinitialize the event base after a fork

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | the event base that needs to be re-initialized |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_reinit ( struct event_base * base )
```

**Result:** 0 if successful, or -1 if some events could not be re-added.

**Call shape [`event_reinit`](../net.lm2#L16545):**

```lm2
net\event\libevent\reinit(input_base)
```

<details>
<summary>Details from the library documentation</summary>

Some event mechanisms do not survive across fork.   The event base needs
to be reinitialized with the event_reinit() function.

reinitialize the event base after a fork

see: event_base_new()

</details>

**C implementation:** [event.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-981)

Source: [event.c:979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-979) · [event.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-346) · [LMX adapter: net.lm2:16524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16524) · [event.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-357) · [LMX adapter: net.lm2:16524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16524)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_49cb31e91471149a"></a>
## `event_remove_timer`

Remove a timer from a pending event without removing the event itself.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ev` | `@struct_event` | an event struct initialized via event_assign() or event_new() |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_remove_timer ( struct event * ev )
```

**Result:** 0 on success, or -1 if an error occurred.

**Call shape [`event_remove_timer`](../net.lm2#L16465):**

```lm2
net\event\libevent\remove_timer(input_ev)
```

<a id="worked-capi_49cb31e91471149a"></a>
**LMX example · `event_remove_timer`**

Check whether `remove_timer` succeeded.

```lm2
int: status := net\event\libevent\remove_timer(ev), succeeded := status = 0
```

Success gives 1. On failure `status` retains the original diagnostic code.

<details>
<summary>Details from the library documentation</summary>

If the event has a scheduled timeout, this function unschedules it but
leaves the event otherwise pending.

</details>

**C implementation:** [event.c:2588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2588)

Source: [event.h:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1235) · [LMX adapter: net.lm2:16444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16444) · [event.h:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1245) · [LMX adapter: net.lm2:16444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16444)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0c0a9029fd0d6ad0"></a>
## `event_self_cbarg`

Return a value used to specify that the event itself must be used as the callback argument.

### Arguments

No arguments.

**LMX result type:** `@`.

```c
EVENT2_EXPORT_SYMBOL void * event_self_cbarg ( void )
```

**Result:** a value to be passed as the callback argument to event_new() or
event_assign().

**Call shape [`event_self_cbarg`](../net.lm2#L15523):**

```lm2
net\event\libevent\self_cbarg()
```

<details>
<summary>Details from the library documentation</summary>

The function event_new() takes a callback argument which is passed
to the event's callback function. To specify that the argument to be
passed to the callback function is the event that event_new() returns,
pass in the return value of event_self_cbarg() as the callback argument
for event_new().

For example:

struct event *ev = event_new(base, sock, events, callback, %event_self_cbarg());

For consistency with event_new(), it is possible to pass the return value
of this function as the callback argument for event_assign() – this
achieves the same result as passing the event in directly.

see: event_new(), event_assign()

</details>

**C implementation:** [event.c:2202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2202)

Source: [event.h:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1016) · [LMX adapter: net.lm2:15516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15516) · [event.h:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1039) · [LMX adapter: net.lm2:15516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15516)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f3df4d48eb089c26"></a>
## `event_set`

Prepare an event structure to be added.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_event` | Registered event containing its trigger and callback state. † |
| `arg2` | `evutil_socket_t` | Socket descriptor or signal number monitored by the event. † |
| `arg3` | `short` | Read/write/signal/persistence event flags to register. † |
| `arg4` | `event_set_arg4_callback` | Callback invoked when the registered event is active. † |
| `arg5` | `@` | Application context passed to the registered event callback. † |

```c
EVENT2_EXPORT_SYMBOL void event_set ( struct event * , evutil_socket_t , short , void ( * ) ( evutil_socket_t , short , void * ) , void * )
```

**Native result:** `void`.

**Call shape [`event_set`](../net.lm2#L14339):**

```lm2
net\event\libevent\set(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: event_set() is not recommended for new code, because it requires
a subsequent call to event_base_set() to be safe under most circumstances.
Use event_assign() or event_new() instead.

</details>

**C implementation:** [event.c:2193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2193)

Source: [event_compat.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-176) · [LMX adapter: net.lm2:14326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14326) · [event_compat.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent_compat.h&lang=en#line-184) · [LMX adapter: net.lm2:14326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14326) · [event.c:2193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-2193)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_13e00eb557254393"></a>
## `event_set_fatal_callback`

Override Libevent's behavior in the event of a fatal internal error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `event_fatal_cb` | Callback notified of fatal libevent errors. † |

```c
EVENT2_EXPORT_SYMBOL void event_set_fatal_callback ( event_fatal_cb cb )
```

**Native result:** `void`.

**Call shape [`event_set_fatal_callback`](../net.lm2#L10846):**

```lm2
net\event\libevent\set_fatal_callback(input_cb)
```

<details>
<summary>Details from the library documentation</summary>

By default, Libevent will call exit(1) if a programming error makes it
impossible to continue correct operation.  This function allows you to supply
another callback instead.  Note that if the function is ever invoked,
something is wrong with your program, or with Libevent: any subsequent calls
to Libevent may result in undefined behavior.

Libevent will (almost) always log an EVENT_LOG_ERR message before calling
this function; look at the last log message to see why Libevent has died.

</details>

**C implementation:** [log.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flog.c&lang=en#line-84)

Source: [event.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-742) · [LMX adapter: net.lm2:10841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10841) · [event.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-755) · [LMX adapter: net.lm2:10841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10841)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5140adb135a0dd90"></a>
## `event_set_log_callback`

Redirect Libevent's log messages.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `event_log_cb` | a function taking two arguments: an integer severity between EVENT_LOG_DEBUG and EVENT_LOG_ERR, and a string.  If cb is NULL, then the default log is used.  NOTE: The function you provide *must not* call any other libevent functionality.  Doing so can produce undefined behavior. |

```c
EVENT2_EXPORT_SYMBOL void event_set_log_callback ( event_log_cb cb )
```

**Native result:** `void`.

**Call shape [`event_set_log_callback`](../net.lm2#L10882):**

```lm2
net\event\libevent\set_log_callback(input_cb)
```

**C implementation:** [log.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flog.c&lang=en#line-213)

Source: [event.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-722) · [LMX adapter: net.lm2:10875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10875) · [event.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-733) · [LMX adapter: net.lm2:10875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10875)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3581fd1e57f8cde2"></a>
## `event_set_mem_functions`

Override the functions that Libevent uses for memory management.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `malloc_fn` | `event_set_mem_functions_malloc_fn_callback` | A replacement for malloc. |
| `realloc_fn` | `event_set_mem_functions_realloc_fn_callback` | A replacement for realloc |
| `free_fn` | `event_set_mem_functions_free_fn_callback` | A replacement for free. |

```c
EVENT2_EXPORT_SYMBOL void event_set_mem_functions ( void * ( * malloc_fn ) ( size_t sz ) , void * ( * realloc_fn ) ( void * ptr , size_t sz ) , void ( * free_fn ) ( void * ptr ) )
```

**Native result:** `void`.

**Call shape [`event_set_mem_functions`](../net.lm2#L11696):**

```lm2
net\event\libevent\set_mem_functions(input_malloc_fn input_realloc_fn input_free_fn)
```

<details>
<summary>Details from the library documentation</summary>

Usually, Libevent uses the standard libc functions malloc, realloc, and
free to allocate memory.  Passing replacements for those functions to
event_set_mem_functions() overrides this behavior.

Note that all memory returned from Libevent will be allocated by the
replacement functions rather than by malloc() and realloc().  Thus, if you
have replaced those functions, it will not be appropriate to free() memory
that you get from Libevent.  Instead, you must use the free_fn replacement
that you provided.

Note also that if you are going to call this function, you should do so
before any call to any Libevent function that does allocation.
Otherwise, those functions will allocate their memory using malloc(), but
then later free it using your provided free_fn.

</details>

**C implementation:** [event.c:3585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3585)

Source: [event.h:1516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1516) · [LMX adapter: net.lm2:11687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11687) · [event.h:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1539) · [LMX adapter: net.lm2:11687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11687)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5c55989ab83d6f48"></a>
## `evhttp_accept_socket`

Makes an HTTP server accept connections on the specified socket.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | a pointer to an evhttp object |
| `fd` | `evutil_socket_t` | a socket fd that is ready for accepting connections |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_accept_socket ( struct evhttp * http , evutil_socket_t fd )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evhttp_accept_socket`](../net.lm2#L14766):**

```lm2
net\event\libevent\evhttp_accept_socket(input_http input_fd)
```

<details>
<summary>Details from the library documentation</summary>

This may be useful to create a socket and then fork multiple instances
of an http server, or when a socket has been communicated via file
descriptor passing in situations where an http servers does not have
permissions to bind to a low-numbered port.

Can be called multiple times to have the http server listen to
multiple different sockets.

see: evhttp_bind_socket()

</details>

**C implementation:** [http.c:3750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3750)

Source: [http.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-117) · [LMX adapter: net.lm2:14757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14757) · [http.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-134) · [LMX adapter: net.lm2:14757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14757)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5bb74b73b35094a2"></a>
## `evhttp_accept_socket_with_handle`

Like evhttp_accept_socket(), but returns a handle for referencing the socket.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | a pointer to an evhttp object |
| `fd` | `evutil_socket_t` | a socket fd that is ready for accepting connections |

**LMX result type:** `@struct_evhttp_bound_socket`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_bound_socket * evhttp_accept_socket_with_handle ( struct evhttp * http , evutil_socket_t fd )
```

**Result:** Handle for the socket on success, NULL on failure.

**Call shape [`evhttp_accept_socket_with_handle`](../net.lm2#L14779):**

```lm2
net\event\libevent\evhttp_accept_socket_with_handle(input_http input_fd)
```

<details>
<summary>Details from the library documentation</summary>

The returned pointer is not valid after `http` is freed.

see: evhttp_accept_socket(), evhttp_del_accept_socket()

</details>

**C implementation:** [http.c:3771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3771)

Source: [http.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-136) · [LMX adapter: net.lm2:14770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14770) · [http.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-147) · [LMX adapter: net.lm2:14770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14770)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a9bcb9001b826de8"></a>
## `evhttp_add_header`

Adds a header to a list of existing headers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `headers` | `@struct_evkeyvalq` | the evkeyvalq object to which to add a header |
| `key` | `const: @char` | the name of the header |
| `value` | `const: @char` | the value belonging to the header |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_add_header ( struct evkeyvalq * headers , const char * key , const char * value )
```

**Result:** 0 on success, -1  otherwise.

**Call shape [`evhttp_add_header`](../net.lm2#L15133):**

```lm2
net\event\libevent\evhttp_add_header(input_headers input_key input_value)
```

<details>
<summary>Details from the library documentation</summary>

see: evhttp_find_header(), evhttp_clear_headers()

</details>

**C implementation:** [http.c:2002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2002)

Source: [http.h:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-877) · [LMX adapter: net.lm2:15123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15123) · [http.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-887) · [LMX adapter: net.lm2:15123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15123)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2bd6e4f6532a56b5"></a>
## `evhttp_add_server_alias`

Add a server alias to an http object. The http object can be a virtual host or the main server.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | the evhttp object |
| `alias` | `const: @char` | the alias to add |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_add_server_alias ( struct evhttp * http , const char * alias )
```

**Native result:** `int`.

**Call shape [`evhttp_add_server_alias`](../net.lm2#L14602):**

```lm2
net\event\libevent\evhttp_add_server_alias(input_http input_alias)
```

<details>
<summary>Details from the library documentation</summary>

see: evhttp_add_remove_alias()

</details>

**C implementation:** [http.c:3972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3972)

Source: [http.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-338) · [LMX adapter: net.lm2:14594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14594) · [http.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-347) · [LMX adapter: net.lm2:14594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14594)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_bde3e99fb7c38eaa"></a>
## `evhttp_add_virtual_host`

Adds a virtual host to the http server.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | the evhttp object to which to add a virtual host |
| `pattern` | `const: @char` | the glob pattern against which the hostname is matched. The match is case insensitive and follows otherwise regular shell matching. |
| `vhost` | `@struct_evhttp` | the virtual host to add the regular http server. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_add_virtual_host ( struct evhttp * http , const char * pattern , struct evhttp * vhost )
```

**Result:** 0 on success, -1 on failure

**Call shape [`evhttp_add_virtual_host`](../net.lm2#L14688):**

```lm2
net\event\libevent\evhttp_add_virtual_host(input_http input_pattern input_vhost)
```

<details>
<summary>Details from the library documentation</summary>

A virtual host is a newly initialized evhttp object that has request
callbacks set on it via evhttp_set_cb() or evhttp_set_gencb().  It
most not have any listing sockets associated with it.

If the virtual host has not been removed by the time that evhttp_free()
is called on the main http server, it will be automatically freed, too.

It is possible to have hierarchical vhosts.  For example: A vhost
with the pattern *.example.com may have other vhosts with patterns
foo.example.com and bar.example.com associated with it.

see: evhttp_remove_virtual_host()

</details>

**C implementation:** [http.c:3940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3940)

Source: [http.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-301) · [LMX adapter: net.lm2:14676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14676) · [http.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-324) · [LMX adapter: net.lm2:14676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14676)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eabf091a57387b23"></a>
## `evhttp_bind_listener`

The most low-level evhttp_bind/accept method: takes an evconnlistener, and returns an evhttp_bound_socket. The listener will be freed when the bound socket is freed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | HTTP server instance managed by libevent. † |
| `listener` | `@struct_evconnlistener` | Listener that accepts incoming network connections. † |

**LMX result type:** `@struct_evhttp_bound_socket`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_bound_socket * evhttp_bind_listener ( struct evhttp * http , struct evconnlistener * listener )
```

**Native result:** `struct evhttp_bound_socket *`.

**Call shape [`evhttp_bind_listener`](../net.lm2#L14845):**

```lm2
net\event\libevent\evhttp_bind_listener(input_http input_listener)
```

**C implementation:** [http.c:3794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3794)

Source: [http.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-149) · [LMX adapter: net.lm2:14836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14836) · [http.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-155) · [LMX adapter: net.lm2:14836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14836)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ca643d15856b170c"></a>
## `evhttp_bind_socket`

Binds an HTTP server on the specified address and port.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | a pointer to an evhttp object |
| `address` | `const: @char` | a string containing the IP address to listen(2) on |
| `port` | `ev_uint16_t` | the port number to listen on |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_bind_socket ( struct evhttp * http , const char * address , ev_uint16_t port )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evhttp_bind_socket`](../net.lm2#L14637):**

```lm2
net\event\libevent\evhttp_bind_socket(input_http input_address input_port)
```

<details>
<summary>Details from the library documentation</summary>

Can be called multiple times to bind the same http server
to multiple different ports.

see: evhttp_accept_socket()

</details>

**C implementation:** [http.c:3711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3711)

Source: [http.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-88) · [LMX adapter: net.lm2:14626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14626) · [http.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-101) · [LMX adapter: net.lm2:14626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14626)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a2a01e26d3708aa8"></a>
## `evhttp_bind_socket_with_handle`

Like evhttp_bind_socket(), but returns a handle for referencing the socket.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | a pointer to an evhttp object |
| `address` | `const: @char` | a string containing the IP address to listen(2) on |
| `port` | `ev_uint16_t` | the port number to listen on |

**LMX result type:** `@struct_evhttp_bound_socket`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_bound_socket * evhttp_bind_socket_with_handle ( struct evhttp * http , const char * address , ev_uint16_t port )
```

**Result:** Handle for the socket on success, NULL on failure.

**Call shape [`evhttp_bind_socket_with_handle`](../net.lm2#L14652):**

```lm2
net\event\libevent\evhttp_bind_socket_with_handle(input_http input_address input_port)
```

<details>
<summary>Details from the library documentation</summary>

The returned pointer is not valid after `http` is freed.

see: evhttp_bind_socket(), evhttp_del_accept_socket()

</details>

**C implementation:** [http.c:3721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3721)

Source: [http.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-103) · [LMX adapter: net.lm2:14641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14641) · [http.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-115) · [LMX adapter: net.lm2:14641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14641)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d025311c594369c3"></a>
## `evhttp_bound_socket_get_fd`

Get the raw file descriptor referenced by an evhttp_bound_socket.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bound_socket` | `@struct_evhttp_bound_socket` | a handle returned by evhttp_{bind,accept}_socket_with_handle |

**LMX result type:** `evutil_socket_t`.

```c
EVENT2_EXPORT_SYMBOL evutil_socket_t evhttp_bound_socket_get_fd ( struct evhttp_bound_socket * bound_socket )
```

**Result:** the file descriptor used by the bound socket

**Call shape [`evhttp_bound_socket_get_fd`](../net.lm2#L16644):**

```lm2
net\event\libevent\evhttp_bound_socket_get_fd(input_bound_socket)
```

<details>
<summary>Details from the library documentation</summary>

see: evhttp_bind_socket_with_handle(), evhttp_accept_socket_with_handle()

</details>

**C implementation:** [http.c:3810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3810)

Source: [http.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-197) · [LMX adapter: net.lm2:16637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16637) · [http.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-205) · [LMX adapter: net.lm2:16637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16637)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c2a93e7f95d112a7"></a>
## `evhttp_bound_socket_get_listener`

Return the listener used to implement a bound socket.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bound` | `@struct_evhttp_bound_socket` | HTTP listener binding holding the bound socket and connection listener. † |

**LMX result type:** `@struct_evconnlistener`.

```c
EVENT2_EXPORT_SYMBOL struct evconnlistener * evhttp_bound_socket_get_listener ( struct evhttp_bound_socket * bound )
```

**Native result:** `struct evconnlistener *`.

**Call shape [`evhttp_bound_socket_get_listener`](../net.lm2#L16654):**

```lm2
net\event\libevent\evhttp_bound_socket_get_listener(input_bound)
```

**C implementation:** [http.c:3816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3816)

Source: [http.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-157) · [LMX adapter: net.lm2:16648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16648) · [http.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-161) · [LMX adapter: net.lm2:16648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16648)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_dd8499459c0f7981"></a>
## `evhttp_cancel_request`

Cancels a pending HTTP request.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | the evhttp_request to cancel; req becomes invalid after this call. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_cancel_request ( struct evhttp_request * req )
```

**Native result:** `void`.

**Call shape [`evhttp_cancel_request`](../net.lm2#L16786):**

```lm2
net\event\libevent\evhttp_cancel_request(input_req)
```

<details>
<summary>Details from the library documentation</summary>

Cancels an ongoing HTTP request.  The callback associated with this request
is not executed and the request object is freed.  If the request is
currently being processed, e.g. it is ongoing, the corresponding
evhttp_connection object is going to get reset.

A request cannot be canceled if its callback has executed already. A request
may be canceled reentrantly from its chunked callback.

</details>

**C implementation:** [http.c:2870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2870)

Source: [http.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-796) · [LMX adapter: net.lm2:16781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16781) · [http.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-810) · [LMX adapter: net.lm2:16781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16781)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c8d397bf731d9387"></a>
## `evhttp_clear_headers`

Removes all headers from the header list.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `headers` | `@struct_evkeyvalq` | the evkeyvalq object from which to remove all headers |

```c
EVENT2_EXPORT_SYMBOL void evhttp_clear_headers ( struct evkeyvalq * headers )
```

**Native result:** `void`.

**Call shape [`evhttp_clear_headers`](../net.lm2#L16824):**

```lm2
net\event\libevent\evhttp_clear_headers(input_headers)
```

**C implementation:** [http.c:1947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1947)

Source: [http.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-889) · [LMX adapter: net.lm2:16819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16819) · [http.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-895) · [LMX adapter: net.lm2:16819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16819)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_93388c2d02ca7f83"></a>
## `evhttp_connection_base_bufferevent_new`

Create and return a connection object that can be used to for making HTTP requests. The connection object tries to resolve address and establish the connection when it is given an http request object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | the event_base to use for handling the connection |
| `dnsbase` | `@struct_evdns_base` | the dns_base to use for resolving host names; if not specified host name resolution will block. |
| `bev` | `@struct_bufferevent` | a bufferevent to use for connecting to the server; if NULL, a socket-based bufferevent will be created.  This buffrevent will be freed when the connection closes.  It must have no fd set on it. |
| `address` | `const: @char` | the address to which to connect |
| `port` | `ev_uint16_t` | the port to connect to |

**LMX result type:** `@struct_evhttp_connection`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evhttp_connection_base_bufferevent_new ( struct event_base * base , struct evdns_base * dnsbase , struct bufferevent * bev , const char * address , ev_uint16_t port )
```

**Result:** an evhttp_connection object that can be used for making requests or
NULL on error

**Call shape [`evhttp_connection_base_bufferevent_new`](../net.lm2#L14170):**

```lm2
net\event\libevent\evhttp_connection_base_bufferevent_new(input_base input_dnsbase input_bev input_address input_port)
```

**C implementation:** [http.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2545)

Source: [http.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-507) · [LMX adapter: net.lm2:14151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14151) · [http.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-524) · [LMX adapter: net.lm2:14151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14151)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b1371f0f91385957"></a>
## `evhttp_connection_base_new`

Create and return a connection object that can be used to for making HTTP requests. The connection object tries to resolve address and establish the connection when it is given an http request object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | the event_base to use for handling the connection |
| `dnsbase` | `@struct_evdns_base` | the dns_base to use for resolving host names; if not specified host name resolution will block. |
| `address` | `const: @char` | the address to which to connect |
| `port` | `ev_uint16_t` | the port to connect to |

**LMX result type:** `@struct_evhttp_connection`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evhttp_connection_base_new ( struct event_base * base , struct evdns_base * dnsbase , const char * address , ev_uint16_t port )
```

**Result:** an evhttp_connection object that can be used for making requests or
NULL on error

**Call shape [`evhttp_connection_base_new`](../net.lm2#L14146):**

```lm2
net\event\libevent\evhttp_connection_base_new(input_base input_dnsbase input_address input_port)
```

**C implementation:** [http.c:2621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2621)

Source: [http.h:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-631) · [LMX adapter: net.lm2:14131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14131) · [http.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-645) · [LMX adapter: net.lm2:14131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14131)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_dfc597a067da642c"></a>
## `evhttp_connection_free`

Frees an http connection

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_free ( struct evhttp_connection * evcon )
```

**Native result:** `void`.

**Call shape [`evhttp_connection_free`](../net.lm2#L16696):**

```lm2
net\event\libevent\evhttp_connection_free(input_evcon)
```

<details>
<summary>Details from the library documentation</summary>

Clean up a connection object

</details>

**C implementation:** [http.c:1230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1230)

Source: [http.c:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1225) · [http.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-712) · [LMX adapter: net.lm2:16691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16691) · [http.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-714) · [LMX adapter: net.lm2:16691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16691)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6e39fed00f6fbf29"></a>
## `evhttp_connection_free_on_completion`

Disowns a given connection object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_free_on_completion ( struct evhttp_connection * evcon )
```

**Native result:** `void`.

**Call shape [`evhttp_connection_free_on_completion`](../net.lm2#L16702):**

```lm2
net\event\libevent\evhttp_connection_free_on_completion(input_evcon)
```

<details>
<summary>Details from the library documentation</summary>

Can be used to tell libevent to free the connection object after
the last request has completed or failed.

</details>

**C implementation:** [http.c:1288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1288)

Source: [http.h:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-716) · [LMX adapter: net.lm2:16691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16691) · [http.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-722) · [LMX adapter: net.lm2:16691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16691)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_bea85a12ccce48b0"></a>
## `evhttp_connection_get_addr`

Get the remote address associated with this connection. extracted from getpeername() OR from nameserver.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |

**LMX result type:** `const: @struct_sockaddr`.

```c
EVENT2_EXPORT_SYMBOL const struct sockaddr * evhttp_connection_get_addr ( struct evhttp_connection * evcon )
```

**Result:** NULL if getpeername() return non success,
or connection is not connected,
otherwise it return pointer to struct sockaddr_storage

**Call shape [`evhttp_connection_get_addr`](../net.lm2#L16667):**

```lm2
net\event\libevent\evhttp_connection_get_addr(input_evcon)
```

**C implementation:** [http.c:2724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2724)

Source: [http.h:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-768) · [LMX adapter: net.lm2:16659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16659) · [http.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-776) · [LMX adapter: net.lm2:16659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16659)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b82018826c2951d6"></a>
## `evhttp_connection_get_base`

Returns the underlying event_base for this connection

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |

**LMX result type:** `@struct_event_base`.

```c
EVENT2_EXPORT_SYMBOL struct event_base * evhttp_connection_get_base ( struct evhttp_connection * req )
```

**Native result:** `struct event_base *`.

**Call shape [`evhttp_connection_get_base`](../net.lm2#L16712):**

```lm2
net\event\libevent\evhttp_connection_get_base(input_req)
```

**C implementation:** [http.c:4247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4247)

Source: [http.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-698) · [LMX adapter: net.lm2:16706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16706) · [http.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-702) · [LMX adapter: net.lm2:16706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16706)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7ee680783acce6ab"></a>
## `evhttp_connection_get_bufferevent`

Return the bufferevent that an evhttp_connection is using.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |

**LMX result type:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * evhttp_connection_get_bufferevent ( struct evhttp_connection * evcon )
```

**Native result:** `struct bufferevent *`.

**Call shape [`evhttp_connection_get_bufferevent`](../net.lm2#L16677):**

```lm2
net\event\libevent\evhttp_connection_get_bufferevent(input_evcon)
```

**C implementation:** [http.c:2609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2609)

Source: [http.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-527) · [LMX adapter: net.lm2:16671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16671) · [http.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-531) · [LMX adapter: net.lm2:16671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16671)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8aad19b3b26eaf43"></a>
## `evhttp_connection_get_peer`

Get the remote address and port associated with this connection.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |
| `address` | `@@char` | Receives the peer address string for the HTTP connection. † |
| `port` | `@ev_uint16_t` | Receives the peer TCP port for the HTTP connection. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_get_peer ( struct evhttp_connection * evcon , char * * address , ev_uint16_t * port )
```

**Native result:** `void`.

**Call shape [`evhttp_connection_get_peer`](../net.lm2#L14546):**

```lm2
net\event\libevent\evhttp_connection_get_peer(input_evcon input_address input_port)
```

**C implementation:** [http.c:2716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2716)

Source: [http.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-763) · [LMX adapter: net.lm2:14537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14537) · [http.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-765) · [LMX adapter: net.lm2:14537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14537)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_002082a19f16e198"></a>
## `evhttp_connection_get_server`

Return the HTTP server associated with this connection, or NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |

**LMX result type:** `@struct_evhttp`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp * evhttp_connection_get_server ( struct evhttp_connection * evcon )
```

**Native result:** `struct evhttp *`.

**Call shape [`evhttp_connection_get_server`](../net.lm2#L16687):**

```lm2
net\event\libevent\evhttp_connection_get_server(input_evcon)
```

**C implementation:** [http.c:2615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2615)

Source: [http.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-533) · [LMX adapter: net.lm2:16681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16681) · [http.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-537) · [LMX adapter: net.lm2:16681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16681)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a226a6613f60cb53"></a>
## `evhttp_connection_new`

A connection object that can be used to for making HTTP requests. The connection object tries to establish the connection when it is given an http request object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `const: @char` | Remote host/address for the HTTP connection. † |
| `port` | `ev_uint16_t` | Network port number for the endpoint. † |

**LMX result type:** `@struct_evhttp_connection`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evhttp_connection_new ( const char * address , ev_uint16_t port )
```

**Native result:** `struct evhttp_connection *`.

**Call shape [`evhttp_connection_new`](../net.lm2#L11556):**

```lm2
net\event\libevent\evhttp_connection_new(input_address input_port)
```

<details>
<summary>Details from the library documentation</summary>

Creates a TCP connection to the specified port and executes a callback
when finished.  Failure or success is indicate by the passed connection
object.

Although this interface accepts a hostname, it is intended to take
only numeric hostnames so that non-blocking DNS resolution can
happen elsewhere.

deprecated: It does not allow an event base to be specified

</details>

**C implementation:** [http.c:2539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2539)

Source: [http.c:2528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2528) · [http_compat.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp_compat.h&lang=en#line-65) · [LMX adapter: net.lm2:11547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11547) · [http_compat.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp_compat.h&lang=en#line-73) · [LMX adapter: net.lm2:11547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11547)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_454bed15c66250e1"></a>
## `evhttp_connection_set_base`

Associates an event base with the connection - can only be called on a freshly created connection object that has not been used yet.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |
| `base` | `@struct_event_base` | Event-loop instance managing registered events. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_base ( struct evhttp_connection * evcon , struct event_base * base )
```

**Native result:** `void`.

**Call shape [`evhttp_connection_set_base`](../net.lm2#L14559):**

```lm2
net\event\libevent\evhttp_connection_set_base(input_evcon input_base)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: XXXX Why?

</details>

**C implementation:** [http.c:2650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2650)

Source: [http_compat.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp_compat.h&lang=en#line-76) · [LMX adapter: net.lm2:14551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14551) · [http_compat.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp_compat.h&lang=en#line-83) · [LMX adapter: net.lm2:14551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14551)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_efeeccb38c2a0cf7"></a>
## `evhttp_connection_set_closecb`

Set a callback for connection close.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |
| `arg2` | `evhttp_connection_set_closecb_arg2_callback` | Callback notified when the HTTP connection closes. † |
| `arg3` | `@` | Application context passed to the HTTP connection-close callback. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_closecb ( struct evhttp_connection * evcon , void ( * ) ( struct evhttp_connection * , void * ) , void * )
```

**Native result:** `void`.

**Call shape [`evhttp_connection_set_closecb`](../net.lm2#L14462):**

```lm2
net\event\libevent\evhttp_connection_set_closecb(input_evcon input_arg2 input_arg3)
```

**C implementation:** [http.c:2708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2708)

Source: [http.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-758) · [LMX adapter: net.lm2:14453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14453) · [http.h:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-760) · [LMX adapter: net.lm2:14453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14453) · [http.c:2708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2708)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_895c80bc392058f9"></a>
## `evhttp_connection_set_family`

Set family hint for DNS requests.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |
| `family` | `int` | Address family used for HTTP connection resolution. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_family ( struct evhttp_connection * evcon , int family )
```

**Native result:** `void`.

**Call shape [`evhttp_connection_set_family`](../net.lm2#L14474):**

```lm2
net\event\libevent\evhttp_connection_set_family(input_evcon input_family)
```

**C implementation:** [http.c:2627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2627)

Source: [http.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-649) · [LMX adapter: net.lm2:14467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14467) · [http.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-653) · [LMX adapter: net.lm2:14467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14467)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b82ff23275d63f4c"></a>
## `evhttp_connection_set_flags`

Set connection flags.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |
| `flags` | `int` | HTTP server/connection/URI mode flags defined for the selected API operation. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_connection_set_flags ( struct evhttp_connection * evcon , int flags )
```

**Result:** 0 on success, otherwise non zero (for example if flag doesn't
supported).

**Call shape [`evhttp_connection_set_flags`](../net.lm2#L14487):**

```lm2
net\event\libevent\evhttp_connection_set_flags(input_evcon input_flags)
```

<details>
<summary>Details from the library documentation</summary>

see: EVHTTP_CON_*

</details>

**C implementation:** [http.c:2633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2633)

Source: [http.h:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-666) · [LMX adapter: net.lm2:14478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14478) · [http.h:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-674) · [LMX adapter: net.lm2:14478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14478)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_357fefcb26579f06"></a>
## `evhttp_connection_set_initial_retry_tv`

Sets the delay before retrying requests on this connection. This is only used if evhttp_connection_set_retries is used to make the number of retries at least one. Each retry after the first is twice as long as the one before it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |
| `tv` | `const: @struct_timeval` | Timeval interval for the connection timeout or initial retry delay selected by this operation. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_initial_retry_tv ( struct evhttp_connection * evcon , const struct timeval * tv )
```

**Native result:** `void`.

**Call shape [`evhttp_connection_set_initial_retry_tv`](../net.lm2#L14524):**

```lm2
net\event\libevent\evhttp_connection_set_initial_retry_tv(input_evcon input_tv)
```

**C implementation:** [http.c:2689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2689)

Source: [http.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-745) · [LMX adapter: net.lm2:14514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14514) · [http.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-750) · [LMX adapter: net.lm2:14514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14514)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_35271eff872f1dc9"></a>
## `evhttp_connection_set_local_address`

sets the ip address from which http connections are made

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |
| `address` | `const: @char` | Local source address used when opening the HTTP connection. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_local_address ( struct evhttp_connection * evcon , const char * address )
```

**Native result:** `void`.

**Call shape [`evhttp_connection_set_local_address`](../net.lm2#L14415):**

```lm2
net\event\libevent\evhttp_connection_set_local_address(input_evcon input_address)
```

**C implementation:** [http.c:1293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1293)

Source: [http.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-724) · [LMX adapter: net.lm2:14408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14408) · [http.h:726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-726) · [LMX adapter: net.lm2:14408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14408)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0399a7df95b2ea8f"></a>
## `evhttp_connection_set_local_port`

sets the local port from which http connections are made

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |
| `port` | `ev_uint16_t` | Network port number for the endpoint. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_local_port ( struct evhttp_connection * evcon , ev_uint16_t port )
```

**Native result:** `void`.

**Call shape [`evhttp_connection_set_local_port`](../net.lm2#L14448):**

```lm2
net\event\libevent\evhttp_connection_set_local_port(input_evcon input_port)
```

**C implementation:** [http.c:1304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1304)

Source: [http.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-729) · [LMX adapter: net.lm2:14441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14441) · [http.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-731) · [LMX adapter: net.lm2:14441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14441)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1d8a18a8801fe72a"></a>
## `evhttp_connection_set_max_body_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |
| `new_max_body_size` | `ev_ssize_t` | Maximum accepted HTTP message-body size in bytes. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_max_body_size ( struct evhttp_connection * evcon , ev_ssize_t new_max_body_size )
```

**Native result:** `void`.

**Call shape [`evhttp_connection_set_max_body_size`](../net.lm2#L14426):**

```lm2
net\event\libevent\evhttp_connection_set_max_body_size(input_evcon input_new_max_body_size)
```

**C implementation:** [http.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-652)

Source: [http.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-709) · [LMX adapter: net.lm2:14420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14420)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ba1410d6e7124574"></a>
## `evhttp_connection_set_max_headers_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |
| `new_max_headers_size` | `ev_ssize_t` | Maximum accepted HTTP header-block size in bytes. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_max_headers_size ( struct evhttp_connection * evcon , ev_ssize_t new_max_headers_size )
```

**Native result:** `void`.

**Call shape [`evhttp_connection_set_max_headers_size`](../net.lm2#L14436):**

```lm2
net\event\libevent\evhttp_connection_set_max_headers_size(input_evcon input_new_max_headers_size)
```

**C implementation:** [http.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-643)

Source: [http.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-705) · [LMX adapter: net.lm2:14430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14430)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0800f58d49cee447"></a>
## `evhttp_connection_set_retries`

Sets the retry limit for this connection - -1 repeats indefinitely

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |
| `retry_max` | `int` | Maximum number of HTTP connection retry attempts. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_retries ( struct evhttp_connection * evcon , int retry_max )
```

**Native result:** `void`.

**Call shape [`evhttp_connection_set_retries`](../net.lm2#L14498):**

```lm2
net\event\libevent\evhttp_connection_set_retries(input_evcon input_retry_max)
```

**C implementation:** [http.c:2701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2701)

Source: [http.h:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-753) · [LMX adapter: net.lm2:14491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14491) · [http.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-755) · [LMX adapter: net.lm2:14491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14491)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f92bcee24dbc9359"></a>
## `evhttp_connection_set_timeout`

Sets the timeout in seconds for events related to this connection

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |
| `timeout_in_secs` | `int` | HTTP connection timeout in seconds. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_timeout ( struct evhttp_connection * evcon , int timeout_in_secs )
```

**Native result:** `void`.

**Call shape [`evhttp_connection_set_timeout`](../net.lm2#L14509):**

```lm2
net\event\libevent\evhttp_connection_set_timeout(input_evcon input_timeout_in_secs)
```

**C implementation:** [http.c:2660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2660)

Source: [http.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-734) · [LMX adapter: net.lm2:14502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14502) · [http.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-736) · [LMX adapter: net.lm2:14502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14502)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_dcb9ed19dc55d4f7"></a>
## `evhttp_connection_set_timeout_tv`

Sets the timeout for events related to this connection. Takes a struct timeval.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP connection managed by libevent. † |
| `tv` | `const: @struct_timeval` | Timeval interval for the connection timeout or initial retry delay selected by this operation. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_timeout_tv ( struct evhttp_connection * evcon , const struct timeval * tv )
```

**Native result:** `void`.

**Call shape [`evhttp_connection_set_timeout_tv`](../net.lm2#L14532):**

```lm2
net\event\libevent\evhttp_connection_set_timeout_tv(input_evcon input_tv)
```

**C implementation:** [http.c:2674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2674)

Source: [http.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-739) · [LMX adapter: net.lm2:14514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14514) · [http.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-742) · [LMX adapter: net.lm2:14514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14514)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_aca1b0c41c18e394"></a>
## `evhttp_decode_uri`

Helper function to sort of decode a URI-encoded string. Unlike evhttp_uridecode, it decodes all plus characters that appear _after_ the first question mark character, but no plusses that occur before. This is not a good way to decode URIs in whole or in part.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `const: @char` | an encoded URI |

**LMX result type:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evhttp_decode_uri ( const char * uri )
```

**Result:** a newly allocated unencoded URI or NULL on failure

**Call shape [`evhttp_decode_uri`](../net.lm2#L10419):**

```lm2
net\event\libevent\evhttp_decode_uri(input_uri)
```

<details>
<summary>Details from the library documentation</summary>

The returned string must be freed by the caller

deprecated

deprecated: This function is deprecated; you probably want to use
evhttp_uridecode instead.

</details>

**C implementation:** [http.c:3371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3371)

Source: [http.c:3369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3369) · [http.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-931) · [LMX adapter: net.lm2:10410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10410) · [http.h:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-946) · [LMX adapter: net.lm2:10410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10410)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_30afa1f6ae05543a"></a>
## `evhttp_del_accept_socket`

Makes an HTTP server stop accepting connections on the specified socket

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | a pointer to an evhttp object |
| `bound_socket` | `@struct_evhttp_bound_socket` | a handle returned by evhttp_{bind,accept}_socket_with_handle |

```c
EVENT2_EXPORT_SYMBOL void evhttp_del_accept_socket ( struct evhttp * http , struct evhttp_bound_socket * bound_socket )
```

**Native result:** `void`.

**Call shape [`evhttp_del_accept_socket`](../net.lm2#L14857):**

```lm2
net\event\libevent\evhttp_del_accept_socket(input_http input_bound_socket)
```

<details>
<summary>Details from the library documentation</summary>

This may be useful when a socket has been sent via file descriptor passing
and is no longer needed by the current process.

If you created this bound socket with evhttp_bind_socket_with_handle or
evhttp_accept_socket_with_handle, this function closes the fd you provided.
If you created this bound socket with evhttp_bind_listener, this function
frees the listener you provided.

bound_socket is an invalid pointer after this call returns.

see: evhttp_bind_socket_with_handle(), evhttp_accept_socket_with_handle()

</details>

**C implementation:** [http.c:3822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3822)

Source: [http.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-177) · [LMX adapter: net.lm2:14850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14850) · [http.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-195) · [LMX adapter: net.lm2:14850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14850)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1f3cd0042ad3460d"></a>
## `evhttp_del_cb`

Removes the callback for a specified URI

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_evhttp` | HTTP server instance managed by libevent. † |
| `arg2` | `const: @char` | URI or URL identifying the resource used by the operation. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_del_cb ( struct evhttp * , const char * )
```

**Native result:** `int`.

**Call shape [`evhttp_del_cb`](../net.lm2#L14590):**

```lm2
net\event\libevent\evhttp_del_cb(input_arg1 input_arg2)
```

**C implementation:** [http.c:4106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4106)

Source: [http.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-264) · [LMX adapter: net.lm2:14582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14582) · [http.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-266) · [LMX adapter: net.lm2:14582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14582) · [http.c:4106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4106)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7c8a493b0c15e0d6"></a>
## `evhttp_encode_uri`

Helper function to encode a string for inclusion in a URI. All characters are replaced by their hex-escaped (%22) equivalents, except for characters explicitly unreserved by RFC3986 -- that is, ASCII alphanumeric characters, hyphen, dot, underscore, and tilde.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | an unencoded string |

**LMX result type:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evhttp_encode_uri ( const char * str )
```

**Result:** a newly allocated URI-encoded string or NULL on failure

**Call shape [`evhttp_encode_uri`](../net.lm2#L10406):**

```lm2
net\event\libevent\evhttp_encode_uri(input_str)
```

<details>
<summary>Details from the library documentation</summary>

The returned string must be freed by the caller.

</details>

**C implementation:** [http.c:3326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3326)

Source: [http.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-900) · [LMX adapter: net.lm2:10397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10397) · [http.h:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-912) · [LMX adapter: net.lm2:10397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10397)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e69be39f4123204a"></a>
## `evhttp_find_header`

Finds the value belonging to a header.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `headers` | `const: @struct_evkeyvalq` | the evkeyvalq object in which to find the header |
| `key` | `const: @char` | the name of the header to find |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_find_header ( const struct evkeyvalq * headers , const char * key )
```

**Result:** a pointer to the value for the header or NULL if the header
could not be found.

**Call shape [`evhttp_find_header`](../net.lm2#L12046):**

```lm2
net\event\libevent\evhttp_find_header(input_headers input_key)
```

<details>
<summary>Details from the library documentation</summary>

see: evhttp_add_header(), evhttp_remove_header()

</details>

**C implementation:** [http.c:1908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1908)

Source: [http.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-853) · [LMX adapter: net.lm2:12037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12037) · [http.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-863) · [LMX adapter: net.lm2:12037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12037)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c26ff7340a8e52d5"></a>
## `evhttp_foreach_bound_socket`

Applies the function specified in the first argument to all evhttp_bound_sockets associated with "http". The user must not attempt to free or remove any connections, sockets or listeners in the callback "function".

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | pointer to an evhttp object |
| `function` | `@evhttp_bound_socket_foreach_fn` | function to apply to every bound socket |
| `argument` | `@` | pointer value passed to function for every socket iterated |

```c
EVENT2_EXPORT_SYMBOL void evhttp_foreach_bound_socket ( struct evhttp * http , evhttp_bound_socket_foreach_fn * function , void * argument )
```

**Native result:** `void`.

**Call shape [`evhttp_foreach_bound_socket`](../net.lm2#L14831):**

```lm2
net\event\libevent\evhttp_foreach_bound_socket(input_http input_function input_argument)
```

**C implementation:** [http.c:3760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3760)

Source: [http.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-164) · [LMX adapter: net.lm2:14821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14821) · [http.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-175) · [LMX adapter: net.lm2:14821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14821)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a1c4b0d22b097ff1"></a>
## `evhttp_free`

Free the previously created HTTP server.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | the evhttp server object to be freed |

```c
EVENT2_EXPORT_SYMBOL void evhttp_free ( struct evhttp * http )
```

**Native result:** `void`.

**Call shape [`evhttp_free`](../net.lm2#L16609):**

```lm2
net\event\libevent\evhttp_free(input_http)
```

<details>
<summary>Details from the library documentation</summary>

Works only if no requests are currently being served.

see: evhttp_start()

</details>

**C implementation:** [http.c:3893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3893)

Source: [http.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-207) · [LMX adapter: net.lm2:16604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16604) · [http.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-216) · [LMX adapter: net.lm2:16604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16604)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4ab9d71eac35d880"></a>
## `evhttp_htmlescape`

Escape HTML character entities in a string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `html` | `const: @char` | an unescaped HTML string |

**LMX result type:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evhttp_htmlescape ( const char * html )
```

**Result:** an escaped HTML string or NULL on error

**Call shape [`evhttp_htmlescape`](../net.lm2#L10360):**

```lm2
net\event\libevent\evhttp_htmlescape(input_html)
```

<details>
<summary>Details from the library documentation</summary>

Replaces <, >, ", ' and & with <, >, ",
' and & correspondingly.

The returned string needs to be freed by the caller.

Replaces <, >, ", ' and & with <, >, ",
' and & correspondingly.

The returned string needs to be freed by the caller.

</details>

**C implementation:** [http.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-270)

Source: [http.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-262) · [http.h:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1009) · [LMX adapter: net.lm2:10353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10353) · [http.h:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1021) · [LMX adapter: net.lm2:10353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10353)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6955299b877232a1"></a>
## `evhttp_make_request`

Make an HTTP request over the specified connection.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | the evhttp_connection object over which to send the request |
| `req` | `@struct_evhttp_request` | the previously created and configured request object |
| `type` | `enum_evhttp_cmd_type` | the request type EVHTTP_REQ_GET, EVHTTP_REQ_POST, etc. |
| `uri` | `const: @char` | the URI associated with the request |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_make_request ( struct evhttp_connection * evcon , struct evhttp_request * req , enum evhttp_cmd_type type , const char * uri )
```

**Result:** 0 on success, -1 on failure

**Call shape [`evhttp_make_request`](../net.lm2#L14577):**

```lm2
net\event\libevent\evhttp_make_request(input_evcon input_req input_type input_uri)
```

<details>
<summary>Details from the library documentation</summary>

The connection gets ownership of the request.  On failure, the
request object is no longer valid as it has been freed.

Starts an HTTP request on the provided evhttp_connection object.
If the connection object is not connected to the web server already,
this will start the connection.

see: evhttp_cancel_request()

</details>

**C implementation:** [http.c:2814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2814)

Source: [http.c:2807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2807) · [http.h:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-778) · [LMX adapter: net.lm2:14564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14564) · [http.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-792) · [LMX adapter: net.lm2:14564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14564)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_572f1648d8ca40a0"></a>
## `evhttp_new`

Create a new HTTP server.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | (optional) the event base to receive the HTTP events |

**LMX result type:** `@struct_evhttp`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp * evhttp_new ( struct event_base * base )
```

**Result:** a pointer to a newly initialized evhttp server structure or NULL
on error

**Call shape [`evhttp_new`](../net.lm2#L16566):**

```lm2
net\event\libevent\evhttp_new(input_base)
```

<details>
<summary>Details from the library documentation</summary>

see: evhttp_free()

</details>

**C implementation:** [http.c:3860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3860)

Source: [http.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-77) · [LMX adapter: net.lm2:16559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16559) · [http.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-86) · [LMX adapter: net.lm2:16559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16559)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2f15a2a0fee8a0fd"></a>
## `evhttp_parse_query`

Helper function to parse out arguments in a query.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `const: @char` | the request URI |
| `headers` | `@struct_evkeyvalq` | the head of the evkeyval queue |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_parse_query ( const char * uri , struct evkeyvalq * headers )
```

**Result:** 0 on success, -1 on failure

**Call shape [`evhttp_parse_query`](../net.lm2#L11629):**

```lm2
net\event\libevent\evhttp_parse_query(input_uri input_headers)
```

<details>
<summary>Details from the library documentation</summary>

Parsing a URI like

http://foo.com/?q=test&s=some+thing

will result in two entries in the key value queue.

The first entry is: key="q", value="test"
The second entry is: key="s", value="some thing"

deprecated: This function is deprecated as of Libevent 2.0.9.  Use
evhttp_uri_parse and evhttp_parse_query_str instead.

</details>

**C implementation:** [http.c:3486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3486)

Source: [http.h:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-967) · [LMX adapter: net.lm2:11620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11620) · [http.h:987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-987) · [LMX adapter: net.lm2:11620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11620)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f00fc103fd28b9a5"></a>
## `evhttp_parse_query_str`

Helper function to parse out arguments from the query portion of an HTTP URI.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `const: @char` | URI or URL identifying the resource used by the operation. † |
| `headers` | `@struct_evkeyvalq` | the head of the evkeyval queue |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_parse_query_str ( const char * uri , struct evkeyvalq * headers )
```

**Result:** 0 on success, -1 on failure

**Call shape [`evhttp_parse_query_str`](../net.lm2#L11637):**

```lm2
net\event\libevent\evhttp_parse_query_str(input_uri input_headers)
```

<details>
<summary>Details from the library documentation</summary>

Parsing a query string like

q=test&s=some+thing

will result in two entries in the key value queue.

The first entry is: key="q", value="test"
The second entry is: key="s", value="some thing"

</details>

**C implementation:** [http.c:3491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3491)

Source: [http.h:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-989) · [LMX adapter: net.lm2:11620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11620) · [http.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1007) · [LMX adapter: net.lm2:11620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11620)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_fb1a937be8260ae5"></a>
## `evhttp_remove_header`

Removes a header from a list of existing headers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `headers` | `@struct_evkeyvalq` | the evkeyvalq object from which to remove a header |
| `key` | `const: @char` | the name of the header to remove |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_remove_header ( struct evkeyvalq * headers , const char * key )
```

**Result:** 0 if the header was removed, -1  otherwise.

**Call shape [`evhttp_remove_header`](../net.lm2#L15118):**

```lm2
net\event\libevent\evhttp_remove_header(input_headers input_key)
```

<details>
<summary>Details from the library documentation</summary>

Returns 0,  if the header was successfully removed.
Returns -1, if the header could not be found.

see: evhttp_find_header(), evhttp_add_header()

</details>

**C implementation:** [http.c:1967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1967)

Source: [http.c:1961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-1961) · [http.h:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-866) · [LMX adapter: net.lm2:15109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15109) · [http.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-875) · [LMX adapter: net.lm2:15109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15109)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f873a67c69bb23c7"></a>
## `evhttp_remove_server_alias`

Remove a server alias from an http object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | the evhttp object |
| `alias` | `const: @char` | the alias to remove |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_remove_server_alias ( struct evhttp * http , const char * alias )
```

**Native result:** `int`.

**Call shape [`evhttp_remove_server_alias`](../net.lm2#L14609):**

```lm2
net\event\libevent\evhttp_remove_server_alias(input_http input_alias)
```

<details>
<summary>Details from the library documentation</summary>

see: evhttp_add_server_alias()

</details>

**C implementation:** [http.c:3992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3992)

Source: [http.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-349) · [LMX adapter: net.lm2:14594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14594) · [http.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-357) · [LMX adapter: net.lm2:14594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14594)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d307ed394366d75a"></a>
## `evhttp_remove_virtual_host`

Removes a virtual host from the http server.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | the evhttp object from which to remove the virtual host |
| `vhost` | `@struct_evhttp` | the virtual host to remove from the regular http server. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_remove_virtual_host ( struct evhttp * http , struct evhttp * vhost )
```

**Result:** 0 on success, -1 on failure

**Call shape [`evhttp_remove_virtual_host`](../net.lm2#L16621):**

```lm2
net\event\libevent\evhttp_remove_virtual_host(input_http input_vhost)
```

<details>
<summary>Details from the library documentation</summary>

see: evhttp_add_virtual_host()

</details>

**C implementation:** [http.c:3958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3958)

Source: [http.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-327) · [LMX adapter: net.lm2:16613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16613) · [http.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-336) · [LMX adapter: net.lm2:16613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16613)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_01da5910a3d4e38f"></a>
## `evhttp_request_free`

Frees the request object and removes associated events.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_free ( struct evhttp_request * req )
```

**Native result:** `void`.

**Call shape [`evhttp_request_free`](../net.lm2#L16792):**

```lm2
net\event\libevent\evhttp_request_free(input_req)
```

**C implementation:** [http.c:4195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4195)

Source: [http.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-627) · [LMX adapter: net.lm2:16781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16781) · [http.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-629) · [LMX adapter: net.lm2:16781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16781)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_43b8199b89b4be7e"></a>
## `evhttp_request_get_command`

Returns the request command

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `const: @struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |

**LMX result type:** `enum_evhttp_cmd_type`.

```c
EVENT2_EXPORT_SYMBOL enum evhttp_cmd_type evhttp_request_get_command ( const struct evhttp_request * req )
```

**Native result:** `enum evhttp_cmd_type`.

**Call shape [`evhttp_request_get_command`](../net.lm2#L15832):**

```lm2
net\event\libevent\evhttp_request_get_command(input_req)
```

**C implementation:** [http.c:4339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4339)

Source: [http.h:823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-823) · [LMX adapter: net.lm2:15826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15826) · [http.h:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-825) · [LMX adapter: net.lm2:15826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15826)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_01e221f9c5152015"></a>
## `evhttp_request_get_connection`

Returns the connection object associated with the request or NULL

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |

**LMX result type:** `@struct_evhttp_connection`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evhttp_request_get_connection ( struct evhttp_request * req )
```

**Native result:** `struct evhttp_connection *`.

**Call shape [`evhttp_request_get_connection`](../net.lm2#L16761):**

```lm2
net\event\libevent\evhttp_request_get_connection(input_req)
```

<details>
<summary>Details from the library documentation</summary>

The user needs to either free the request explicitly or call
evhttp_send_reply_end().

</details>

**C implementation:** [http.c:4241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4241)

Source: [http.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-689) · [LMX adapter: net.lm2:16755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16755) · [http.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-696) · [LMX adapter: net.lm2:16755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16755)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c29a56ba008f85b1"></a>
## `evhttp_request_get_evhttp_uri`

Returns the request URI (parsed)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `const: @struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |

**LMX result type:** `const: @struct_evhttp_uri`.

```c
EVENT2_EXPORT_SYMBOL const struct evhttp_uri * evhttp_request_get_evhttp_uri ( const struct evhttp_request * req )
```

**Native result:** `const struct evhttp_uri *`.

**Call shape [`evhttp_request_get_evhttp_uri`](../net.lm2#L15851):**

```lm2
net\event\libevent\evhttp_request_get_evhttp_uri(input_req)
```

**C implementation:** [http.c:4293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4293)

Source: [http.h:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-820) · [LMX adapter: net.lm2:15845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15845) · [http.h:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-822) · [LMX adapter: net.lm2:15845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15845)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cfb17dc50d213332"></a>
## `evhttp_request_get_host`

Returns the host associated with the request. If a client sends an absolute URI, the host part of that is preferred. Otherwise, the input headers are searched for a Host: header. NULL is returned if no absolute URI or Host: header is provided.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_request_get_host ( struct evhttp_request * req )
```

**Native result:** `const char *`.

**Call shape [`evhttp_request_get_host`](../net.lm2#L16725):**

```lm2
net\event\libevent\evhttp_request_get_host(input_req)
```

**C implementation:** [http.c:4301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4301)

Source: [http.h:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-844) · [LMX adapter: net.lm2:16717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16717) · [http.h:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-849) · [LMX adapter: net.lm2:16717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16717)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4016acbccf745e1a"></a>
## `evhttp_request_get_input_buffer`

Returns the input buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |

**LMX result type:** `@struct_evbuffer`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * evhttp_request_get_input_buffer ( struct evhttp_request * req )
```

**Native result:** `struct evbuffer *`.

**Call shape [`evhttp_request_get_input_buffer`](../net.lm2#L16745):**

```lm2
net\event\libevent\evhttp_request_get_input_buffer(input_req)
```

**C implementation:** [http.c:4368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4368)

Source: [http.c:4367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4367) · [http.h:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-838) · [LMX adapter: net.lm2:16739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16739) · [http.h:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-840) · [LMX adapter: net.lm2:16739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16739)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_70426f64163af811"></a>
## `evhttp_request_get_input_headers`

Returns the input headers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |

**LMX result type:** `@struct_evkeyvalq`.

```c
EVENT2_EXPORT_SYMBOL struct evkeyvalq * evhttp_request_get_input_headers ( struct evhttp_request * req )
```

**Native result:** `struct evkeyvalq *`.

**Call shape [`evhttp_request_get_input_headers`](../net.lm2#L16771):**

```lm2
net\event\libevent\evhttp_request_get_input_headers(input_req)
```

**C implementation:** [http.c:4356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4356)

Source: [http.c:4355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4355) · [http.h:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-832) · [LMX adapter: net.lm2:16765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16765) · [http.h:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-834) · [LMX adapter: net.lm2:16765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16765)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4e94d138804d657e"></a>
## `evhttp_request_get_output_buffer`

Returns the output buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |

**LMX result type:** `@struct_evbuffer`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * evhttp_request_get_output_buffer ( struct evhttp_request * req )
```

**Native result:** `struct evbuffer *`.

**Call shape [`evhttp_request_get_output_buffer`](../net.lm2#L16751):**

```lm2
net\event\libevent\evhttp_request_get_output_buffer(input_req)
```

**C implementation:** [http.c:4374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4374)

Source: [http.c:4373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4373) · [http.h:841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-841) · [LMX adapter: net.lm2:16739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16739) · [http.h:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-843) · [LMX adapter: net.lm2:16739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16739)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ea263fd03fca2bf0"></a>
## `evhttp_request_get_output_headers`

Returns the output headers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |

**LMX result type:** `@struct_evkeyvalq`.

```c
EVENT2_EXPORT_SYMBOL struct evkeyvalq * evhttp_request_get_output_headers ( struct evhttp_request * req )
```

**Native result:** `struct evkeyvalq *`.

**Call shape [`evhttp_request_get_output_headers`](../net.lm2#L16777):**

```lm2
net\event\libevent\evhttp_request_get_output_headers(input_req)
```

**C implementation:** [http.c:4362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4362)

Source: [http.c:4361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4361) · [http.h:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-835) · [LMX adapter: net.lm2:16765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16765) · [http.h:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-837) · [LMX adapter: net.lm2:16765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16765)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f5b1db26f13cd9cc"></a>
## `evhttp_request_get_response_code`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `const: @struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_request_get_response_code ( const struct evhttp_request * req )
```

**Native result:** `int`.

**Call shape [`evhttp_request_get_response_code`](../net.lm2#L15841):**

```lm2
net\event\libevent\evhttp_request_get_response_code(input_req)
```

**C implementation:** [http.c:4344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4344)

Source: [http.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-828) · [LMX adapter: net.lm2:15836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15836)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_152274f7869665cd"></a>
## `evhttp_request_get_response_code_line`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `const: @struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_request_get_response_code_line ( const struct evhttp_request * req )
```

**Native result:** `const char *`.

**Call shape [`evhttp_request_get_response_code_line`](../net.lm2#L15816):**

```lm2
net\event\libevent\evhttp_request_get_response_code_line(input_req)
```

**C implementation:** [http.c:4350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4350)

Source: [http.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-830) · [LMX adapter: net.lm2:15811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15811)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_31fd7fe4a4d98f33"></a>
## `evhttp_request_get_uri`

Returns the request URI

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `const: @struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_request_get_uri ( const struct evhttp_request * req )
```

**Native result:** `const char *`.

**Call shape [`evhttp_request_get_uri`](../net.lm2#L15822):**

```lm2
net\event\libevent\evhttp_request_get_uri(input_req)
```

<details>
<summary>Details from the library documentation</summary>

Allows for inspection of the request URI

</details>

**C implementation:** [http.c:4286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4286)

Source: [http.c:4281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4281) · [http.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-817) · [LMX adapter: net.lm2:15811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15811) · [http.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-819) · [LMX adapter: net.lm2:15811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15811)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eb45204751b91773"></a>
## `evhttp_request_is_owned`

Returns 1 if the request is owned by the user

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_request_is_owned ( struct evhttp_request * req )
```

**Native result:** `int`.

**Call shape [`evhttp_request_is_owned`](../net.lm2#L16735):**

```lm2
net\event\libevent\evhttp_request_is_owned(input_req)
```

<a id="worked-capi_eb45204751b91773"></a>
**LMX example · `evhttp_request_is_owned`**

Record the answer from `evhttp_request_is_owned` and count true results.

```lm2
int: matches := 0, flag := net\event\libevent\evhttp_request_is_owned(req)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [http.c:4235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4235)

Source: [http.h:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-685) · [LMX adapter: net.lm2:16729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16729) · [http.h:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-687) · [LMX adapter: net.lm2:16729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16729)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eeac49bf6df4d820"></a>
## `evhttp_request_new`

Creates a new request object that needs to be filled in with the request parameters. The callback is executed when the request completed or an error occurred.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `evhttp_request_new_cb_callback` | Callback receiving completion of the HTTP request. † |
| `arg` | `@` | Application context passed to the HTTP request callback. † |

**LMX result type:** `@struct_evhttp_request`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_request * evhttp_request_new ( void ( * cb ) ( struct evhttp_request * , void * ) , void * arg )
```

**Native result:** `struct evhttp_request *`.

**Call shape [`evhttp_request_new`](../net.lm2#L11710):**

```lm2
net\event\libevent\evhttp_request_new(input_cb input_arg)
```

<details>
<summary>Details from the library documentation</summary>

Request related functions

</details>

**C implementation:** [http.c:4145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4145)

Source: [http.c:4140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4140) · [http.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-539) · [LMX adapter: net.lm2:11701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11701) · [http.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-545) · [LMX adapter: net.lm2:11701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11701)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2c53daff04bab4c5"></a>
## `evhttp_request_own`

Takes ownership of the request object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_own ( struct evhttp_request * req )
```

**Native result:** `void`.

**Call shape [`evhttp_request_own`](../net.lm2#L16798):**

```lm2
net\event\libevent\evhttp_request_own(input_req)
```

<details>
<summary>Details from the library documentation</summary>

Can be used in a request callback to keep onto the request until
evhttp_request_free() is explicitly called by the user.

</details>

**C implementation:** [http.c:4229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4229)

Source: [http.h:677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-677) · [LMX adapter: net.lm2:16781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16781) · [http.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-683) · [LMX adapter: net.lm2:16781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16781)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0664615b530cd24e"></a>
## `evhttp_request_set_chunked_cb`

Enable delivery of chunks to requestor.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |
| `cb` | `evhttp_request_set_chunked_cb_cb_callback` | will be called after every read of data with the same argument as the completion callback. Will never be called on an empty response. May drain the input buffer; it will be drained automatically on return. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_set_chunked_cb ( struct evhttp_request * , void ( * cb ) ( struct evhttp_request * , void * ) )
```

**Native result:** `void`.

**Call shape [`evhttp_request_set_chunked_cb`](../net.lm2#L14871):**

```lm2
net\event\libevent\evhttp_request_set_chunked_cb(input_arg1 input_cb)
```

**C implementation:** [http.c:4253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4253)

Source: [http.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-548) · [LMX adapter: net.lm2:14862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14862) · [http.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-556) · [LMX adapter: net.lm2:14862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14862) · [http.c:4253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4253)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ec08f0282f0c5a54"></a>
## `evhttp_request_set_error_cb`

Set a callback for errors

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |
| `arg2` | `evhttp_request_set_error_cb_arg2_callback` | Callback receiving the HTTP request failure reason. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_set_error_cb ( struct evhttp_request * , void ( * ) ( enum evhttp_request_error , void * ) )
```

**Native result:** `void`.

**Call shape [`evhttp_request_set_error_cb`](../net.lm2#L14883):**

```lm2
net\event\libevent\evhttp_request_set_error_cb(input_arg1 input_arg2)
```

<details>
<summary>Details from the library documentation</summary>

see: evhttp_request_error for error types.

On error, both the error callback and the regular callback will be called,
error callback is called before the regular callback.

</details>

**C implementation:** [http.c:4267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4267)

Source: [http.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-600) · [LMX adapter: net.lm2:14876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14876) · [http.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-608) · [LMX adapter: net.lm2:14876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14876) · [http.c:4267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4267)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_dde82ef222567dd0"></a>
## `evhttp_request_set_header_cb`

Register callback for additional parsing of request headers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |
| `cb` | `evhttp_request_set_header_cb_cb_callback` | will be called after receiving and parsing the full header. It allows analyzing the header and possibly closing the connection by returning a value < 0. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_set_header_cb ( struct evhttp_request * , int ( * cb ) ( struct evhttp_request * , void * ) )
```

**Native result:** `void`.

**Call shape [`evhttp_request_set_header_cb`](../net.lm2#L14896):**

```lm2
net\event\libevent\evhttp_request_set_header_cb(input_arg1 input_cb)
```

**C implementation:** [http.c:4260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4260)

Source: [http.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-559) · [LMX adapter: net.lm2:14888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14888) · [http.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-566) · [LMX adapter: net.lm2:14888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14888) · [http.c:4260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4260)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_01f61cd6724b1a3a"></a>
## `evhttp_request_set_on_complete_cb`

Set a callback to be called on request completion of evhttp_send_* function.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | a request object |
| `cb` | `evhttp_request_set_on_complete_cb_cb_callback` | callback function that will be called on request completion |
| `cb_arg` | `@` | an additional context argument for the callback |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_set_on_complete_cb ( struct evhttp_request * req , void ( * cb ) ( struct evhttp_request * , void * ) , void * cb_arg )
```

**Native result:** `void`.

**Call shape [`evhttp_request_set_on_complete_cb`](../net.lm2#L14911):**

```lm2
net\event\libevent\evhttp_request_set_on_complete_cb(input_req input_cb input_cb_arg)
```

<details>
<summary>Details from the library documentation</summary>

The callback function will be called on the completion of the request after
the output data has been written and before the evhttp_request object
is destroyed. This can be useful for tracking resources associated with a
request (ex: timing metrics).

</details>

**C implementation:** [http.c:4274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4274)

Source: [http.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-611) · [LMX adapter: net.lm2:14901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14901) · [http.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-624) · [LMX adapter: net.lm2:14901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14901)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f7ca4e19496bb2a3"></a>
## `evhttp_send_error`

Send an HTML error message to the client.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | a request object |
| `error` | `int` | the HTTP error code |
| `reason` | `const: @char` | a brief explanation of the error.  If this is NULL, we'll just use the standard meaning of the error code. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_error ( struct evhttp_request * req , int error , const char * reason )
```

**Native result:** `void`.

**Call shape [`evhttp_send_error`](../net.lm2#L14939):**

```lm2
net\event\libevent\evhttp_send_error(input_req input_error input_reason)
```

<details>
<summary>Details from the library documentation</summary>

Returns an error page.

</details>

**C implementation:** [http.c:2967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2967)

Source: [http.c:2962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-2962) · [http.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-392) · [LMX adapter: net.lm2:14929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14929) · [http.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-401) · [LMX adapter: net.lm2:14929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14929)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ce9357ef813eeca1"></a>
## `evhttp_send_reply`

Send an HTML reply to the client.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | a request object |
| `code` | `int` | the HTTP response code to send |
| `reason` | `const: @char` | a brief message to send with the response code |
| `databuf` | `@struct_evbuffer` | the body of the response |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply ( struct evhttp_request * req , int code , const char * reason , struct evbuffer * databuf )
```

**Native result:** `void`.

**Call shape [`evhttp_send_reply`](../net.lm2#L14955):**

```lm2
net\event\libevent\evhttp_send_reply(input_req input_code input_reason input_databuf)
```

<details>
<summary>Details from the library documentation</summary>

The body of the reply consists of the data in databuf.  After calling
evhttp_send_reply() databuf will be empty, but the buffer is still
owned by the caller and needs to be deallocated by the caller if
necessary.

</details>

**C implementation:** [http.c:3024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3024)

Source: [http.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-404) · [LMX adapter: net.lm2:14944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14944) · [http.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-418) · [LMX adapter: net.lm2:14944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14944)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6b835b94b91ad8ca"></a>
## `evhttp_send_reply_chunk`

Send another data chunk as part of an ongoing chunked reply.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | a request object |
| `databuf` | `@struct_evbuffer` | the data chunk to send as part of the reply. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply_chunk ( struct evhttp_request * req , struct evbuffer * databuf )
```

**Native result:** `void`.

**Call shape [`evhttp_send_reply_chunk`](../net.lm2#L14967):**

```lm2
net\event\libevent\evhttp_send_reply_chunk(input_req input_databuf)
```

<details>
<summary>Details from the library documentation</summary>

The reply chunk consists of the data in databuf.  After calling
evhttp_send_reply_chunk() databuf will be empty, but the buffer is
still owned by the caller and needs to be deallocated by the caller
if necessary.

</details>

**C implementation:** [http.c:3087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3087)

Source: [http.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-441) · [LMX adapter: net.lm2:14960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14960) · [http.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-453) · [LMX adapter: net.lm2:14960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14960)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d9e629ddcc3bd2c2"></a>
## `evhttp_send_reply_chunk_with_cb`

Send another data chunk as part of an ongoing chunked reply.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_evhttp_request` | HTTP request or response exchange handled by libevent. † |
| `arg2` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `cb` | `evhttp_send_reply_chunk_with_cb_cb_callback` | callback funcion |
| `arg` | `@` | Application context passed when the queued HTTP reply chunk has been sent. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply_chunk_with_cb ( struct evhttp_request * , struct evbuffer * , void ( * cb ) ( struct evhttp_connection * , void * ) , void * arg )
```

**Native result:** `void`.

**Call shape [`evhttp_send_reply_chunk_with_cb`](../net.lm2#L14983):**

```lm2
net\event\libevent\evhttp_send_reply_chunk_with_cb(input_arg1 input_arg2 input_cb input_arg)
```

<details>
<summary>Details from the library documentation</summary>

The reply chunk consists of the data in databuf.  After calling
evhttp_send_reply_chunk() databuf will be empty, but the buffer is
still owned by the caller and needs to be deallocated by the caller
if necessary.

</details>

**C implementation:** [http.c:3060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3060)

Source: [http.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-456) · [LMX adapter: net.lm2:14972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14972) · [http.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-470) · [LMX adapter: net.lm2:14972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14972) · [http.c:3060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3060)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cc453a7502d3306f"></a>
## `evhttp_send_reply_end`

Complete a chunked reply, freeing the request as appropriate.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | a request object |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply_end ( struct evhttp_request * req )
```

**Native result:** `void`.

**Call shape [`evhttp_send_reply_end`](../net.lm2#L16804):**

```lm2
net\event\libevent\evhttp_send_reply_end(input_req)
```

**C implementation:** [http.c:3092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3092)

Source: [http.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-473) · [LMX adapter: net.lm2:16781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16781) · [http.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-479) · [LMX adapter: net.lm2:16781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16781)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0b514b3eebfc27a8"></a>
## `evhttp_send_reply_start`

Initiate a reply that uses Transfer-Encoding chunked.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evhttp_request` | a request object |
| `code` | `int` | the HTTP response code to send |
| `reason` | `const: @char` | a brief message to send with the response code |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply_start ( struct evhttp_request * req , int code , const char * reason )
```

**Native result:** `void`.

**Call shape [`evhttp_send_reply_start`](../net.lm2#L14925):**

```lm2
net\event\libevent\evhttp_send_reply_start(input_req input_code input_reason)
```

<details>
<summary>Details from the library documentation</summary>

This allows the caller to stream the reply back to the client and is
useful when either not all of the reply data is immediately available
or when sending very large replies.

The caller needs to supply data chunks with evhttp_send_reply_chunk()
and complete the reply by calling evhttp_send_reply_end().

</details>

**C implementation:** [http.c:3033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3033)

Source: [http.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-423) · [LMX adapter: net.lm2:14916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14916) · [http.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-438) · [LMX adapter: net.lm2:14916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14916)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e82a6e52f1b029bd"></a>
## `evhttp_set_allowed_methods`

Sets the what HTTP methods are supported in requests accepted by this server, and passed to user callbacks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | the http server on which to set the methods |
| `methods` | `ev_uint16_t` | bit mask constructed from evhttp_cmd_type values |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_allowed_methods ( struct evhttp * http , ev_uint16_t methods )
```

**Native result:** `void`.

**Call shape [`evhttp_set_allowed_methods`](../net.lm2#L14723):**

```lm2
net\event\libevent\evhttp_set_allowed_methods(input_http input_methods)
```

<details>
<summary>Details from the library documentation</summary>

If not supported they will generate a "405 Method not allowed" response.

By default this includes the following methods: GET, POST, HEAD, PUT, DELETE

</details>

**C implementation:** [http.c:4070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4070)

Source: [http.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-237) · [LMX adapter: net.lm2:14716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14716) · [http.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-249) · [LMX adapter: net.lm2:14716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14716)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a859ef4368d5f671"></a>
## `evhttp_set_bevcb`

Set a callback used to create new bufferevents for connections to a given evhttp object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | the evhttp server object for which to set the callback |
| `cb` | `evhttp_set_bevcb_cb_callback` | the callback to invoke for incoming connections |
| `arg` | `@` | an context argument for the callback |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_bevcb ( struct evhttp * http , struct bufferevent * ( * cb ) ( struct event_base * , void * ) , void * arg )
```

**Native result:** `void`.

**Call shape [`evhttp_set_bevcb`](../net.lm2#L14738):**

```lm2
net\event\libevent\evhttp_set_bevcb(input_http input_cb input_arg)
```

<details>
<summary>Details from the library documentation</summary>

You can use this to override the default bufferevent type -- for example,
to make this evhttp object use SSL bufferevents rather than unencrypted
ones.

New bufferevents must be allocated with no fd set on them.

</details>

**C implementation:** [http.c:4133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4133)

Source: [http.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-283) · [LMX adapter: net.lm2:14728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14728) · [http.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-298) · [LMX adapter: net.lm2:14728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14728)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_97eb7b36643214ec"></a>
## `evhttp_set_cb`

Set a callback for a specified URI

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | the http sever on which to set the callback |
| `path` | `const: @char` | the path for which to invoke the callback |
| `cb` | `evhttp_set_cb_cb_callback` | the callback function that gets invoked on requesting path |
| `cb_arg` | `@` | an additional context argument for the callback |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_set_cb ( struct evhttp * http , const char * path , void ( * cb ) ( struct evhttp_request * , void * ) , void * cb_arg )
```

**Result:** 0 on success, -1 if the callback existed already, -2 on failure

**Call shape [`evhttp_set_cb`](../net.lm2#L14671):**

```lm2
net\event\libevent\evhttp_set_cb(input_http input_path input_cb input_cb_arg)
```

**C implementation:** [http.c:4076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4076)

Source: [http.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-251) · [LMX adapter: net.lm2:14657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14657) · [http.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-261) · [LMX adapter: net.lm2:14657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14657)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2d1f2062c011cdc9"></a>
## `evhttp_set_default_content_type`

Set the value to use for the Content-Type header when none was provided. If the content type string is NULL, the Content-Type header will not be automatically added.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | the http server on which to set the default content type |
| `content_type` | `const: @char` | the value for the Content-Type header |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_default_content_type ( struct evhttp * http , const char * content_type )
```

**Native result:** `void`.

**Call shape [`evhttp_set_default_content_type`](../net.lm2#L14621):**

```lm2
net\event\libevent\evhttp_set_default_content_type(input_http input_content_type)
```

**C implementation:** [http.c:4064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4064)

Source: [http.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-225) · [LMX adapter: net.lm2:14613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14613) · [http.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-234) · [LMX adapter: net.lm2:14613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14613)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5bee38a79ea80d33"></a>
## `evhttp_set_flags`

Set connection flags for HTTP server.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | HTTP server instance managed by libevent. † |
| `flags` | `int` | HTTP server/connection/URI mode flags defined for the selected API operation. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_set_flags ( struct evhttp * http , int flags )
```

**Result:** 0 on success, otherwise non zero (for example if flag doesn't
supported).

**Call shape [`evhttp_set_flags`](../net.lm2#L14793):**

```lm2
net\event\libevent\evhttp_set_flags(input_http input_flags)
```

<details>
<summary>Details from the library documentation</summary>

see: EVHTTP_SERVER_*

</details>

**C implementation:** [http.c:4031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4031)

Source: [http.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-380) · [LMX adapter: net.lm2:14784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14784) · [http.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-388) · [LMX adapter: net.lm2:14784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14784)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e09ff1a1d859d314"></a>
## `evhttp_set_gencb`

Set a callback for all requests that are not caught by specific callbacks

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | the evhttp server object for which to set the callback |
| `cb` | `evhttp_set_gencb_cb_callback` | the callback to invoke for any unmatched requests |
| `arg` | `@` | an context argument for the callback |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_gencb ( struct evhttp * http , void ( * cb ) ( struct evhttp_request * , void * ) , void * arg )
```

**Native result:** `void`.

**Call shape [`evhttp_set_gencb`](../net.lm2#L14752):**

```lm2
net\event\libevent\evhttp_set_gencb(input_http input_cb input_arg)
```

<details>
<summary>Details from the library documentation</summary>

Invokes the specified callback for all requests that do not match any of
the previously specified request paths.  This is catchall for requests not
specifically configured with evhttp_set_cb().

</details>

**C implementation:** [http.c:4125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4125)

Source: [http.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-268) · [LMX adapter: net.lm2:14743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14743) · [http.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-280) · [LMX adapter: net.lm2:14743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14743)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e0a60e7e1a88893c"></a>
## `evhttp_set_max_body_size`

XXX Document.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | HTTP server instance managed by libevent. † |
| `max_body_size` | `ev_ssize_t` | Maximum accepted HTTP message-body size in bytes. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_max_body_size ( struct evhttp * http , ev_ssize_t max_body_size )
```

**Native result:** `void`.

**Call shape [`evhttp_set_max_body_size`](../net.lm2#L14700):**

```lm2
net\event\libevent\evhttp_set_max_body_size(input_http input_max_body_size)
```

<a id="worked-capi_e0a60e7e1a88893c"></a>
**LMX example · `evhttp_set_max_body_size`**

Call `evhttp_set_max_body_size` only after a settings change.

```lm2
if: settingsChanged
    net\event\libevent\evhttp_set_max_body_size(http max_body_size)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**C implementation:** [http.c:4055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4055)

Source: [http.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-221) · [LMX adapter: net.lm2:14693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14693) · [http.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-223) · [LMX adapter: net.lm2:14693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14693)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0bd1651f57b30cb7"></a>
## `evhttp_set_max_headers_size`

XXX Document.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | HTTP server instance managed by libevent. † |
| `max_headers_size` | `ev_ssize_t` | Maximum accepted HTTP header-block size in bytes. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_max_headers_size ( struct evhttp * http , ev_ssize_t max_headers_size )
```

**Native result:** `void`.

**Call shape [`evhttp_set_max_headers_size`](../net.lm2#L14711):**

```lm2
net\event\libevent\evhttp_set_max_headers_size(input_http input_max_headers_size)
```

<a id="worked-capi_0bd1651f57b30cb7"></a>
**LMX example · `evhttp_set_max_headers_size`**

Call `evhttp_set_max_headers_size` only after a settings change.

```lm2
if: settingsChanged
    net\event\libevent\evhttp_set_max_headers_size(http max_headers_size)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**C implementation:** [http.c:4046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4046)

Source: [http.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-218) · [LMX adapter: net.lm2:14704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14704) · [http.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-220) · [LMX adapter: net.lm2:14704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14704)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_65418e68c6f93782"></a>
## `evhttp_set_timeout`

Set the timeout for an HTTP request.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | an evhttp object |
| `timeout_in_secs` | `int` | the timeout, in seconds |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_timeout ( struct evhttp * http , int timeout_in_secs )
```

**Native result:** `void`.

**Call shape [`evhttp_set_timeout`](../net.lm2#L14804):**

```lm2
net\event\libevent\evhttp_set_timeout(input_http input_timeout_in_secs)
```

**C implementation:** [http.c:4009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4009)

Source: [http.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-359) · [LMX adapter: net.lm2:14797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14797) · [http.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-366) · [LMX adapter: net.lm2:14797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14797)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_41f9e215b852c997"></a>
## `evhttp_set_timeout_tv`

Set the timeout for an HTTP request.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `http` | `@struct_evhttp` | an evhttp object |
| `tv` | `const: @struct_timeval` | the timeout, or NULL |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_timeout_tv ( struct evhttp * http , const struct timeval * tv )
```

**Native result:** `void`.

**Call shape [`evhttp_set_timeout_tv`](../net.lm2#L14816):**

```lm2
net\event\libevent\evhttp_set_timeout_tv(input_http input_tv)
```

**C implementation:** [http.c:4022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4022)

Source: [http.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-368) · [LMX adapter: net.lm2:14809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14809) · [http.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-375) · [LMX adapter: net.lm2:14809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14809)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a77bb545a0e13832"></a>
## `evhttp_start`

Start an HTTP server on the specified address and port

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `const: @char` | the address to which the HTTP server should be bound |
| `port` | `ev_uint16_t` | the port number on which the HTTP server should listen |

**LMX result type:** `@struct_evhttp`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp * evhttp_start ( const char * address , ev_uint16_t port )
```

**Result:** a pointer to a newly initialized evhttp server structure
or NULL on error

**Call shape [`evhttp_start`](../net.lm2#L11543):**

```lm2
net\event\libevent\evhttp_start(input_address input_port)
```

<details>
<summary>Details from the library documentation</summary>

Start a web server on the specified address and port.

deprecated: It does not allow an event base to be specified

</details>

**C implementation:** [http.c:3877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3877)

Source: [http.c:3872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3872) · [http_compat.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp_compat.h&lang=en#line-52) · [LMX adapter: net.lm2:11534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11534) · [http_compat.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp_compat.h&lang=en#line-63) · [LMX adapter: net.lm2:11534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11534)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d5b4aa672cefdbaa"></a>
## `evhttp_uri_free`

Free all memory allocated for a parsed uri. Only use this for URIs generated by evhttp_uri_parse.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | container with parsed data |

```c
EVENT2_EXPORT_SYMBOL void evhttp_uri_free ( struct evhttp_uri * uri )
```

**Native result:** `void`.

**Call shape [`evhttp_uri_free`](../net.lm2#L16814):**

```lm2
net\event\libevent\evhttp_uri_free(input_uri)
```

<details>
<summary>Details from the library documentation</summary>

see: evhttp_uri_parse()

</details>

**C implementation:** [http.c:5093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5093)

Source: [http.h:1162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1162) · [LMX adapter: net.lm2:16809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16809) · [http.h:1170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1170) · [LMX adapter: net.lm2:16809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16809)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2945dc244802ed8d"></a>
## `evhttp_uri_get_fragment`

Return the fragment part of an evhttp_uri (excluding the leading "#"), or NULL if it has no fragment set

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `const: @struct_evhttp_uri` | Parsed URI with its component fields. † |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_fragment ( const struct evhttp_uri * uri )
```

**Native result:** `const char *`.

**Call shape [`evhttp_uri_get_fragment`](../net.lm2#L15862):**

```lm2
net\event\libevent\evhttp_uri_get_fragment(input_uri)
```

**C implementation:** [http.c:5206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5206)

Source: [http.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1070) · [LMX adapter: net.lm2:15856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15856) · [http.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1073) · [LMX adapter: net.lm2:15856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15856)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6dbd4c370c500b40"></a>
## `evhttp_uri_get_host`

Return the host part of an evhttp_uri, or NULL if it has no host set. The host may either be a regular hostname (conforming to the RFC 3986 "regname" production), or an IPv4 address, or the empty string, or a bracketed IPv6 address, or a bracketed 'IP-Future' address.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `const: @struct_evhttp_uri` | Parsed URI with its component fields. † |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_host ( const struct evhttp_uri * uri )
```

**Native result:** `const char *`.

**Call shape [`evhttp_uri_get_host`](../net.lm2#L15870):**

```lm2
net\event\libevent\evhttp_uri_get_host(input_uri)
```

<details>
<summary>Details from the library documentation</summary>

Note that having a NULL host means that the URI has no authority
section, but having an empty-string host means that the URI has an
authority section with no host part.  For example,
"mailto:user@example.com" has a host of NULL, but "file:///etc/motd"
has a host of "".

</details>

**C implementation:** [http.c:5186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5186)

Source: [http.h:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1046) · [LMX adapter: net.lm2:15856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15856) · [http.h:1059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1059) · [LMX adapter: net.lm2:15856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15856)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8c22f772b9cd6324"></a>
## `evhttp_uri_get_path`

Return the path part of an evhttp_uri, or NULL if it has no path set

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `const: @struct_evhttp_uri` | Parsed URI with its component fields. † |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_path ( const struct evhttp_uri * uri )
```

**Native result:** `const char *`.

**Call shape [`evhttp_uri_get_path`](../net.lm2#L15876):**

```lm2
net\event\libevent\evhttp_uri_get_path(input_uri)
```

**C implementation:** [http.c:5196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5196)

Source: [http.h:1063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1063) · [LMX adapter: net.lm2:15856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15856) · [http.h:1065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1065) · [LMX adapter: net.lm2:15856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15856)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_584bc9543b27f114"></a>
## `evhttp_uri_get_port`

Return the port part of an evhttp_uri, or -1 if there is no port set.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `const: @struct_evhttp_uri` | Parsed URI with its component fields. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_get_port ( const struct evhttp_uri * uri )
```

**Native result:** `int`.

**Call shape [`evhttp_uri_get_port`](../net.lm2#L15905):**

```lm2
net\event\libevent\evhttp_uri_get_port(input_uri)
```

**C implementation:** [http.c:5191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5191)

Source: [http.h:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1060) · [LMX adapter: net.lm2:15899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15899) · [http.h:1062](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1062) · [LMX adapter: net.lm2:15899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15899)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b9de77590c65db88"></a>
## `evhttp_uri_get_query`

Return the query part of an evhttp_uri (excluding the leading "?"), or NULL if it has no query set

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `const: @struct_evhttp_uri` | Parsed URI with its component fields. † |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_query ( const struct evhttp_uri * uri )
```

**Native result:** `const char *`.

**Call shape [`evhttp_uri_get_query`](../net.lm2#L15882):**

```lm2
net\event\libevent\evhttp_uri_get_query(input_uri)
```

**C implementation:** [http.c:5201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5201)

Source: [http.h:1066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1066) · [LMX adapter: net.lm2:15856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15856) · [http.h:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1069) · [LMX adapter: net.lm2:15856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15856)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_275ad9585942f592"></a>
## `evhttp_uri_get_scheme`

Return the scheme of an evhttp_uri, or NULL if there is no scheme has been set and the evhttp_uri contains a Relative-Ref.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `const: @struct_evhttp_uri` | Parsed URI with its component fields. † |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_scheme ( const struct evhttp_uri * uri )
```

**Native result:** `const char *`.

**Call shape [`evhttp_uri_get_scheme`](../net.lm2#L15889):**

```lm2
net\event\libevent\evhttp_uri_get_scheme(input_uri)
```

**C implementation:** [http.c:5176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5176)

Source: [http.h:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1036) · [LMX adapter: net.lm2:15856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15856) · [http.h:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1039) · [LMX adapter: net.lm2:15856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15856)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6b7d430b789b8bb9"></a>
## `evhttp_uri_get_userinfo`

Return the userinfo part of an evhttp_uri, or NULL if it has no userinfo set.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `const: @struct_evhttp_uri` | Parsed URI with its component fields. † |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_userinfo ( const struct evhttp_uri * uri )
```

**Native result:** `const char *`.

**Call shape [`evhttp_uri_get_userinfo`](../net.lm2#L15895):**

```lm2
net\event\libevent\evhttp_uri_get_userinfo(input_uri)
```

**C implementation:** [http.c:5181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5181)

Source: [http.h:1040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1040) · [LMX adapter: net.lm2:15856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15856) · [http.h:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1045) · [LMX adapter: net.lm2:15856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15856)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_11e6c46eaa259ebc"></a>
## `evhttp_uri_join`

Join together the uri parts from parsed data to form a URI-Reference.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | container with parsed data |
| `buf` | `@char` | destination buffer |
| `limit` | `size_t` | destination buffer size |

**LMX result type:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evhttp_uri_join ( struct evhttp_uri * uri , char * buf , size_t limit )
```

**Result:** an joined uri as string or NULL on error

**Call shape [`evhttp_uri_join`](../net.lm2#L15092):**

```lm2
net\event\libevent\evhttp_uri_join(input_uri input_buf input_limit)
```

<details>
<summary>Details from the library documentation</summary>

Note that no escaping of reserved characters is done on the members
of the evhttp_uri, so the generated string might not be a valid URI
unless the members of evhttp_uri are themselves valid.

see: evhttp_uri_parse()

</details>

**C implementation:** [http.c:5112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5112)

Source: [http.h:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1172) · [LMX adapter: net.lm2:15081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15081) · [http.h:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1186) · [LMX adapter: net.lm2:15081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15081)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c3055195b88196ac"></a>
## `evhttp_uri_new`

Return a new empty evhttp_uri with no fields set.

### Arguments

No arguments.

**LMX result type:** `@struct_evhttp_uri`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_uri * evhttp_uri_new ( void )
```

**Native result:** `struct evhttp_uri *`.

**Call shape [`evhttp_uri_new`](../net.lm2#L15577):**

```lm2
net\event\libevent\evhttp_uri_new()
```

**C implementation:** [http.c:4656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4656)

Source: [http.h:1023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1023) · [LMX adapter: net.lm2:15571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15571) · [http.h:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1027) · [LMX adapter: net.lm2:15571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15571)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9194d51498631c40"></a>
## `evhttp_uri_parse`

Alias for evhttp_uri_parse_with_flags(source_uri, 0)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `source_uri` | `const: @char` | URI text to parse into components. † |

**LMX result type:** `@struct_evhttp_uri`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_uri * evhttp_uri_parse ( const char * source_uri )
```

**Native result:** `struct evhttp_uri *`.

**Call shape [`evhttp_uri_parse`](../net.lm2#L10381):**

```lm2
net\event\libevent\evhttp_uri_parse(input_source_uri)
```

**C implementation:** [http.c:4929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4929)

Source: [http.h:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1158) · [LMX adapter: net.lm2:10375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10375) · [http.h:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1160) · [LMX adapter: net.lm2:10375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10375)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3e8b8c34c2a5ef50"></a>
## `evhttp_uri_parse_with_flags`

Helper function to parse a URI-Reference as specified by RFC3986.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `source_uri` | `const: @char` | the request URI |
| `flags` | `uint` | Zero or more EVHTTP_URI_* flags to affect the behavior of the parser. |

**LMX result type:** `@struct_evhttp_uri`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_uri * evhttp_uri_parse_with_flags ( const char * source_uri , unsigned flags )
```

**Result:** uri container to hold parsed data, or NULL if there is error

**Call shape [`evhttp_uri_parse_with_flags`](../net.lm2#L11682):**

```lm2
net\event\libevent\evhttp_uri_parse_with_flags(input_source_uri input_flags)
```

<details>
<summary>Details from the library documentation</summary>

This function matches the URI-Reference production from RFC3986,
which includes both URIs like

scheme://[[userinfo]@]foo.com[:port]]/[path][?query][#fragment]

and relative-refs like

[path][?query][#fragment]

Any optional elements portions not present in the original URI are
left set to NULL in the resulting evhttp_uri.  If no port is
specified, the port is set to -1.

Note that no decoding is performed on percent-escaped characters in
the string; if you want to parse them, use evhttp_uridecode or
evhttp_parse_query_str as appropriate.

Note also that most URI schemes will have additional constraints that
this function does not know about, and cannot check.  For example,
mailto://www.example.com/cgi-bin/fortune.pl is not a reasonable
mailto url, http://www.example.com:99999/ is not a reasonable HTTP
URL, and ftp:username@example.com is not a reasonable FTP URL.
Nevertheless, all of these URLs conform to RFC3986, and this function
accepts all of them as valid.

see: evhttp_uri_free()

</details>

**C implementation:** [http.c:4935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4935)

Source: [http.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1106) · [LMX adapter: net.lm2:11673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11673) · [http.h:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1141) · [LMX adapter: net.lm2:11673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11673)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_95e8edce9deafbc9"></a>
## `evhttp_uri_set_flags`

Changes the flags set on a given URI. See EVHTTP_URI_* for a list of flags.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Parsed URI with its component fields. † |
| `flags` | `uint` | HTTP server/connection/URI mode flags defined for the selected API operation. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_uri_set_flags ( struct evhttp_uri * uri , unsigned flags )
```

**Native result:** `void`.

**Call shape [`evhttp_uri_set_flags`](../net.lm2#L15104):**

```lm2
net\event\libevent\evhttp_uri_set_flags(input_uri input_flags)
```

**C implementation:** [http.c:4665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-4665)

Source: [http.h:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1029) · [LMX adapter: net.lm2:15097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15097) · [http.h:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1034) · [LMX adapter: net.lm2:15097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15097)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c8592880e75d0027"></a>
## `evhttp_uri_set_fragment`

Set the fragment of an evhttp_uri, or clear the fragment if fragment==NULL. The fragment should not include a leading "#". Returns 0 on success, -1 if fragment is not well-formed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Parsed URI with its component fields. † |
| `fragment` | `const: @char` | Fragment component to store in the URI. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_fragment ( struct evhttp_uri * uri , const char * fragment )
```

**Native result:** `int`.

**Call shape [`evhttp_uri_set_fragment`](../net.lm2#L14997):**

```lm2
net\event\libevent\evhttp_uri_set_fragment(input_uri input_fragment)
```

**C implementation:** [http.c:5286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5286)

Source: [http.h:1100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1100) · [LMX adapter: net.lm2:14988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14988) · [http.h:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1104) · [LMX adapter: net.lm2:14988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-14988)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_32a14deeb59b959d"></a>
## `evhttp_uri_set_host`

Set the host of an evhttp_uri, or clear the host if host==NULL. Returns 0 on success, -1 if host is not well-formed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Parsed URI with its component fields. † |
| `host` | `const: @char` | Host name or network address of the peer. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_host ( struct evhttp_uri * uri , const char * host )
```

**Native result:** `int`.

**Call shape [`evhttp_uri_set_host`](../net.lm2#L15010):**

```lm2
net\event\libevent\evhttp_uri_set_host(input_uri input_host)
```

**C implementation:** [http.c:5242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5242)

Source: [http.h:1083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1083) · [LMX adapter: net.lm2:15001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15001) · [http.h:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1086) · [LMX adapter: net.lm2:15001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15001)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_63284acaba0f8d5d"></a>
## `evhttp_uri_set_path`

Set the path of an evhttp_uri, or clear the path if path==NULL. Returns 0 on success, -1 if path is not well-formed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Parsed URI with its component fields. † |
| `path` | `const: @char` | Path component of the HTTP URI. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_path ( struct evhttp_uri * uri , const char * path )
```

**Native result:** `int`.

**Call shape [`evhttp_uri_set_path`](../net.lm2#L15023):**

```lm2
net\event\libevent\evhttp_uri_set_path(input_uri input_path)
```

**C implementation:** [http.c:5269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5269)

Source: [http.h:1091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1091) · [LMX adapter: net.lm2:15014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15014) · [http.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1094) · [LMX adapter: net.lm2:15014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15014)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0db2fd4182333b1e"></a>
## `evhttp_uri_set_port`

Set the port of an evhttp_uri, or clear the port if port==-1. Returns 0 on success, -1 if port is not well-formed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Parsed URI with its component fields. † |
| `port` | `int` | Network port number for the endpoint. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_port ( struct evhttp_uri * uri , int port )
```

**Native result:** `int`.

**Call shape [`evhttp_uri_set_port`](../net.lm2#L15076):**

```lm2
net\event\libevent\evhttp_uri_set_port(input_uri input_port)
```

**C implementation:** [http.c:5258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5258)

Source: [http.h:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1087) · [LMX adapter: net.lm2:15067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15067) · [http.h:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1090) · [LMX adapter: net.lm2:15067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15067)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_fe2099d9698240ab"></a>
## `evhttp_uri_set_query`

Set the query of an evhttp_uri, or clear the query if query==NULL. The query should not include a leading "?". Returns 0 on success, -1 if query is not well-formed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Parsed URI with its component fields. † |
| `query` | `const: @char` | Query component to store in the URI, without the separating question mark. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_query ( struct evhttp_uri * uri , const char * query )
```

**Native result:** `int`.

**Call shape [`evhttp_uri_set_query`](../net.lm2#L15036):**

```lm2
net\event\libevent\evhttp_uri_set_query(input_uri input_query)
```

**C implementation:** [http.c:5278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5278)

Source: [http.h:1095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1095) · [LMX adapter: net.lm2:15027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15027) · [http.h:1099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1099) · [LMX adapter: net.lm2:15027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15027)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_913eed7aff7d782a"></a>
## `evhttp_uri_set_scheme`

Set the scheme of an evhttp_uri, or clear the scheme if scheme==NULL. Returns 0 on success, -1 if scheme is not well-formed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Parsed URI with its component fields. † |
| `scheme` | `const: @char` | URI scheme name, such as http or https. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_scheme ( struct evhttp_uri * uri , const char * scheme )
```

**Native result:** `int`.

**Call shape [`evhttp_uri_set_scheme`](../net.lm2#L15049):**

```lm2
net\event\libevent\evhttp_uri_set_scheme(input_uri input_scheme)
```

**C implementation:** [http.c:5225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5225)

Source: [http.h:1075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1075) · [LMX adapter: net.lm2:15040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15040) · [http.h:1078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1078) · [LMX adapter: net.lm2:15040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15040)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_55ef37ee5d4da2b6"></a>
## `evhttp_uri_set_userinfo`

Set the userinfo of an evhttp_uri, or clear the userinfo if userinfo==NULL. Returns 0 on success, -1 if userinfo is not well-formed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Parsed URI with its component fields. † |
| `userinfo` | `const: @char` | User-information component of the URI authority. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_userinfo ( struct evhttp_uri * uri , const char * userinfo )
```

**Native result:** `int`.

**Call shape [`evhttp_uri_set_userinfo`](../net.lm2#L15062):**

```lm2
net\event\libevent\evhttp_uri_set_userinfo(input_uri input_userinfo)
```

**C implementation:** [http.c:5234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-5234)

Source: [http.h:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1079) · [LMX adapter: net.lm2:15053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15053) · [http.h:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-1082) · [LMX adapter: net.lm2:15053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15053)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d3fad805c50bd30e"></a>
## `evhttp_uridecode`

Helper function to decode a URI-escaped string or HTTP parameter.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri` | `const: @char` | a URI-encode encoded URI |
| `decode_plus` | `int` | determines whether we convert '+' to space. |
| `size_out` | `@size_t` | if size_out is not NULL, *size_out is set to the size of the returned string |

**LMX result type:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evhttp_uridecode ( const char * uri , int decode_plus , size_t * size_out )
```

**Result:** a newly allocated unencoded URI or NULL on failure

**Call shape [`evhttp_uridecode`](../net.lm2#L11600):**

```lm2
net\event\libevent\evhttp_uridecode(input_uri input_decode_plus input_size_out)
```

<details>
<summary>Details from the library documentation</summary>

If 'decode_plus' is 1, then we decode the string as an HTTP parameter
value, and convert all plus ('+') characters to spaces.  If
'decode_plus' is 0, we leave all plus characters unchanged.

The returned string must be freed by the caller.

</details>

**C implementation:** [http.c:3388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3388)

Source: [http.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-948) · [LMX adapter: net.lm2:11589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11589) · [http.h:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-964) · [LMX adapter: net.lm2:11589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11589)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_552fcee1a0970684"></a>
## `evhttp_uriencode`

As evhttp_encode_uri, but if 'size' is nonnegative, treat the string as being 'size' bytes long. This allows you to encode strings that may contain 0-valued bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | an unencoded string |
| `size` | `ev_ssize_t` | the length of the string to encode, or -1 if the string is NUL-terminated |
| `space_to_plus` | `int` | if true, space characters in 'str' are encoded as +, not %20. |

**LMX result type:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evhttp_uriencode ( const char * str , ev_ssize_t size , int space_to_plus )
```

**Result:** a newly allocate URI-encoded string, or NULL on failure.

**Call shape [`evhttp_uriencode`](../net.lm2#L11529):**

```lm2
net\event\libevent\evhttp_uriencode(input_str input_size input_space_to_plus)
```

<details>
<summary>Details from the library documentation</summary>

The returned string must be freed by the caller.

Helper functions to encode/decode a string for inclusion in a URI.
The returned string must be freed by the caller.

</details>

**C implementation:** [http.c:3276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3276)

Source: [http.c:3271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=en#line-3271) · [http.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-914) · [LMX adapter: net.lm2:11517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11517) · [http.h:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=en#line-929) · [LMX adapter: net.lm2:11517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11517)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9d054cbf265d8a77"></a>
## `evrpc_add_hook`

adds a processing hook to either an rpc base or rpc pool

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vbase` | `@` | a pointer to either struct evrpc_base or struct evrpc_pool |
| `hook_type` | `enum_EVRPC_HOOK_TYPE` | either INPUT or OUTPUT |
| `cb` | `evrpc_add_hook_cb_callback` | the callback to call when the hook is activated |
| `cb_arg` | `@` | an additional argument for the callback |

**LMX result type:** `@`.

```c
EVENT2_EXPORT_SYMBOL void * evrpc_add_hook ( void * vbase , enum EVRPC_HOOK_TYPE hook_type , int ( * cb ) ( void * , struct evhttp_request * , struct evbuffer * , void * ) , void * cb_arg )
```

**Result:** a handle to the hook so it can be removed later

**Call shape [`evrpc_add_hook`](../net.lm2#L11916):**

```lm2
net\event\libevent\evrpc_add_hook(input_vbase input_hook_type input_cb input_cb_arg)
```

<details>
<summary>Details from the library documentation</summary>

If a hook returns TERMINATE, the processing is aborted. On CONTINUE,
the request is immediately processed after the hook returns.  If the
hook returns PAUSE, request processing stops until evrpc_resume_request()
has been called.

The add functions return handles that can be used for removing hooks.

see: evrpc_remove_hook()

</details>

**C implementation:** [evrpc.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-120)

Source: [rpc.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-496) · [LMX adapter: net.lm2:11902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11902) · [rpc.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-513) · [LMX adapter: net.lm2:11902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11902)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_585cd8a103801b75"></a>
## `evrpc_free`

Frees the evrpc base

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evrpc_base` | the evrpc_base object to be freed |

```c
EVENT2_EXPORT_SYMBOL void evrpc_free ( struct evrpc_base * base )
```

**Native result:** `void`.

**Call shape [`evrpc_free`](../net.lm2#L16834):**

```lm2
net\event\libevent\evrpc_free(input_base)
```

<a id="worked-capi_585cd8a103801b75"></a>
**LMX example · `evrpc_free`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    net\event\libevent\evrpc_free(base)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `evrpc_free`.

<details>
<summary>Details from the library documentation</summary>

For now, you are responsible for making sure that no rpcs are ongoing.

see: evrpc_init

</details>

**C implementation:** [evrpc.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-93)

Source: [rpc.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-303) · [LMX adapter: net.lm2:16829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16829) · [rpc.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-312) · [LMX adapter: net.lm2:16829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16829)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_24d17f6a1e1a7a52"></a>
## `evrpc_get_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evrpc_req_generic` | Active RPC request object containing its decoded request and reply state. † |

**LMX result type:** `@`.

```c
EVENT2_EXPORT_SYMBOL void * evrpc_get_reply ( struct evrpc_req_generic * req )
```

**Native result:** `void *`.

**Call shape [`evrpc_get_reply`](../net.lm2#L16854):**

```lm2
net\event\libevent\evrpc_get_reply(input_req)
```

**C implementation:** [evrpc.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-468)

Source: [rpc.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-273) · [LMX adapter: net.lm2:16849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16849)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9fdb7246cbb76adb"></a>
## `evrpc_get_request`

accessors for request and reply

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evrpc_req_generic` | Active RPC request object containing its decoded request and reply state. † |

**LMX result type:** `@`.

```c
EVENT2_EXPORT_SYMBOL void * evrpc_get_request ( struct evrpc_req_generic * req )
```

**Native result:** `void *`.

**Call shape [`evrpc_get_request`](../net.lm2#L16860):**

```lm2
net\event\libevent\evrpc_get_request(input_req)
```

**C implementation:** [evrpc.c:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-462)

Source: [rpc.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-269) · [LMX adapter: net.lm2:16849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16849) · [rpc.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-271) · [LMX adapter: net.lm2:16849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16849)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_10bb1a18e32c800a"></a>
## `evrpc_hook_add_meta`

adds meta data to request

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@` | the context provided to the hook call |
| `key` | `const: @char` | a NUL-terminated c-string |
| `data` | `const: @` | the data to be associated with the key |
| `data_size` | `size_t` | the size of the data |

```c
EVENT2_EXPORT_SYMBOL void evrpc_hook_add_meta ( void * ctx , const char * key , const void * data , size_t data_size )
```

**Native result:** `void`.

**Call shape [`evrpc_hook_add_meta`](../net.lm2#L11879):**

```lm2
net\event\libevent\evrpc_hook_add_meta(input_ctx input_key input_data input_data_size)
```

<details>
<summary>Details from the library documentation</summary>

evrpc_hook_add_meta() allows hooks to add meta data to a request. for
a client request, the meta data can be inserted by an outgoing request hook
and retrieved by the incoming request hook.

Adds meta data

</details>

**C implementation:** [evrpc.c:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1029)

Source: [evrpc.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1027) · [rpc.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-539) · [LMX adapter: net.lm2:11868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11868) · [rpc.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-551) · [LMX adapter: net.lm2:11868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11868)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1f31252cafc16a73"></a>
## `evrpc_hook_find_meta`

retrieves meta data previously associated

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@` | the context provided to the hook call |
| `key` | `const: @char` | a NUL-terminated c-string |
| `data` | `@@` | pointer to a data pointer that will contain the retrieved data |
| `data_size` | `@size_t` | pointer to the size of the data |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_hook_find_meta ( void * ctx , const char * key , void * * data , size_t * data_size )
```

**Result:** 0 on success or -1 on failure

**Call shape [`evrpc_hook_find_meta`](../net.lm2#L11897):**

```lm2
net\event\libevent\evrpc_hook_find_meta(input_ctx input_key input_data input_data_size)
```

<details>
<summary>Details from the library documentation</summary>

evrpc_hook_find_meta() can be used to retrieve meta data associated to a
request by a previous hook.

</details>

**C implementation:** [evrpc.c:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1052)

Source: [rpc.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-554) · [LMX adapter: net.lm2:11884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11884) · [rpc.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-565) · [LMX adapter: net.lm2:11884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11884)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a984b15c8d7cbf8d"></a>
## `evrpc_hook_get_connection`

returns the connection object associated with the request

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@` | the context provided to the hook call |

**LMX result type:** `@struct_evhttp_connection`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evrpc_hook_get_connection ( void * ctx )
```

**Result:** a pointer to the evhttp_connection object or NULL if an error
occurred

**Call shape [`evrpc_hook_get_connection`](../net.lm2#L15651):**

```lm2
net\event\libevent\evrpc_hook_get_connection(input_ctx)
```

<a id="worked-capi_a984b15c8d7cbf8d"></a>
**LMX example · `evrpc_hook_get_connection`**

Save the address returned by `evrpc_hook_get_connection` and check it before accessing the data.

```lm2
@net\event\libevent\struct_evhttp_connection: address := net\event\libevent\evrpc_hook_get_connection(ctx)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [evrpc.c:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1072)

Source: [rpc.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-568) · [LMX adapter: net.lm2:15644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15644) · [rpc.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-576) · [LMX adapter: net.lm2:15644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15644)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6b81032c41204fcf"></a>
## `evrpc_init`

Creates a new rpc base from which RPC requests can be received

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@struct_evhttp` | a pointer to an existing HTTP server |

**LMX result type:** `@struct_evrpc_base`.

```c
EVENT2_EXPORT_SYMBOL struct evrpc_base * evrpc_init ( struct evhttp * server )
```

**Result:** a newly allocated evrpc_base struct or NULL if an error occurred

**Call shape [`evrpc_init`](../net.lm2#L16632):**

```lm2
net\event\libevent\evrpc_init(input_server)
```

<a id="worked-capi_6b81032c41204fcf"></a>
**LMX example · `evrpc_init`**

Save the address returned by `evrpc_init` and check it before accessing the data.

```lm2
@net\event\libevent\struct_evrpc_base: address := net\event\libevent\evrpc_init(server)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

see: evrpc_free()

</details>

**C implementation:** [evrpc.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-72)

Source: [rpc.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-294) · [LMX adapter: net.lm2:16625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16625) · [rpc.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-301) · [LMX adapter: net.lm2:16625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16625)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_966dce0f7cbcc8fa"></a>
## `evrpc_make_request`

Makes an RPC request based on the provided context.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_evrpc_request_wrapper` | a context from EVRPC_MAKE_CTX() |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_make_request ( struct evrpc_request_wrapper * ctx )
```

**Result:** 0 on success, -1 otherwise.

**Call shape [`evrpc_make_request`](../net.lm2#L16881):**

```lm2
net\event\libevent\evrpc_make_request(input_ctx)
```

<a id="worked-capi_966dce0f7cbcc8fa"></a>
**LMX example · `evrpc_make_request`**

Check whether `evrpc_make_request` succeeded.

```lm2
int: status := net\event\libevent\evrpc_make_request(ctx), succeeded := status = 0
```

Success gives 1. On failure `status` retains the original diagnostic code.

<details>
<summary>Details from the library documentation</summary>

This is a low-level function and should not be used directly
unless a custom context object is provided.  Use EVRPC_MAKE_REQUEST()
instead.

see: EVRPC_MAKE_REQUEST(), EVRPC_MAKE_CTX()

</details>

**C implementation:** [evrpc.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-800)

Source: [rpc.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-390) · [LMX adapter: net.lm2:16874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16874) · [rpc.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-402) · [LMX adapter: net.lm2:16874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16874)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_74bfa353d112b583"></a>
## `evrpc_make_request_ctx`

use EVRPC_GENERATE instead

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@struct_evrpc_pool` | RPC client connection pool used to schedule and dispatch outgoing requests. † |
| `request` | `@` | Application request-message object to serialize for the RPC call. † |
| `reply` | `@` | Application reply-message object filled by the RPC response decoder. † |
| `rpcname` | `const: @char` | RPC method name used for dispatch or registration. † |
| `req_marshal` | `evrpc_make_request_ctx_req_marshal_callback` | Callback serializing the request object into the event buffer. † |
| `rpl_clear` | `evrpc_make_request_ctx_rpl_clear_callback` | Callback resetting the reply object before or after decoding. † |
| `rpl_unmarshal` | `evrpc_make_request_ctx_rpl_unmarshal_callback` | Callback decoding response bytes into the application reply object. † |
| `cb` | `evrpc_make_request_ctx_cb_callback` | RPC handler or completion callback associated with the registered/requested method. † |
| `cbarg` | `@` | Application context passed to the RPC handler/completion callback. † |

**LMX result type:** `@struct_evrpc_request_wrapper`.

```c
EVENT2_EXPORT_SYMBOL struct evrpc_request_wrapper * evrpc_make_request_ctx ( struct evrpc_pool * pool , void * request , void * reply , const char * rpcname , void ( * req_marshal ) ( struct evbuffer * , void * ) , void ( * rpl_clear ) ( void * ) , int ( * rpl_unmarshal ) ( void * , struct evbuffer * ) , void ( * cb ) ( struct evrpc_status * , void * , void * , void * ) , void * cbarg )
```

**Native result:** `struct evrpc_request_wrapper *`.

**Call shape [`evrpc_make_request_ctx`](../net.lm2#L15249):**

```lm2
net\event\libevent\evrpc_make_request_ctx(input_pool input_request input_reply input_rpcname input_req_marshal input_rpl_clear input_rpl_unmarshal input_cb input_cbarg)
```

**C implementation:** [evrpc.c:823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-823)

Source: [rpc.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-194) · [LMX adapter: net.lm2:15225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15225) · [rpc.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-196) · [LMX adapter: net.lm2:15225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15225)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7e3d8ed5f2a1b849"></a>
## `evrpc_pool_add_connection`

Adds a connection over which rpc can be dispatched to the pool.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@struct_evrpc_pool` | the pool to which to add the connection |
| `evcon` | `@struct_evhttp_connection` | the connection to add to the pool. |

```c
EVENT2_EXPORT_SYMBOL void evrpc_pool_add_connection ( struct evrpc_pool * pool , struct evhttp_connection * evcon )
```

**Native result:** `void`.

**Call shape [`evrpc_pool_add_connection`](../net.lm2#L15290):**

```lm2
net\event\libevent\evrpc_pool_add_connection(input_pool input_evcon)
```

<details>
<summary>Details from the library documentation</summary>

The connection object must have been newly created.

Add a connection to the RPC pool.   A request scheduled on the pool
may use any available connection.

</details>

**C implementation:** [evrpc.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-580)

Source: [evrpc.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-574) · [rpc.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-425) · [LMX adapter: net.lm2:15283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15283) · [rpc.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-434) · [LMX adapter: net.lm2:15283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15283)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_bbbedc411983d592"></a>
## `evrpc_pool_free`

frees an rpc connection pool

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@struct_evrpc_pool` | a pointer to an evrpc_pool allocated via evrpc_pool_new() |

```c
EVENT2_EXPORT_SYMBOL void evrpc_pool_free ( struct evrpc_pool * pool )
```

**Native result:** `void`.

**Call shape [`evrpc_pool_free`](../net.lm2#L16844):**

```lm2
net\event\libevent\evrpc_pool_free(input_pool)
```

<details>
<summary>Details from the library documentation</summary>

see: evrpc_pool_new()

</details>

**C implementation:** [evrpc.c:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-538)

Source: [rpc.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-417) · [LMX adapter: net.lm2:16839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16839) · [rpc.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-423) · [LMX adapter: net.lm2:16839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16839)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4ff2a7debf22c301"></a>
## `evrpc_pool_new`

creates an rpc connection pool

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | a pointer to an struct event_based object; can be left NULL in singled-threaded applications |

**LMX result type:** `@struct_evrpc_pool`.

```c
EVENT2_EXPORT_SYMBOL struct evrpc_pool * evrpc_pool_new ( struct event_base * base )
```

**Result:** a newly allocated struct evrpc_pool object or NULL if an error
occurred

**Call shape [`evrpc_pool_new`](../net.lm2#L16578):**

```lm2
net\event\libevent\evrpc_pool_new(input_base)
```

<details>
<summary>Details from the library documentation</summary>

a pool has a number of connections associated with it.
rpc requests are always made via a pool.

see: evrpc_pool_free()

</details>

**C implementation:** [evrpc.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-508)

Source: [rpc.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-404) · [LMX adapter: net.lm2:16570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16570) · [rpc.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-416) · [LMX adapter: net.lm2:16570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16570)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b49e1c150cf6c452"></a>
## `evrpc_pool_remove_connection`

Removes a connection from the pool.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@struct_evrpc_pool` | the pool from which to remove the connection |
| `evcon` | `@struct_evhttp_connection` | the connection to remove from the pool. |

```c
EVENT2_EXPORT_SYMBOL void evrpc_pool_remove_connection ( struct evrpc_pool * pool , struct evhttp_connection * evcon )
```

**Native result:** `void`.

**Call shape [`evrpc_pool_remove_connection`](../net.lm2#L15297):**

```lm2
net\event\libevent\evrpc_pool_remove_connection(input_pool input_evcon)
```

<details>
<summary>Details from the library documentation</summary>

The connection object must have been newly created.

</details>

**C implementation:** [evrpc.c:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-613)

Source: [rpc.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-437) · [LMX adapter: net.lm2:15283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15283) · [rpc.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-446) · [LMX adapter: net.lm2:15283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15283)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e49265ae8f42a141"></a>
## `evrpc_pool_set_timeout`

Sets the timeout in secs after which a request has to complete. The RPC is completely aborted if it does not complete by then. Setting the timeout to 0 means that it never timeouts and can be used to implement callback type RPCs.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@struct_evrpc_pool` | a pointer to a struct evrpc_pool object |
| `timeout_in_secs` | `int` | the number of seconds after which a request should timeout and a failure be returned to the callback. |

```c
EVENT2_EXPORT_SYMBOL void evrpc_pool_set_timeout ( struct evrpc_pool * pool , int timeout_in_secs )
```

**Native result:** `void`.

**Call shape [`evrpc_pool_set_timeout`](../net.lm2#L15220):**

```lm2
net\event\libevent\evrpc_pool_set_timeout(input_pool input_timeout_in_secs)
```

<a id="worked-capi_e49265ae8f42a141"></a>
**LMX example · `evrpc_pool_set_timeout`**

Call `evrpc_pool_set_timeout` only after a settings change.

```lm2
if: settingsChanged
    net\event\libevent\evrpc_pool_set_timeout(pool timeout_in_secs)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

<details>
<summary>Details from the library documentation</summary>

Any connection already in the pool will be updated with the new
timeout.  Connections added to the pool after set_timeout has be
called receive the pool timeout only if no timeout has been set
for the connection itself.

</details>

**C implementation:** [evrpc.c:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-620)

Source: [rpc.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-449) · [LMX adapter: net.lm2:15210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15210) · [rpc.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-465) · [LMX adapter: net.lm2:15210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15210)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0a99ff060da2fda4"></a>
## `evrpc_register_generic`

Function for registering a generic RPC with the RPC base.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evrpc_base` | RPC server registry mapping method names to request handlers and serialization callbacks. † |
| `name` | `const: @char` | RPC method name used for dispatch or registration. † |
| `callback` | `evrpc_register_generic_callback_callback` | RPC handler or completion callback associated with the registered/requested method. † |
| `cbarg` | `@` | Application context passed to the RPC handler/completion callback. † |
| `req_new` | `evrpc_register_generic_req_new_callback` | Callback allocating a request-message object. † |
| `req_new_arg` | `@` | Application context passed to the request-object constructor. † |
| `req_free` | `evrpc_register_generic_req_free_callback` | Callback releasing a request-message object. † |
| `req_unmarshal` | `evrpc_register_generic_req_unmarshal_callback` | Callback decoding request bytes from the event buffer into a request object. † |
| `rpl_new` | `evrpc_register_generic_rpl_new_callback` | Callback allocating a reply-message object. † |
| `rpl_new_arg` | `@` | Application context passed to the reply-object constructor. † |
| `rpl_free` | `evrpc_register_generic_rpl_free_callback` | Callback releasing a reply-message object. † |
| `rpl_complete` | `evrpc_register_generic_rpl_complete_callback` | Callback checking whether the reply object contains all required fields. † |
| `rpl_marshal` | `evrpc_register_generic_rpl_marshal_callback` | Callback serializing the reply object into the event buffer. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_register_generic ( struct evrpc_base * base , const char * name , void ( * callback ) ( struct evrpc_req_generic * , void * ) , void * cbarg , void * ( * req_new ) ( void * ) , void * req_new_arg , void ( * req_free ) ( void * ) , int ( * req_unmarshal ) ( void * , struct evbuffer * ) , void * ( * rpl_new ) ( void * ) , void * rpl_new_arg , void ( * rpl_free ) ( void * ) , int ( * rpl_complete ) ( void * ) , void ( * rpl_marshal ) ( struct evbuffer * , void * ) )
```

**Native result:** `int`.

**Call shape [`evrpc_register_generic`](../net.lm2#L15186):**

```lm2
net\event\libevent\evrpc_register_generic(input_base input_name input_callback input_cbarg input_req_new input_req_new_arg input_req_free input_req_unmarshal input_rpl_new input_rpl_new_arg input_rpl_free input_rpl_complete input_rpl_marshal)
```

<details>
<summary>Details from the library documentation</summary>

Do not call this function directly, use EVRPC_REGISTER() instead.

see: EVRPC_REGISTER()

</details>

**C implementation:** [evrpc.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1132)

Source: [rpc.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-595) · [LMX adapter: net.lm2:15152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15152) · [rpc.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-603) · [LMX adapter: net.lm2:15152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15152)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0d9a3d9aa3b672e9"></a>
## `evrpc_register_rpc`

Low level function for registering an RPC with a server.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@struct_evrpc_base` | RPC server registry mapping method names to request handlers and serialization callbacks. † |
| `arg2` | `@struct_evrpc` | RPC method registration containing its request/reply serializers and handler. † |
| `arg3` | `evrpc_register_rpc_arg3_callback` | RPC handler or completion callback associated with the registered/requested method. † |
| `arg4` | `@` | Application context passed to the RPC handler/completion callback. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_register_rpc ( struct evrpc_base * , struct evrpc * , void ( * ) ( struct evrpc_req_generic * , void * ) , void * )
```

**Native result:** `int`.

**Call shape [`evrpc_register_rpc`](../net.lm2#L15205):**

```lm2
net\event\libevent\evrpc_register_rpc(input_arg1 input_arg2 input_arg3 input_arg4)
```

<details>
<summary>Details from the library documentation</summary>

Use EVRPC_REGISTER() instead.

see: EVRPC_REGISTER()

</details>

**C implementation:** [evrpc.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-228)

Source: [rpc.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-341) · [LMX adapter: net.lm2:15191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15191) · [rpc.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-349) · [LMX adapter: net.lm2:15191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15191) · [evrpc.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-228)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f0424a84af0bb09d"></a>
## `evrpc_remove_hook`

removes a previously added hook

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vbase` | `@` | a pointer to either struct evrpc_base or struct evrpc_pool |
| `hook_type` | `enum_EVRPC_HOOK_TYPE` | either INPUT or OUTPUT |
| `handle` | `@` | a handle returned by evrpc_add_hook() |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_remove_hook ( void * vbase , enum EVRPC_HOOK_TYPE hook_type , void * handle )
```

**Result:** 1 on success or 0 on failure

**Call shape [`evrpc_remove_hook`](../net.lm2#L11932):**

```lm2
net\event\libevent\evrpc_remove_hook(input_vbase input_hook_type input_handle)
```

<details>
<summary>Details from the library documentation</summary>

remove the hook specified by the handle

see: evrpc_add_hook()

</details>

**C implementation:** [evrpc.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-169)

Source: [evrpc.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-164) · [rpc.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-518) · [LMX adapter: net.lm2:11921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11921) · [rpc.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-527) · [LMX adapter: net.lm2:11921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11921)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2b4cd00482f56b6d"></a>
## `evrpc_request_done`

completes the server response to an rpc request

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req` | `@struct_evrpc_req_generic` | Active RPC request object containing its decoded request and reply state. † |

```c
EVENT2_EXPORT_SYMBOL void evrpc_request_done ( struct evrpc_req_generic * req )
```

**Native result:** `void`.

**Call shape [`evrpc_request_done`](../net.lm2#L16869):**

```lm2
net\event\libevent\evrpc_request_done(input_req)
```

**C implementation:** [evrpc.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-404)

Source: [rpc.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-265) · [LMX adapter: net.lm2:16864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16864) · [rpc.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-267) · [LMX adapter: net.lm2:16864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16864)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_dae3e0961d4f59c2"></a>
## `evrpc_request_get_pool`

accessors for obscure and undocumented functionality

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_evrpc_request_wrapper` | Client RPC request context with its connection-pool association and completion callback. † |

**LMX result type:** `@struct_evrpc_pool`.

```c
EVENT2_EXPORT_SYMBOL struct evrpc_pool * evrpc_request_get_pool ( struct evrpc_request_wrapper * ctx )
```

**Native result:** `struct evrpc_pool *`.

**Call shape [`evrpc_request_get_pool`](../net.lm2#L16892):**

```lm2
net\event\libevent\evrpc_request_get_pool(input_ctx)
```

**C implementation:** [evrpc.c:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1152)

Source: [evrpc.c:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1150) · [rpc.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-611) · [LMX adapter: net.lm2:16885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16885) · [rpc.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-613) · [LMX adapter: net.lm2:16885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16885)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0ce11ee461b67cb5"></a>
## `evrpc_request_set_cb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_evrpc_request_wrapper` | Client RPC request context with its connection-pool association and completion callback. † |
| `cb` | `evrpc_request_set_cb_cb_callback` | RPC handler or completion callback associated with the registered/requested method. † |
| `cb_arg` | `@` | Application context passed to the RPC handler/completion callback. † |

```c
EVENT2_EXPORT_SYMBOL void evrpc_request_set_cb ( struct evrpc_request_wrapper * ctx , void ( * cb ) ( struct evrpc_status * , void * request , void * reply , void * arg ) , void * cb_arg )
```

**Native result:** `void`.

**Call shape [`evrpc_request_set_cb`](../net.lm2#L15312):**

```lm2
net\event\libevent\evrpc_request_set_cb(input_ctx input_cb input_cb_arg)
```

**C implementation:** [evrpc.c:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1165)

Source: [rpc.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-618) · [LMX adapter: net.lm2:15302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15302)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b4d6e230c82bc12f"></a>
## `evrpc_request_set_pool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@struct_evrpc_request_wrapper` | Client RPC request context with its connection-pool association and completion callback. † |
| `pool` | `@struct_evrpc_pool` | RPC client connection pool used to schedule and dispatch outgoing requests. † |

```c
EVENT2_EXPORT_SYMBOL void evrpc_request_set_pool ( struct evrpc_request_wrapper * ctx , struct evrpc_pool * pool )
```

**Native result:** `void`.

**Call shape [`evrpc_request_set_pool`](../net.lm2#L15324):**

```lm2
net\event\libevent\evrpc_request_set_pool(input_ctx input_pool)
```

**C implementation:** [evrpc.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1158)

Source: [rpc.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-615) · [LMX adapter: net.lm2:15317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15317)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_abc0d62a34f3ec1f"></a>
## `evrpc_resume_request`

resume a paused request

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vbase` | `@` | a pointer to either struct evrpc_base or struct evrpc_pool |
| `ctx` | `@` | the context pointer provided to the original hook call |
| `res` | `enum_EVRPC_HOOK_RESULT` | Hook outcome selecting how the paused RPC request should resume. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_resume_request ( void * vbase , void * ctx , enum EVRPC_HOOK_RESULT res )
```

**Native result:** `int`.

**Call shape [`evrpc_resume_request`](../net.lm2#L11946):**

```lm2
net\event\libevent\evrpc_resume_request(input_vbase input_ctx input_res)
```

**C implementation:** [evrpc.c:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-779)

Source: [rpc.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-531) · [LMX adapter: net.lm2:11937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11937) · [rpc.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-537) · [LMX adapter: net.lm2:11937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11937)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9acf5d0c583da2a9"></a>
## `evrpc_send_request_generic`

Function for sending a generic RPC request.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@struct_evrpc_pool` | RPC client connection pool used to schedule and dispatch outgoing requests. † |
| `request` | `@` | Application request-message object to serialize for the RPC call. † |
| `reply` | `@` | Application reply-message object filled by the RPC response decoder. † |
| `cb` | `evrpc_send_request_generic_cb_callback` | RPC handler or completion callback associated with the registered/requested method. † |
| `cb_arg` | `@` | Application context passed to the RPC handler/completion callback. † |
| `rpcname` | `const: @char` | RPC method name used for dispatch or registration. † |
| `req_marshal` | `evrpc_send_request_generic_req_marshal_callback` | Callback serializing the request object into the event buffer. † |
| `rpl_clear` | `evrpc_send_request_generic_rpl_clear_callback` | Callback resetting the reply object before or after decoding. † |
| `rpl_unmarshal` | `evrpc_send_request_generic_rpl_unmarshal_callback` | Callback decoding response bytes into the application reply object. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_send_request_generic ( struct evrpc_pool * pool , void * request , void * reply , void ( * cb ) ( struct evrpc_status * , void * , void * , void * ) , void * cb_arg , const char * rpcname , void ( * req_marshal ) ( struct evbuffer * , void * ) , void ( * rpl_clear ) ( void * ) , int ( * rpl_unmarshal ) ( void * , struct evbuffer * ) )
```

**Native result:** `int`.

**Call shape [`evrpc_send_request_generic`](../net.lm2#L15278):**

```lm2
net\event\libevent\evrpc_send_request_generic(input_pool input_request input_reply input_cb input_cb_arg input_rpcname input_req_marshal input_rpl_clear input_rpl_unmarshal)
```

<details>
<summary>Details from the library documentation</summary>

Do not call this function directly, use EVRPC_MAKE_REQUEST() instead.

see: EVRPC_MAKE_REQUEST()

</details>

**C implementation:** [evrpc.c:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-1079)

Source: [rpc.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-578) · [LMX adapter: net.lm2:15254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15254) · [rpc.h:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-586) · [LMX adapter: net.lm2:15254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15254)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f7ace042b9701c90"></a>
## `evrpc_unregister_rpc`

Unregisters an already registered RPC

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_evrpc_base` | the evrpc_base object from which to unregister an RPC |
| `name` | `const: @char` | the name of the rpc to unregister |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_unregister_rpc ( struct evrpc_base * base , const char * name )
```

**Result:** -1 on error or 0 when successful.

**Call shape [`evrpc_unregister_rpc`](../net.lm2#L15147):**

```lm2
net\event\libevent\evrpc_unregister_rpc(input_base input_name)
```

<details>
<summary>Details from the library documentation</summary>

see: EVRPC_REGISTER()

</details>

**C implementation:** [evrpc.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=en#line-250)

Source: [rpc.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-352) · [LMX adapter: net.lm2:15138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15138) · [rpc.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Frpc.h&lang=en#line-363) · [LMX adapter: net.lm2:15138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15138)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a2cba449e9673969"></a>
## `evtag_consume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_consume ( struct evbuffer * evbuf )
```

**Native result:** `int`.

**Call shape [`evtag_consume`](../net.lm2#L16250):**

```lm2
net\event\libevent\evtag_consume(input_evbuf)
```

**C implementation:** [event_tagging.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-459)

Source: [tag.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-123) · [LMX adapter: net.lm2:16245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16245)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b7cd4437c24492f5"></a>
## `evtag_encode_int`

Encode an integer and store it in an evbuffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | evbuffer to store the encoded number |
| `number` | `ev_uint32_t` | a 32-bit integer |

```c
EVENT2_EXPORT_SYMBOL void evtag_encode_int ( struct evbuffer * evbuf , ev_uint32_t number )
```

**Native result:** `void`.

**Call shape [`evtag_encode_int`](../net.lm2#L12741):**

```lm2
net\event\libevent\evtag_encode_int(input_evbuf input_number)
```

<details>
<summary>Details from the library documentation</summary>

We encode integers by nybbles; the first nibble contains the number
of significant nibbles - 1;  this allows us to encode up to 64-bit
integers.  This function is byte-order independent.

</details>

**C implementation:** [event_tagging.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-157)

Source: [tag.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-83) · [LMX adapter: net.lm2:12734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12734) · [tag.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-94) · [LMX adapter: net.lm2:12734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12734)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1b1a87f01fbe8f37"></a>
## `evtag_encode_int64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `number` | `ev_uint64_t` | Unsigned integer value to encode. † |

```c
EVENT2_EXPORT_SYMBOL void evtag_encode_int64 ( struct evbuffer * evbuf , ev_uint64_t number )
```

**Native result:** `void`.

**Call shape [`evtag_encode_int64`](../net.lm2#L12927):**

```lm2
net\event\libevent\evtag_encode_int64(input_evbuf input_number)
```

**C implementation:** [event_tagging.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-165)

Source: [tag.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-96) · [LMX adapter: net.lm2:12921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12921)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a73f5289c9bd4bbe"></a>
## `evtag_init`

Marshaling tagged data - We assume that all tags are inserted in their numeric order - so that unknown tags will always be higher than the known ones - and we can just ignore the end of an event buffer.

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL void evtag_init ( void )
```

**Native result:** `void`.

**Call shape [`evtag_init`](../net.lm2#L15620):**

```lm2
net\event\libevent\evtag_init()
```

**C implementation:** [event_tagging.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-106)

Source: [tag.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-55) · [LMX adapter: net.lm2:15600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600) · [tag.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-62) · [LMX adapter: net.lm2:15600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9ffa2d161d62a649"></a>
## `evtag_marshal`

Marshal a data type, the general format is as follows:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `tag` | `ev_uint32_t` | Field tag number written before this serialized value. † |
| `data` | `const: @` | Source payload bytes for the tagged field. † |
| `len` | `ev_uint32_t` | Payload byte length to encode. † |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal ( struct evbuffer * evbuf , ev_uint32_t tag , const void * data , ev_uint32_t len )
```

**Native result:** `void`.

**Call shape [`evtag_marshal`](../net.lm2#L12770):**

```lm2
net\event\libevent\evtag_marshal(input_evbuf input_tag input_data input_len)
```

<details>
<summary>Details from the library documentation</summary>

tag number: one byte; length: var bytes; payload: var bytes

</details>

**C implementation:** [event_tagging.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-262)

Source: [event_tagging.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-255) · [tag.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-77) · [LMX adapter: net.lm2:12759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12759)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_405e2b7e9a581187"></a>
## `evtag_marshal_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `tag` | `ev_uint32_t` | Field tag number written before this serialized value. † |
| `data` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_buffer ( struct evbuffer * evbuf , ev_uint32_t tag , struct evbuffer * data )
```

**Native result:** `void`.

**Call shape [`evtag_marshal_buffer`](../net.lm2#L12869):**

```lm2
net\event\libevent\evtag_marshal_buffer(input_evbuf input_tag input_data)
```

**C implementation:** [event_tagging.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-271)

Source: [tag.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-80) · [LMX adapter: net.lm2:12861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12861)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_205b92e1bfef11a5"></a>
## `evtag_marshal_int`

Marshaling for integers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `tag` | `ev_uint32_t` | Field tag number written before this serialized value. † |
| `integer` | `ev_uint32_t` | Unsigned integer value to encode. † |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_int ( struct evbuffer * evbuf , ev_uint32_t tag , ev_uint32_t integer )
```

**Native result:** `void`.

**Call shape [`evtag_marshal_int`](../net.lm2#L12783):**

```lm2
net\event\libevent\evtag_marshal_int(input_evbuf input_tag input_integer)
```

**C implementation:** [event_tagging.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-282)

Source: [event_tagging.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-280) · [tag.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-99) · [LMX adapter: net.lm2:12775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12775)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_583aff84de5e9be8"></a>
## `evtag_marshal_int64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `tag` | `ev_uint32_t` | Field tag number written before this serialized value. † |
| `integer` | `ev_uint64_t` | Unsigned integer value to encode. † |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_int64 ( struct evbuffer * evbuf , ev_uint32_t tag , ev_uint64_t integer )
```

**Native result:** `void`.

**Call shape [`evtag_marshal_int64`](../net.lm2#L12796):**

```lm2
net\event\libevent\evtag_marshal_int64(input_evbuf input_tag input_integer)
```

**C implementation:** [event_tagging.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-293)

Source: [tag.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-102) · [LMX adapter: net.lm2:12788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12788)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9c1736aaab7c3899"></a>
## `evtag_marshal_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `tag` | `ev_uint32_t` | Field tag number written before this serialized value. † |
| `string` | `const: @char` | Character data processed by this text operation. † |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_string ( struct evbuffer * buf , ev_uint32_t tag , const char * string )
```

**Native result:** `void`.

**Call shape [`evtag_marshal_string`](../net.lm2#L12754):**

```lm2
net\event\libevent\evtag_marshal_string(input_buf input_tag input_string)
```

**C implementation:** [event_tagging.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-305)

Source: [tag.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-106) · [LMX adapter: net.lm2:12746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12746)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4f43af7f4265b792"></a>
## `evtag_marshal_timeval`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `tag` | `ev_uint32_t` | Field tag number written before this serialized value. † |
| `tv` | `@struct_timeval` | Timeval seconds/microseconds pair to encode. † |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_timeval ( struct evbuffer * evbuf , ev_uint32_t tag , struct timeval * tv )
```

**Native result:** `void`.

**Call shape [`evtag_marshal_timeval`](../net.lm2#L12895):**

```lm2
net\event\libevent\evtag_marshal_timeval(input_evbuf input_tag input_tv)
```

**C implementation:** [event_tagging.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-312)

Source: [tag.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-110) · [LMX adapter: net.lm2:12887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12887)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_396d7e2fcea19f09"></a>
## `evtag_payload_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `plength` | `@ev_uint32_t` | Receives the encoded field/payload length. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_payload_length ( struct evbuffer * evbuf , ev_uint32_t * plength )
```

**Native result:** `int`.

**Call shape [`evtag_payload_length`](../net.lm2#L13154):**

```lm2
net\event\libevent\evtag_payload_length(input_evbuf input_plength)
```

**C implementation:** [event_tagging.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-425)

Source: [tag.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-121) · [LMX adapter: net.lm2:13147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13147)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e67709c695dad17d"></a>
## `evtag_peek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `ptag` | `@ev_uint32_t` | Receives the field tag number read from the serialized buffer. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_peek ( struct evbuffer * evbuf , ev_uint32_t * ptag )
```

**Native result:** `int`.

**Call shape [`evtag_peek`](../net.lm2#L13171):**

```lm2
net\event\libevent\evtag_peek(input_evbuf input_ptag)
```

**C implementation:** [event_tagging.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-401)

Source: [tag.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-117) · [LMX adapter: net.lm2:13164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13164)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ac889936f575ba73"></a>
## `evtag_peek_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `plength` | `@ev_uint32_t` | Receives the encoded field/payload length. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_peek_length ( struct evbuffer * evbuf , ev_uint32_t * plength )
```

**Native result:** `int`.

**Call shape [`evtag_peek_length`](../net.lm2#L13160):**

```lm2
net\event\libevent\evtag_peek_length(input_evbuf input_plength)
```

**C implementation:** [event_tagging.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-407)

Source: [tag.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-119) · [LMX adapter: net.lm2:13147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13147)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7ed65270cfd88c85"></a>
## `evtag_unmarshal`

Reads the data type from an event buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `ptag` | `@ev_uint32_t` | Receives the field tag number read from the serialized buffer. † |
| `dst` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal ( struct evbuffer * src , ev_uint32_t * ptag , struct evbuffer * dst )
```

**Native result:** `int`.

**Call shape [`evtag_unmarshal`](../net.lm2#L13194):**

```lm2
net\event\libevent\evtag_unmarshal(input_src input_ptag input_dst)
```

**C implementation:** [event_tagging.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-472)

Source: [event_tagging.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-469) · [tag.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-114) · [LMX adapter: net.lm2:13184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13184)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_aaa3fafd20049ab4"></a>
## `evtag_unmarshal_fixed`

Unmarshal a fixed length tag

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `need_tag` | `ev_uint32_t` | Expected field tag number used to validate the decoded value. † |
| `data` | `@` | Destination for the fixed-size decoded field. † |
| `len` | `size_t` | Required byte length of the fixed-size decoded field. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_fixed ( struct evbuffer * src , ev_uint32_t need_tag , void * data , size_t len )
```

**Native result:** `int`.

**Call shape [`evtag_unmarshal_fixed`](../net.lm2#L12813):**

```lm2
net\event\libevent\evtag_unmarshal_fixed(input_src input_need_tag input_data input_len)
```

**C implementation:** [event_tagging.c:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-544)

Source: [event_tagging.c:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-541) · [tag.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-133) · [LMX adapter: net.lm2:12801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12801)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6362a3562a053ec0"></a>
## `evtag_unmarshal_header`

Unmarshals the header and returns the length of the payload

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | the buffer from which to unmarshal data |
| `ptag` | `@ev_uint32_t` | a pointer in which the tag id is being stored |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_header ( struct evbuffer * evbuf , ev_uint32_t * ptag )
```

**Result:** -1 on failure or the number of bytes in the remaining payload.

**Call shape [`evtag_unmarshal_header`](../net.lm2#L13179):**

```lm2
net\event\libevent\evtag_unmarshal_header(input_evbuf input_ptag)
```

<details>
<summary>Details from the library documentation</summary>

Returns an error if the payload length is above INT_MAX.

just unmarshals the header and returns the length of the remaining data

</details>

**C implementation:** [event_tagging.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-443)

Source: [event_tagging.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-440) · [tag.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-64) · [LMX adapter: net.lm2:13164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13164) · [tag.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-74) · [LMX adapter: net.lm2:13164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-13164)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a2d7f8083964ed9e"></a>
## `evtag_unmarshal_int`

Marshaling for integers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `need_tag` | `ev_uint32_t` | Expected field tag number used to validate the decoded value. † |
| `pinteger` | `@ev_uint32_t` | Receives the decoded unsigned integer value. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_int ( struct evbuffer * evbuf , ev_uint32_t need_tag , ev_uint32_t * pinteger )
```

**Native result:** `int`.

**Call shape [`evtag_unmarshal_int`](../net.lm2#L12828):**

```lm2
net\event\libevent\evtag_unmarshal_int(input_evbuf input_need_tag input_pinteger)
```

**C implementation:** [event_tagging.c:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-490)

Source: [event_tagging.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-487) · [tag.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-126) · [LMX adapter: net.lm2:12818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12818)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a43c772f8437fa95"></a>
## `evtag_unmarshal_int64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `need_tag` | `ev_uint32_t` | Expected field tag number used to validate the decoded value. † |
| `pinteger` | `@ev_uint64_t` | Receives the decoded unsigned integer value. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_int64 ( struct evbuffer * evbuf , ev_uint32_t need_tag , ev_uint64_t * pinteger )
```

**Native result:** `int`.

**Call shape [`evtag_unmarshal_int64`](../net.lm2#L12842):**

```lm2
net\event\libevent\evtag_unmarshal_int64(input_evbuf input_need_tag input_pinteger)
```

**C implementation:** [event_tagging.c:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-516)

Source: [tag.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-129) · [LMX adapter: net.lm2:12833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12833)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2abf4d6ab3cef78f"></a>
## `evtag_unmarshal_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `need_tag` | `ev_uint32_t` | Expected field tag number used to validate the decoded value. † |
| `pstring` | `@@char` | Receives the decoded string value. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_string ( struct evbuffer * evbuf , ev_uint32_t need_tag , char * * pstring )
```

**Native result:** `int`.

**Call shape [`evtag_unmarshal_string`](../net.lm2#L12856):**

```lm2
net\event\libevent\evtag_unmarshal_string(input_evbuf input_need_tag input_pstring)
```

**C implementation:** [event_tagging.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-563)

Source: [tag.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-137) · [LMX adapter: net.lm2:12847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12847)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3cc3bd78dc3dd428"></a>
## `evtag_unmarshal_timeval`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Expandable byte buffer used for network I/O. † |
| `need_tag` | `ev_uint32_t` | Expected field tag number used to validate the decoded value. † |
| `ptv` | `@struct_timeval` | Receives the decoded timeval seconds/microseconds pair. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_timeval ( struct evbuffer * evbuf , ev_uint32_t need_tag , struct timeval * ptv )
```

**Native result:** `int`.

**Call shape [`evtag_unmarshal_timeval`](../net.lm2#L12883):**

```lm2
net\event\libevent\evtag_unmarshal_timeval(input_evbuf input_need_tag input_ptv)
```

**C implementation:** [event_tagging.c:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=en#line-585)

Source: [tag.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=en#line-141) · [LMX adapter: net.lm2:12874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12874)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8b61b0d604a29379"></a>
## `evthread_enable_lock_debugging`

Enable debugging wrappers around the current lock callbacks. If Libevent makes one of several common locking errors, exit with an assertion failure.

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL void evthread_enable_lock_debugging ( void )
```

**Native result:** `void`.

**Call shape [`evthread_enable_lock_debugging`](../net.lm2#L15627):**

```lm2
net\event\libevent\evthread_enable_lock_debugging()
```

<details>
<summary>Details from the library documentation</summary>

If you're going to call this function, you must do so before any locks are
allocated.

</details>

**C implementation:** [evthread.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=en#line-318)

Source: [thread.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-221) · [LMX adapter: net.lm2:15600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600) · [thread.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-228) · [LMX adapter: net.lm2:15600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_47e9edb4d787db76"></a>
## `evthread_enable_lock_debuging`

Old (misspelled) version: This is deprecated; use evthread_enable_log_debugging instead.

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL void evthread_enable_lock_debuging ( void )
```

**Native result:** `void`.

**Call shape [`evthread_enable_lock_debuging`](../net.lm2#L15633):**

```lm2
net\event\libevent\evthread_enable_lock_debuging()
```

<details>
<summary>Details from the library documentation</summary>

misspelled version for backward compatibility

</details>

**C implementation:** [evthread.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=en#line-312)

Source: [evthread.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=en#line-310) · [thread.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-230) · [LMX adapter: net.lm2:15600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600) · [thread.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-233) · [LMX adapter: net.lm2:15600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8fbd39dd6cbf1134"></a>
## `evthread_make_base_notifiable`

Make sure it's safe to tell an event base to wake up from another thread or a signal handler.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@struct_event_base` | Event-loop instance managing registered events. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evthread_make_base_notifiable ( struct event_base * base )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evthread_make_base_notifiable`](../net.lm2#L16538):**

```lm2
net\event\libevent\evthread_make_base_notifiable(input_base)
```

<a id="worked-capi_8fbd39dd6cbf1134"></a>
**LMX example · `evthread_make_base_notifiable`**

Check whether `evthread_make_base_notifiable` succeeded.

```lm2
int:
    status := net\event\libevent\evthread_make_base_notifiable(base)
    succeeded := status = 0
```

Success gives 1. On failure `status` retains the original diagnostic code.

<details>
<summary>Details from the library documentation</summary>

You shouldn't need to call this by hand; configuring the base with thread
support should be necessary and sufficient.

</details>

**C implementation:** [event.c:3632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3632)

Source: [thread.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-238) · [LMX adapter: net.lm2:16524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16524) · [thread.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-247) · [LMX adapter: net.lm2:16524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16524)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a556fca136a85654"></a>
## `evthread_set_condition_callbacks`

Sets a group of functions that Libevent should use for condition variables. For full information on the required callback API, see the documentation for the individual members of evthread_condition_callbacks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @struct_evthread_condition_callbacks` | Threading backend callbacks for condition-variable allocation, waiting and signaling. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evthread_set_condition_callbacks ( const struct evthread_condition_callbacks * )
```

**Native result:** `int`.

**Call shape [`evthread_set_condition_callbacks`](../net.lm2#L15918):**

```lm2
net\event\libevent\evthread_set_condition_callbacks(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

Note that if you're using Windows or the Pthreads threading library, you
probably shouldn't call this function; instead, use
evthread_use_windows_threads() or evthread_use_pthreads() if you can.

</details>

**C implementation:** [evthread.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=en#line-136)

Source: [thread.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-172) · [LMX adapter: net.lm2:15910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15910) · [thread.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-181) · [LMX adapter: net.lm2:15910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15910) · [evthread.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=en#line-136)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_709ef3674d9f9dea"></a>
## `evthread_set_id_callback`

Sets the function for determining the thread id.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `id_fn` | `evthread_set_id_callback_id_fn_callback` | the identify function Libevent should invoke to determine the identity of a thread. |

```c
EVENT2_EXPORT_SYMBOL void evthread_set_id_callback ( unsigned long ( * id_fn ) ( void ) )
```

**Native result:** `void`.

**Call shape [`evthread_set_id_callback`](../net.lm2#L11337):**

```lm2
net\event\libevent\evthread_set_id_callback(input_id_fn)
```

**C implementation:** [evthread.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=en#line-72)

Source: [thread.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-184) · [LMX adapter: net.lm2:11331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11331) · [thread.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-192) · [LMX adapter: net.lm2:11331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11331)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2d81d102dbff6eb1"></a>
## `evthread_set_lock_callbacks`

Sets a group of functions that Libevent should use for locking. For full information on the required callback API, see the documentation for the individual members of evthread_lock_callbacks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @struct_evthread_lock_callbacks` | Threading backend callbacks for lock allocation, acquisition, release and cleanup. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evthread_set_lock_callbacks ( const struct evthread_lock_callbacks * )
```

**Native result:** `int`.

**Call shape [`evthread_set_lock_callbacks`](../net.lm2#L15931):**

```lm2
net\event\libevent\evthread_set_lock_callbacks(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

Note that if you're using Windows or the Pthreads threading library, you
probably shouldn't call this function; instead, use
evthread_use_windows_threads() or evthread_use_posix_threads() if you can.

</details>

**C implementation:** [evthread.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=en#line-93)

Source: [thread.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-121) · [LMX adapter: net.lm2:15923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15923) · [thread.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-130) · [LMX adapter: net.lm2:15923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15923) · [evthread.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=en#line-93)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_092cf97bd2a20bdf"></a>
## `evthread_use_pthreads`

Sets up Libevent for use with Pthreads locking and thread ID functions. Unavailable if Libevent is not build for use with pthreads. Requires libraries to link against Libevent_pthreads as well as Libevent.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evthread_use_pthreads ( void )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evthread_use_pthreads`](../net.lm2#L15493):**

```lm2
net\event\libevent\evthread_use_pthreads()
```

**C implementation:** [evthread_pthread.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread_pthread.c&lang=en#line-164)

Source: [thread.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-209) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [thread.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-215) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4dbe4e7338806cf5"></a>
## `evthread_use_windows_threads`

Sets up Libevent for use with Windows builtin locking and thread ID functions. Unavailable if Libevent is not built for Windows.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evthread_use_windows_threads ( void )
```

**Result:** 0 on success, -1 on failure.

**Call shape [`evthread_use_windows_threads`](../net.lm2#L15501):**

```lm2
net\event\libevent\evthread_use_windows_threads()
```

**C implementation:** [evthread_win32.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread_win32.c&lang=en#line-300)

Source: [thread.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-196) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [thread.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fthread.h&lang=en#line-201) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7a38afe9be0d1fcf"></a>
## `evutil_ascii_strcasecmp`

As strcasecmp, but always compares the characters in locale-independent ASCII. That's useful if you're handling data in ASCII-based protocols.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str1` | `const: @char` | One of the ASCII strings compared without case distinctions. † |
| `str2` | `const: @char` | One of the ASCII strings compared without case distinctions. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_ascii_strcasecmp ( const char * str1 , const char * str2 )
```

**Native result:** `int`.

**Call shape [`evutil_ascii_strcasecmp`](../net.lm2#L10393):**

```lm2
net\event\libevent\evutil_ascii_strcasecmp(input_str1 input_str2)
```

**C implementation:** [evutil.c:2394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-2394)

Source: [util.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-658) · [LMX adapter: net.lm2:10385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10385) · [util.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-662) · [LMX adapter: net.lm2:10385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-10385)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_83d0fce86cd0ec42"></a>
## `evutil_ascii_strncasecmp`

As strncasecmp, but always compares the characters in locale-independent ASCII. That's useful if you're handling data in ASCII-based protocols.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str1` | `const: @char` | One of the ASCII strings compared without case distinctions. † |
| `str2` | `const: @char` | One of the ASCII strings compared without case distinctions. † |
| `n` | `size_t` | Maximum number of string bytes to compare. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_ascii_strncasecmp ( const char * str1 , const char * str2 , size_t n )
```

**Native result:** `int`.

**Call shape [`evutil_ascii_strncasecmp`](../net.lm2#L11512):**

```lm2
net\event\libevent\evutil_ascii_strncasecmp(input_str1 input_str2 input_n)
```

**C implementation:** [evutil.c:2408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-2408)

Source: [util.h:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-663) · [LMX adapter: net.lm2:11502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11502) · [util.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-667) · [LMX adapter: net.lm2:11502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11502)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_685c0cf74515b762"></a>
## `evutil_closesocket`

Do the platform-specific call needed to close a socket returned from socket() or accept().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | The socket to be closed |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_closesocket ( evutil_socket_t sock )
```

**Result:** 0 on success (whether the operation is supported or not),
-1 on failure

**Call shape [`evutil_closesocket`](../net.lm2#L11361):**

```lm2
net\event\libevent\evutil_closesocket(input_sock)
```

<a id="worked-capi_685c0cf74515b762"></a>
**LMX example · `evutil_closesocket`**

Check whether `evutil_closesocket` succeeded.

```lm2
int: status := net\event\libevent\evutil_closesocket(sock), succeeded := status = 0
```

Success gives 1. On failure `status` retains the original diagnostic code.

**C implementation:** [evutil.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-455)

Source: [util.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-447) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354) · [util.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-455) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_bce747e11186a060"></a>
## `evutil_configure_monotonic_time`

Set up a struct evutil_monotonic_timer; flags can include EV_MONOT_PRECISE and EV_MONOT_FALLBACK.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `timer` | `@struct_evutil_monotonic_timer` | Clock-conversion state used to obtain monotonic event-loop timestamps. † |
| `flags` | `int` | Flags selecting the monotonic clock implementation and precision policy. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_configure_monotonic_time ( struct evutil_monotonic_timer * timer , int flags )
```

**Native result:** `int`.

**Call shape [`evutil_configure_monotonic_time`](../net.lm2#L15338):**

```lm2
net\event\libevent\evutil_configure_monotonic_time(input_timer input_flags)
```

<a id="worked-capi_bce747e11186a060"></a>
**LMX example · `evutil_configure_monotonic_time`**

Compare the result of `evutil_configure_monotonic_time` with a reference value `expected` of the same type.

```lm2
int:
    observed := net\event\libevent\evutil_configure_monotonic_time(timer flags)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

Set up a struct evutil_monotonic_timer for initial use

</details>

**C implementation:** [evutil_time.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-279)

Source: [evutil_time.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-275) · [util.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-357) · [LMX adapter: net.lm2:15329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15329) · [util.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-361) · [LMX adapter: net.lm2:15329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15329)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_91ea42019e662938"></a>
## `evutil_date_rfc1123`

Format a date string using RFC 1123 format (used in HTTP). If `tm` is NULL, current system's time will be used. The number of characters written will be returned. One should check if the return value is smaller than `datelen` to check if the result is truncated or not.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date` | `@char` | Destination for the RFC 1123-formatted date string. † |
| `datelen` | `const: size_t` | Length or extent of the data referenced by `date`. † |
| `tm` | `const: @tm` | Broken-down UTC date/time to format. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_date_rfc1123 ( char * date , const size_t datelen , const struct tm * tm )
```

**Native result:** `int`.

**Call shape [`evutil_date_rfc1123`](../net.lm2#L11975):**

```lm2
net\event\libevent\evutil_date_rfc1123(input_date input_datelen input_tm)
```

**C implementation:** [evutil_time.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-184)

Source: [util.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-334) · [LMX adapter: net.lm2:11963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11963) · [util.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-341) · [LMX adapter: net.lm2:11963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11963)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ce9665dc2743099c"></a>
## `evutil_freeaddrinfo`

Release storage allocated by evutil_getaddrinfo or evdns_getaddrinfo.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ai` | `@struct_evutil_addrinfo` | Resolved socket-address list to release. † |

```c
EVENT2_EXPORT_SYMBOL void evutil_freeaddrinfo ( struct evutil_addrinfo * ai )
```

**Native result:** `void`.

**Call shape [`evutil_freeaddrinfo`](../net.lm2#L16902):**

```lm2
net\event\libevent\evutil_freeaddrinfo(input_ai)
```

**C implementation:** [evutil.c:1577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1577)

Source: [util.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-811) · [LMX adapter: net.lm2:16897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16897) · [util.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-813) · [LMX adapter: net.lm2:16897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16897)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6270ba290809579f"></a>
## `evutil_gai_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `int` | Address-resolution/socket error code whose message is requested. † |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * evutil_gai_strerror ( int err )
```

**Native result:** `const char *`.

**Call shape [`evutil_gai_strerror`](../net.lm2#L11444):**

```lm2
net\event\libevent\evutil_gai_strerror(input_err)
```

**C implementation:** [evutil.c:1640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1640)

Source: [util.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-816) · [LMX adapter: net.lm2:11432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11432)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3dea7e5af079b4e8"></a>
## `evutil_getaddrinfo`

This function clones getaddrinfo for systems that don't have it. For full details, see RFC 3493, section 6.1.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nodename` | `const: @char` | Host name or textual address to resolve. † |
| `servname` | `const: @char` | Service name or numeric port text to combine with the resolved address. † |
| `hints_in` | `const: @struct_evutil_addrinfo` | Constraints on returned addresses: family, socket type, protocol and lookup flags. † |
| `res` | `@@struct_evutil_addrinfo` | Receives the linked list of matching socket addresses and protocol information. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_getaddrinfo ( const char * nodename , const char * servname , const struct evutil_addrinfo * hints_in , struct evutil_addrinfo * * res )
```

**Native result:** `int`.

**Call shape [`evutil_getaddrinfo`](../net.lm2#L11497):**

```lm2
net\event\libevent\evutil_getaddrinfo(input_nodename input_servname input_hints_in input_res)
```

<details>
<summary>Details from the library documentation</summary>

Limitations:
- When the system has no getaddrinfo, we fall back to gethostbyname_r or
gethostbyname, with their attendant issues.
- The AI_V4MAPPED and AI_ALL flags are not currently implemented.

For a nonblocking variant, see evdns_getaddrinfo.

</details>

**C implementation:** [evutil.c:1386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1386)

Source: [util.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-796) · [LMX adapter: net.lm2:11484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11484) · [util.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-808) · [LMX adapter: net.lm2:11484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11484)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c8096affd41de0e9"></a>
## `evutil_gettime_monotonic`

Query the current monotonic time from a struct evutil_monotonic_timer previously configured with evutil_configure_monotonic_time(). Monotonic time is guaranteed never to run in reverse, but is not necessarily epoch- based, or relative to any other definite point. Use it to make reliable measurements of elapsed time between events even when the system time may be changed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `timer` | `@struct_evutil_monotonic_timer` | Clock-conversion state used to obtain monotonic event-loop timestamps. † |
| `tp` | `@struct_timeval` | Receives the current monotonic time as a timeval. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_gettime_monotonic ( struct evutil_monotonic_timer * timer , struct timeval * tp )
```

**Native result:** `int`.

**Call shape [`evutil_gettime_monotonic`](../net.lm2#L15355):**

```lm2
net\event\libevent\evutil_gettime_monotonic(input_timer input_tp)
```

<details>
<summary>Details from the library documentation</summary>

It is not safe to use this funtion on the same timer from multiple
threads.

Query the current monotonic time

</details>

**C implementation:** [evutil_time.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-289)

Source: [evutil_time.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-285) · [util.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-364) · [LMX adapter: net.lm2:15343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15343) · [util.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-375) · [LMX adapter: net.lm2:15343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15343)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c6c93794ab16fb9c"></a>
## `evutil_gettimeofday`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tv` | `@struct_timeval` | Receives current wall-clock time as seconds and microseconds. † |
| `tz` | `@struct_timezone` | Legacy timezone output/context slot of the gettimeofday compatibility interface. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_gettimeofday ( struct timeval * tv , struct timezone * tz )
```

**Native result:** `int`.

**Call shape [`evutil_gettimeofday`](../net.lm2#L15367):**

```lm2
net\event\libevent\evutil_gettimeofday(input_tv input_tz)
```

**C implementation:** [evutil_time.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-72)

Source: [util.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-590) · [LMX adapter: net.lm2:15360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15360)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_83122e5f5e694a8f"></a>
## `evutil_inet_ntop`

Replacement for inet_ntop for platforms which lack it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `af` | `int` | Address family determining the IPv4 or IPv6 representation. † |
| `src` | `const: @` | Binary network address to format as text. † |
| `dst` | `@char` | Destination buffer for the textual network address. † |
| `len` | `size_t` | Capacity of the destination address-text buffer in bytes. † |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * evutil_inet_ntop ( int af , const void * src , char * dst , size_t len )
```

**Native result:** `const char *`.

**Call shape [`evutil_inet_ntop`](../net.lm2#L11830):**

```lm2
net\event\libevent\evutil_inet_ntop(input_af input_src input_dst input_len)
```

**C implementation:** [evutil.c:1897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1897)

Source: [util.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-612) · [LMX adapter: net.lm2:11818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11818) · [util.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-614) · [LMX adapter: net.lm2:11818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11818)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0f48d0187b6062ec"></a>
## `evutil_inet_pton`

Replacement for inet_pton for platforms which lack it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `af` | `int` | Address family determining the IPv4 or IPv6 representation. † |
| `src` | `const: @char` | Textual IPv4/IPv6 address to parse. † |
| `dst` | `@` | Destination for the parsed binary IP address. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_inet_pton ( int af , const char * src , void * dst )
```

**Native result:** `int`.

**Call shape [`evutil_inet_pton`](../net.lm2#L11796):**

```lm2
net\event\libevent\evutil_inet_pton(input_af input_src input_dst)
```

**C implementation:** [evutil.c:2029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-2029)

Source: [util.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-621) · [LMX adapter: net.lm2:11786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11786) · [util.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-623) · [LMX adapter: net.lm2:11786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11786)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8b3421b0ba1e7d23"></a>
## `evutil_inet_pton_scope`

Variation of inet_pton that also parses IPv6 scopes. Public for unit tests. No reason to call this directly.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `af` | `int` | Address family determining the IPv4 or IPv6 representation. † |
| `src` | `const: @char` | Textual IPv4/IPv6 address to parse. † |
| `dst` | `@` | Destination for the parsed binary IP address. † |
| `indexp` | `@uint` | Receives the interface/scope index parsed from a scoped IPv6 address. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_inet_pton_scope ( int af , const char * src , void * dst , unsigned * indexp )
```

**Native result:** `int`.

**Call shape [`evutil_inet_pton_scope`](../net.lm2#L11813):**

```lm2
net\event\libevent\evutil_inet_pton_scope(input_af input_src input_dst input_indexp)
```

**C implementation:** [evutil.c:1993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1993)

Source: [util.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-615) · [LMX adapter: net.lm2:11801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11801) · [util.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-619) · [LMX adapter: net.lm2:11801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11801)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f8e9b44e47313b35"></a>
## `evutil_make_listen_socket_ipv6only`

Set ipv6 only bind socket option to make listener work only in ipv6 sockets.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | The socket to make in ipv6only working mode |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_make_listen_socket_ipv6only ( evutil_socket_t sock )
```

**Result:** 0 on success, -1 on failure

**Call shape [`evutil_make_listen_socket_ipv6only`](../net.lm2#L11368):**

```lm2
net\event\libevent\evutil_make_listen_socket_ipv6only(input_sock)
```

<details>
<summary>Details from the library documentation</summary>

According to RFC3493 and most Linux distributions, default value for the
sockets is to work in IPv4-mapped mode. In IPv4-mapped mode, it is not possible
to bind same port from different IPv4 and IPv6 handlers.

</details>

**C implementation:** [evutil.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-395)

Source: [util.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-426) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354) · [util.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-436) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9a64732187328f5b"></a>
## `evutil_make_listen_socket_reuseable`

Do platform-specific operations to make a listener socket reusable.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | The socket to make reusable |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_make_listen_socket_reuseable ( evutil_socket_t sock )
```

**Result:** 0 on success, -1 on failure

**Call shape [`evutil_make_listen_socket_reuseable`](../net.lm2#L11375):**

```lm2
net\event\libevent\evutil_make_listen_socket_reuseable(input_sock)
```

<details>
<summary>Details from the library documentation</summary>

Specifically, we want to make sure that another program will be able
to bind this address right after we've closed the listener.

This differs from Windows's interpretation of "reusable", which
allows multiple listeners to bind the same address at the same time.

</details>

**C implementation:** [evutil.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-366)

Source: [util.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-399) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354) · [util.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-411) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a5bc77ff4ae69835"></a>
## `evutil_make_listen_socket_reuseable_port`

Do platform-specific operations to make a listener port reusable.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | The socket to make reusable |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_make_listen_socket_reuseable_port ( evutil_socket_t sock )
```

**Result:** 0 on success, -1 on failure

**Call shape [`evutil_make_listen_socket_reuseable_port`](../net.lm2#L11382):**

```lm2
net\event\libevent\evutil_make_listen_socket_reuseable_port(input_sock)
```

<details>
<summary>Details from the library documentation</summary>

Specifically, we want to make sure that multiple programs which also
set the same socket option will be able to bind, listen at the same time.

This is a feature available only to Linux 3.9+

</details>

**C implementation:** [evutil.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-381)

Source: [util.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-413) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354) · [util.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-424) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8fb5e6ab3f842be2"></a>
## `evutil_make_socket_closeonexec`

Do platform-specific operations as needed to close a socket upon a successful execution of one of the exec*() functions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | The socket to be closed |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_make_socket_closeonexec ( evutil_socket_t sock )
```

**Result:** 0 on success, -1 on failure

**Call shape [`evutil_make_socket_closeonexec`](../net.lm2#L11390):**

```lm2
net\event\libevent\evutil_make_socket_closeonexec(input_sock)
```

**C implementation:** [evutil.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-420)

Source: [util.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-438) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354) · [util.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-445) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_43587dccae11997f"></a>
## `evutil_make_socket_nonblocking`

Do platform-specific operations as needed to make a socket nonblocking.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | The socket to make nonblocking |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_make_socket_nonblocking ( evutil_socket_t sock )
```

**Result:** 0 on success, -1 on failure

**Call shape [`evutil_make_socket_nonblocking`](../net.lm2#L11397):**

```lm2
net\event\libevent\evutil_make_socket_nonblocking(input_sock)
```

<a id="worked-capi_43587dccae11997f"></a>
**LMX example · `evutil_make_socket_nonblocking`**

Check whether `evutil_make_socket_nonblocking` succeeded.

```lm2
int:
    status := net\event\libevent\evutil_make_socket_nonblocking(sock)
    succeeded := status = 0
```

Success gives 1. On failure `status` retains the original diagnostic code.

**C implementation:** [evutil.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-319)

Source: [util.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-391) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354) · [util.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-397) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3cad4869ac051a72"></a>
## `evutil_make_tcp_listen_socket_deferred`

Do platform-specific operations, if possible, to make a tcp listener socket defer accept()s until there is data to read.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | The listening socket to to make deferred |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_make_tcp_listen_socket_deferred ( evutil_socket_t sock )
```

**Result:** 0 on success (whether the operation is supported or not),
-1 on failure

**Call shape [`evutil_make_tcp_listen_socket_deferred`](../net.lm2#L11405):**

```lm2
net\event\libevent\evutil_make_tcp_listen_socket_deferred(input_sock)
```

<details>
<summary>Details from the library documentation</summary>

Not all platforms support this.  You don't want to do this for every
listener socket: only the ones that implement a protocol where the
client transmits before the server needs to respond.

</details>

**C implementation:** [evutil.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-406)

Source: [util.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-458) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354) · [util.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-470) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6a2a7b1ac1a381df"></a>
## `evutil_monotonic_timer_free`

Free a struct evutil_monotonic_timer that was allocated using evutil_monotonic_timer_new().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `timer` | `@struct_evutil_monotonic_timer` | Clock-conversion state used to obtain monotonic event-loop timestamps. † |

```c
EVENT2_EXPORT_SYMBOL void evutil_monotonic_timer_free ( struct evutil_monotonic_timer * timer )
```

**Native result:** `void`.

**Call shape [`evutil_monotonic_timer_free`](../net.lm2#L16913):**

```lm2
net\event\libevent\evutil_monotonic_timer_free(input_timer)
```

<details>
<summary>Details from the library documentation</summary>

Free a struct evutil_monotonic_timer

</details>

**C implementation:** [evutil_time.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-268)

Source: [evutil_time.c:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-264) · [util.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-351) · [LMX adapter: net.lm2:16907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16907) · [util.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-355) · [LMX adapter: net.lm2:16907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-16907)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_398bde009c88750d"></a>
## `evutil_monotonic_timer_new`

Allocate a new struct evutil_monotonic_timer for use with the evutil_configure_monotonic_time() and evutil_gettime_monotonic() functions. You must configure the timer with evutil_configure_monotonic_time() before using it.

### Arguments

No arguments.

**LMX result type:** `@struct_evutil_monotonic_timer`.

```c
EVENT2_EXPORT_SYMBOL struct evutil_monotonic_timer * evutil_monotonic_timer_new ( void )
```

**Native result:** `struct evutil_monotonic_timer *`.

**Call shape [`evutil_monotonic_timer_new`](../net.lm2#L15588):**

```lm2
net\event\libevent\evutil_monotonic_timer_new()
```

<details>
<summary>Details from the library documentation</summary>

Allocate a new struct evutil_monotonic_timer

</details>

**C implementation:** [evutil_time.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-251)

Source: [evutil_time.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=en#line-247) · [util.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-343) · [LMX adapter: net.lm2:15580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15580) · [util.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-349) · [LMX adapter: net.lm2:15580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15580)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_581fac0b0e0521b3"></a>
## `evutil_parse_sockaddr_port`

Parse an IPv4 or IPv6 address, with optional port, from a string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | The string to parse. |
| `out` | `@struct_sockaddr` | A struct sockaddr to hold the result.  This should probably be a struct sockaddr_storage. |
| `outlen` | `@int` | A pointer to the number of bytes that that 'out' can safely hold.  Set to the number of bytes used in 'out' on success. |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_parse_sockaddr_port ( const char * str , struct sockaddr * out , int * outlen )
```

**Result:** -1 if the address is not well-formed, if the port is out of range,
or if out is not large enough to hold the result.  Otherwise returns
0 on success.

**Call shape [`evutil_parse_sockaddr_port`](../net.lm2#L11656):**

```lm2
net\event\libevent\evutil_parse_sockaddr_port(input_str input_out input_outlen)
```

<a id="worked-capi_581fac0b0e0521b3"></a>
**LMX example · `evutil_parse_sockaddr_port`**

Check whether `evutil_parse_sockaddr_port` succeeded.

```lm2
int:
    status := net\event\libevent\evutil_parse_sockaddr_port(str givenOut outlen)
    succeeded := status = 0
```

Success gives 1. On failure `status` retains the original diagnostic code.

<details>
<summary>Details from the library documentation</summary>

Recognized formats are:
- [IPv6Address]:port
- [IPv6Address]
- IPv6Address
- IPv4Address:port
- IPv4Address

If no port is specified, the port in the output is set to 0.

</details>

**C implementation:** [evutil.c:2141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-2141)

Source: [util.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-626) · [LMX adapter: net.lm2:11642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11642) · [util.h:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-647) · [LMX adapter: net.lm2:11642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11642)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2d53deee1c94b84f"></a>
## `evutil_secure_rng_add_bytes`

Seed the random number generator with extra random bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dat` | `const: @char` | a buffer full of a strong source of random numbers |
| `datlen` | `size_t` | the number of bytes to read from datlen |

```c
EVENT2_EXPORT_SYMBOL void evutil_secure_rng_add_bytes ( const char * dat , size_t datlen )
```

**Native result:** `void`.

**Call shape [`evutil_secure_rng_add_bytes`](../net.lm2#L11668):**

```lm2
net\event\libevent\evutil_secure_rng_add_bytes(input_dat input_datlen)
```

<details>
<summary>Details from the library documentation</summary>

You should almost never need to call this function; it should be
sufficient to invoke evutil_secure_rng_init(), or let Libevent take
care of calling evutil_secure_rng_init() on its own.

If you call this function as a _replacement_ for the regular
entropy sources, then you need to be sure that your input
contains a fairly large amount of strong entropy.  Doing so is
notoriously hard: most people who try get it wrong.  Watch out!

</details>

**C implementation:** [evutil_rand.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=en#line-195)

Source: [util.h:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-866) · [LMX adapter: net.lm2:11661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11661) · [util.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-881) · [LMX adapter: net.lm2:11661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11661)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7ea7fc027bff4e9c"></a>
## `evutil_secure_rng_get_bytes`

Generate n bytes of secure pseudorandom data, and store them in buf.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@` | Destination for cryptographically secure random bytes. † |
| `n` | `size_t` | Number of random bytes to produce. † |

```c
EVENT2_EXPORT_SYMBOL void evutil_secure_rng_get_bytes ( void * buf , size_t n )
```

**Native result:** `void`.

**Call shape [`evutil_secure_rng_get_bytes`](../net.lm2#L11958):**

```lm2
net\event\libevent\evutil_secure_rng_get_bytes(input_buf input_n)
```

<a id="worked-capi_7ea7fc027bff4e9c"></a>
**LMX example · `evutil_secure_rng_get_bytes`**

Count calls to `evutil_secure_rng_get_bytes` while processing the next item.

```lm2
if: hasItem
    net\event\libevent\evutil_secure_rng_get_bytes(buf n)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

<details>
<summary>Details from the library documentation</summary>

Current versions of Libevent use an ARC4-based random number generator,
seeded using the platform's entropy source (/dev/urandom on Unix-like
systems; CryptGenRandom on Windows).  This is not actually as secure as it
should be: ARC4 is a pretty lousy cipher, and the current implementation
provides only rudimentary prediction- and backtracking-resistance.  Don't
use this for serious cryptographic applications.

</details>

**C implementation:** [evutil_rand.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=en#line-188)

Source: [util.h:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-818) · [LMX adapter: net.lm2:11951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11951) · [util.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-828) · [LMX adapter: net.lm2:11951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11951)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6ce38afd1989eccb"></a>
## `evutil_secure_rng_init`

Seed the secure random number generator if needed, and return 0 on success or -1 on failure.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_secure_rng_init ( void )
```

**Native result:** `int`.

**Call shape [`evutil_secure_rng_init`](../net.lm2#L15507):**

```lm2
net\event\libevent\evutil_secure_rng_init()
```

<details>
<summary>Details from the library documentation</summary>

It is okay to call this function more than once; it will still return
0 if the RNG has been successfully seeded and -1 if it can't be
seeded.

Ordinarily you don't need to call this function from your own code;
Libevent will seed the RNG itself the first time it needs good random
numbers.  You only need to call it if (a) you want to double-check
that one of the seeding methods did succeed, or (b) you plan to drop
the capability to seed (by chrooting, or dropping capabilities, or
whatever), and you want to make sure that seeding happens before your
program loses the ability to do it.

</details>

**C implementation — source variants:** [evutil_rand.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=en#line-53) · [evutil_rand.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=en#line-169)

Source: [util.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-830) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446) · [util.h:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-847) · [LMX adapter: net.lm2:15446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15446)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_57a86b6e7f97c3ea"></a>
## `evutil_secure_rng_set_urandom_device_file`

Set a filename to use in place of /dev/urandom for seeding the secure PRNG. Return 0 on success, -1 on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fname` | `@char` | Random-device path used as an entropy source. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_secure_rng_set_urandom_device_file ( char * fname )
```

**Native result:** `int`.

**Call shape [`evutil_secure_rng_set_urandom_device_file`](../net.lm2#L15662):**

```lm2
net\event\libevent\evutil_secure_rng_set_urandom_device_file(input_fname)
```

<details>
<summary>Details from the library documentation</summary>

Call this function BEFORE calling any other initialization or RNG
functions.

(This string will _NOT_ be copied internally. Do not free it while any
user of the secure RNG might be running. Don't pass anything other than a
real /dev/...random device file here, or you might lose security.)

This API is unstable, and might change in a future libevent version.

This file has our secure PRNG code.  On platforms that have arc4random(),
we just use that.  Otherwise, we include arc4random.c as a bunch of static
functions, and wrap it lightly.  We don't expose the arc4random*() APIs
because A) they aren't in our namespace, and B) it's not nice to name your
APIs after their implementations.  We keep them in a separate file
so that other people can rip it out and use it for whatever.

</details>

**C implementation — source variants:** [evutil_rand.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=en#line-47) · [evutil_rand.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=en#line-158)

Source: [evutil_rand.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=en#line-27) · [util.h:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-849) · [LMX adapter: net.lm2:15656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15656) · [util.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-863) · [LMX adapter: net.lm2:15656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15656)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ea967dcaf7a05d6e"></a>
## `evutil_snprintf`

Replacement for snprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | Destination buffer for formatted text. † |
| `buflen` | `size_t` | Length or extent of the data referenced by `buf`. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_snprintf ( char * buf , size_t buflen , const char * format , ... ) __attribute__ ( ( format ( printf , 3 , 4 ) ) )
```

**Native result:** `int`.

**Call form `evutil_snprintf`:** variadic arguments require a finite typed specialization

**C implementation:** [evutil.c:1859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1859)

Source: [util.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-593) · [LMX description: network_extra_libevent.lmx:629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_libevent.lmx&lang=en#line-629) · [util.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-597) · [LMX description: network_extra_libevent.lmx:629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_libevent.lmx&lang=en#line-629)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_24c991a7dcfeb968"></a>
## `evutil_sockaddr_cmp`

Compare two sockaddrs; return 0 if they are equal, or less than 0 if sa1 preceeds sa2, or greater than 0 if sa1 follows sa2. If include_port is true, consider the port as well as the address. Only implemented for AF_INET and AF_INET6 addresses. The ordering is not guaranteed to remain the same between Libevent versions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sa1` | `const: @struct_sockaddr` | One of the socket addresses to compare. † |
| `sa2` | `const: @struct_sockaddr` | One of the socket addresses to compare. † |
| `include_port` | `int` | Whether socket ports participate in address comparison. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_sockaddr_cmp ( const struct sockaddr * sa1 , const struct sockaddr * sa2 , int include_port )
```

**Native result:** `int`.

**Call shape [`evutil_sockaddr_cmp`](../net.lm2#L12098):**

```lm2
net\event\libevent\evutil_sockaddr_cmp(input_sa1 input_sa2 input_include_port)
```

**C implementation:** [evutil.c:2277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-2277)

Source: [util.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-649) · [LMX adapter: net.lm2:12087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12087) · [util.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-655) · [LMX adapter: net.lm2:12087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-12087)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_104a259a0f8c50d3"></a>
## `evutil_socket_error_to_string`

Convert a socket error to a string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `errcode` | `int` | Address-resolution/socket error code whose message is requested. † |

**LMX result type:** `const: @char`.

```c
EVENT2_EXPORT_SYMBOL const char * evutil_socket_error_to_string ( int errcode )
```

**Native result:** `const char *`.

**Call shape [`evutil_socket_error_to_string`](../net.lm2#L11454):**

```lm2
net\event\libevent\evutil_socket_error_to_string(input_errcode)
```

<details>
<summary>Details from the library documentation</summary>

Equivalent to strerror, but for windows socket errors.

</details>

**C implementation:** [evutil.c:1758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1758)

Source: [evutil.c:1756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1756) · [util.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-481) · [LMX adapter: net.lm2:11448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11448) · [util.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-483) · [LMX adapter: net.lm2:11448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11448)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6777fe67208c8787"></a>
## `evutil_socket_geterror`

Return the most recent socket error to occur on sock.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | Socket descriptor on which the network operation is performed. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_socket_geterror ( evutil_socket_t sock )
```

**Native result:** `int`.

**Call shape [`evutil_socket_geterror`](../net.lm2#L11411):**

```lm2
net\event\libevent\evutil_socket_geterror(input_sock)
```

<a id="worked-capi_6777fe67208c8787"></a>
**LMX example · `evutil_socket_geterror`**

Compare the result of `evutil_socket_geterror` with a reference value `expected` of the same type.

```lm2
int:
    observed := net\event\libevent\evutil_socket_geterror(sock)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [evutil.c:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-526)

Source: [util.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-478) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354) · [util.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-480) · [LMX adapter: net.lm2:11354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11354)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0bf5b85169b3abda"></a>
## `evutil_socketpair`

Create two new sockets that are connected to each other.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `int` | Address family of the connected socket pair. † |
| `type` | `int` | Socket communication type requested for the pair. † |
| `protocol` | `int` | Protocol number for the connected socket pair. † |
| `sv` | `@[]evutil_socket_t` | Two-element destination array receiving the connected socket descriptors. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_socketpair ( int d , int type , int protocol , evutil_socket_t sv [ 2 ] )
```

**Native result:** `int`.

**Call shape [`evutil_socketpair`](../net.lm2#L11863):**

```lm2
net\event\libevent\evutil_socketpair(input_d input_type input_protocol input_sv)
```

<details>
<summary>Details from the library documentation</summary>

On Unix, this simply calls socketpair().  On Windows, it uses the
loopback network interface on 127.0.0.1, and only
AF_INET,SOCK_STREAM are supported.

(This may fail on some Windows hosts where firewall software has cleverly
decided to keep 127.0.0.1 from talking to itself.)

Parameters and return values are as for socketpair()

</details>

**C implementation:** [evutil.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-203)

Source: [util.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-378) · [LMX adapter: net.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11853) · [util.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-390) · [LMX adapter: net.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11853)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b0a116c36fc022a4"></a>
## `evutil_strtoll`

Parse a 64-bit value from a string. Arguments are as for strtol.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Textual integer to parse. † |
| `endptr` | `@@char` | Receives the position after the parsed integer text. † |
| `base` | `int` | Radix of the textual integer. † |

**LMX result type:** `ev_int64_t`.

```c
EVENT2_EXPORT_SYMBOL ev_int64_t evutil_strtoll ( const char * s , char * * endptr , int base )
```

**Native result:** `ev_int64_t`.

**Call shape [`evutil_strtoll`](../net.lm2#L11615):**

```lm2
net\event\libevent\evutil_strtoll(input_s input_endptr input_base)
```

**C implementation:** [evutil.c:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-465)

Source: [util.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-580) · [LMX adapter: net.lm2:11605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11605) · [util.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-582) · [LMX adapter: net.lm2:11605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11605)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b363b678e23e8c46"></a>
## `evutil_vsnprintf`

Replacement for vsnprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | Destination buffer for formatted text. † |
| `buflen` | `size_t` | Length or extent of the data referenced by `buf`. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_vsnprintf ( char * buf , size_t buflen , const char * format , va_list ap ) __attribute__ ( ( format ( printf , 3 , 0 ) ) )
```

**Native result:** `int`.

**Call shape [`evutil_vsnprintf`](../net.lm2#L11993):**

```lm2
net\event\libevent\evutil_vsnprintf(input_buf input_buflen input_format input_ap)
```

**C implementation:** [evutil.c:1870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=en#line-1870)

Source: [util.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-602) · [LMX adapter: net.lm2:11980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11980) · [util.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Futil.h&lang=en#line-606) · [LMX adapter: net.lm2:11980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-11980)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)


<a id="method-capi_713545821f884f86"></a>
## `libevent_global_shutdown`

Release up all globally-allocated resources allocated by Libevent.

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL void libevent_global_shutdown ( void )
```

**Native result:** `void`.

**Call shape [`libevent_global_shutdown`](../net.lm2#L15639):**

```lm2
net\event\libevent\libevent_global_shutdown()
```

<details>
<summary>Details from the library documentation</summary>

This function does not free developer-controlled resources like
event_bases, events, bufferevents, listeners, and so on.  It only releases
resources like global locks that there is no other way to free.

It is not actually necessary to call this function before exit: every
resource that it frees would be released anyway on exit.  It mainly exists
so that resource-leak debugging tools don't see Libevent as holding
resources at exit.

You should only call this function when no other Libevent functions will
be invoked -- e.g., when cleanly exiting a program.

</details>

**C implementation:** [event.c:3946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=en#line-3946)

Source: [event.h:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1651) · [LMX adapter: net.lm2:15600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600) · [event.h:1666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fevent.h&lang=en#line-1666) · [LMX adapter: net.lm2:15600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-15600)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: libevent](https://github.com/libevent/libevent)
