# network_extra:libevent — method reference

Pinned source version: `2.1.13-stable`. License: BSD-3-Clause and retained per-file ISC/BSD notices.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_4df48167934c523d"></a>
## `bufferevent_add_to_rate_limit_group`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |
| `g` | `struct bufferevent_rate_limit_group *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_add_to_rate_limit_group ( struct bufferevent * bev , struct bufferevent_rate_limit_group * g )
```

Add 'bev' to the list of bufferevents whose aggregate reading and writing is restricted by 'g'. If 'g' is NULL, remove 'bev' from its current group.

A bufferevent may belong to no more than one rate-limit group at a time.
If 'bev' is already a member of a group, it will be removed from its old
group before being added to 'g'.

Return 0 on success and -1 on failure.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_add_to_rate_limit_group(bev := input_bev; g := input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L869) · [bufferevent.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L880)


<a id="method-capi_63079a6cc73f92cf"></a>
## `bufferevent_base_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | an event_base returned by event_init() |
| `bufev` | `struct bufferevent *` | a bufferevent struct returned by bufferevent_new() or bufferevent_socket_new() |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_base_set ( struct event_base * base , struct bufferevent * bufev )
```

Assign a bufferevent to a specific event_base.

NOTE that only socket bufferevents support this function.

XXXX Should non-socket bufferevents support this?

**Result:** 0 if successful, or -1 if an error occurred

see: bufferevent_new()

**Call shape:**

```lm2
net\event\libevent\bufferevent_base_set(base := input_base; bufev := input_bufev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent_sock.c:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_sock.c#L676) · [bufferevent.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L256) · [bufferevent.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L268)


<a id="method-capi_231dd8c497b2bede"></a>
## `bufferevent_decref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent to decrement the refcount on |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_decref ( struct bufferevent * bufev )
```

Public interface to manually decrement the reference count of a bufferevent

Warning: make sure you know what you're doing. This is mainly used in
conjunction with bufferevent_incref(). This will free up all data associated
with a bufferevent if the reference count hits 0.

**Result:** 1 if the bufferevent was freed, otherwise 0 (still referenced)

**Call shape:**

```lm2
net\event\libevent\bufferevent_decref(bufev := input_bufev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L580) · [bufferevent.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L592)


<a id="method-capi_e0a4b18718b9785b"></a>
## `bufferevent_decrement_read_limit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |
| `decr` | `ev_ssize_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_decrement_read_limit ( struct bufferevent * bev , ev_ssize_t decr )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_decrement_read_limit(bev := input_bev; decr := input_decr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L957) · [bufferevent.h:972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L972)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d4cf0fa02e4a793e"></a>
## `bufferevent_decrement_write_limit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |
| `decr` | `ev_ssize_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_decrement_write_limit ( struct bufferevent * bev , ev_ssize_t decr )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_decrement_write_limit(bev := input_bev; decr := input_decr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L974)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eb21bc36692ce9ad"></a>
## `bufferevent_disable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent to be disabled |
| `event` | `short` | any combination of EV_READ \| EV_WRITE. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_disable ( struct bufferevent * bufev , short event )
```

Disable a bufferevent.

**Result:** 0 if successful, or -1 if an error occurred

see: bufferevent_enable()

**Call shape:**

```lm2
net\event\libevent\bufferevent_disable(bufev := input_bufev; event := input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L465) · [bufferevent.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L474)


<a id="method-capi_5235980c9a2d842b"></a>
## `bufferevent_enable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent to be enabled |
| `event` | `short` | any combination of EV_READ \| EV_WRITE. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_enable ( struct bufferevent * bufev , short event )
```

Enable a bufferevent.

**Result:** 0 if successful, or -1 if an error occurred

see: bufferevent_disable()

**Call shape:**

```lm2
net\event\libevent\bufferevent_enable(bufev := input_bufev; event := input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L454) · [bufferevent.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L463)


<a id="method-capi_9bead9ae0eb671e6"></a>
## `bufferevent_filter_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `underlying` | `struct bufferevent *` | the underlying bufferevent. |
| `input_filter` | `bufferevent_filter_cb` | The filter to apply to data we read from the underlying bufferevent |
| `output_filter` | `bufferevent_filter_cb` | The filer to apply to data we write to the underlying bufferevent |
| `options` | `int` | A bitfield of bufferevent options. |
| `free_context` | `void ( * ) ( void * )` | A function to use to free the filter context when this bufferevent is freed. |
| `ctx` | `void *` | A context pointer to pass to the filter functions. |

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_filter_new ( struct bufferevent * underlying , bufferevent_filter_cb input_filter , bufferevent_filter_cb output_filter , int options , void ( * free_context ) ( void * ) , void * ctx )
```

Allocate a new filtering bufferevent on top of an existing bufferevent.

**Native result:** `struct bufferevent *`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_filter_new(underlying := input_underlying; input_filter := input_input_filter; output_filter := input_output_filter; options := input_options; free_context := input_free_context; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L707) · [bufferevent.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L722)


<a id="method-capi_d603913774b76fe3"></a>
## `bufferevent_flush`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent object |
| `iotype` | `short` | either EV_READ or EV_WRITE or both. |
| `mode` | `enum bufferevent_flush_mode` | either BEV_NORMAL or BEV_FLUSH or BEV_FINISHED |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_flush ( struct bufferevent * bufev , short iotype , enum bufferevent_flush_mode mode )
```

Triggers the bufferevent to produce more data if possible.

**Result:** -1 on failure, 0 if no data was produces, 1 if data was produced

**Call shape:**

```lm2
net\event\libevent\bufferevent_flush(bufev := input_bufev; iotype := input_iotype; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L609) · [bufferevent.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L618)


<a id="method-capi_c775bc31b21defff"></a>
## `bufferevent_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent structure to be freed. |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_free ( struct bufferevent * bufev )
```

Deallocate the storage associated with a bufferevent structure.

If there is pending data to write on the bufferevent, it probably won't be
flushed before the bufferevent is freed.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_free(bufev := input_bufev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L296) · [bufferevent.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L305)


<a id="method-capi_b0b92b2fa37a2319"></a>
## `bufferevent_get_base`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct event_base * bufferevent_get_base ( struct bufferevent * bev )
```

Return the event_base used by a bufferevent

**Native result:** `struct event_base *`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_get_base(bev := input_bev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L270) · [bufferevent.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L274)


<a id="method-capi_09ca7f1d93ba06fa"></a>
## `bufferevent_get_enabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent to inspect |

```c
EVENT2_EXPORT_SYMBOL short bufferevent_get_enabled ( struct bufferevent * bufev )
```

Return the events that are enabled on a given bufferevent.

**Result:** A combination of EV_READ | EV_WRITE

**Call shape:**

```lm2
net\event\libevent\bufferevent_get_enabled(bufev := input_bufev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L476) · [bufferevent.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L483)


<a id="method-capi_145f0c07779ef50b"></a>
## `bufferevent_get_input`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent from which to get the evbuffer |

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * bufferevent_get_input ( struct bufferevent * bufev )
```

Returns the input buffer.

The user MUST NOT set the callback on this buffer.

**Result:** the evbuffer object for the input buffer

**Call shape:**

```lm2
net\event\libevent\bufferevent_get_input(bufev := input_bufev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L427) · [bufferevent.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L437)


<a id="method-capi_9ad3412f6cb97319"></a>
## `bufferevent_get_max_single_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_max_single_read ( struct bufferevent * bev )
```

Get the current size limit for single read operation.

**Native result:** `ev_ssize_t`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_get_max_single_read(bev := input_bev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L907) · [bufferevent.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L909)


<a id="method-capi_cc42169eb1ca6d58"></a>
## `bufferevent_get_max_single_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_max_single_write ( struct bufferevent * bev )
```

Get the current size limit for single write operation.

**Native result:** `ev_ssize_t`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_get_max_single_write(bev := input_bev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L911) · [bufferevent.h:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L913)


<a id="method-capi_288c3718784a0513"></a>
## `bufferevent_get_max_to_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_max_to_read ( struct bufferevent * bev )
```

**Native result:** `ev_ssize_t`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_get_max_to_read(bev := input_bev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L933)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2cc847475b14e168"></a>
## `bufferevent_get_max_to_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_max_to_write ( struct bufferevent * bev )
```

**Native result:** `ev_ssize_t`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_get_max_to_write(bev := input_bev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L935)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6e5f080e43b1b99a"></a>
## `bufferevent_get_openssl_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL unsigned long bufferevent_get_openssl_error ( struct bufferevent * bev )
```

Return the most recent OpenSSL error reported on an SSL bufferevent.

**Native result:** `unsigned long`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_get_openssl_error(bev := input_bev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent_ssl.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L124) · [bufferevent_ssl.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L126)


<a id="method-capi_c8f682a6417e9807"></a>
## `bufferevent_get_output`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent from which to get the evbuffer |

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * bufferevent_get_output ( struct bufferevent * bufev )
```

Returns the output buffer.

The user MUST NOT set the callback on this buffer.

When filters are being used, the filters need to be manually
triggered if the output buffer was manipulated.

**Result:** the evbuffer object for the output buffer

**Call shape:**

```lm2
net\event\libevent\bufferevent_get_output(bufev := input_bufev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L439) · [bufferevent.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L452)


<a id="method-capi_938ebc88556700c2"></a>
## `bufferevent_get_priority`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `const struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_get_priority ( const struct bufferevent * bufev )
```

Return the priority of a bufferevent.

Only supported for socket bufferevents

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_get_priority(bufev := input_bufev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L288) · [bufferevent.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L294)


<a id="method-capi_9dfc9d9b9482b5f5"></a>
## `bufferevent_get_read_limit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_read_limit ( struct bufferevent * bev )
```

Mostly you don't want to use this function from inside libevent; bufferevent_get_read_max_() is more likely what you want

**Native result:** `ev_ssize_t`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_get_read_limit(bev := input_bev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent_ratelim.c:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L816) · [bufferevent.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L915) · [bufferevent.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L927)


<a id="method-capi_18aef42f2e592723"></a>
## `bufferevent_get_token_bucket_cfg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `const struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const struct ev_token_bucket_cfg * bufferevent_get_token_bucket_cfg ( const struct bufferevent * bev )
```

**Native result:** `const struct ev_token_bucket_cfg *`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_get_token_bucket_cfg(bev := input_bev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L938)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8c88fb34c150bcf1"></a>
## `bufferevent_get_underlying`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_get_underlying ( struct bufferevent * bufev )
```

Returns the underlying bufferevent associated with a bufferevent (if the bufferevent is a wrapper), or NULL if there is no underlying bufferevent.

**Native result:** `struct bufferevent *`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_get_underlying(bufev := input_bufev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L365) · [bufferevent.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L370)


<a id="method-capi_f8bf0b727d8709ac"></a>
## `bufferevent_get_write_limit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_write_limit ( struct bufferevent * bev )
```

Mostly you don't want to use this function from inside libevent; bufferevent_get_write_max_() is more likely what you want

**Native result:** `ev_ssize_t`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_get_write_limit(bev := input_bev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent_ratelim.c:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L835) · [bufferevent.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L929)


<a id="method-capi_ffccff559e52d5d3"></a>
## `bufferevent_getcb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent to examine. |
| `readcb_ptr` | `bufferevent_data_cb *` | if readcb_ptr is nonnull, *readcb_ptr is set to the current read callback for the bufferevent. |
| `writecb_ptr` | `bufferevent_data_cb *` | if writecb_ptr is nonnull, *writecb_ptr is set to the current write callback for the bufferevent. |
| `eventcb_ptr` | `bufferevent_event_cb *` | if eventcb_ptr is nonnull, *eventcb_ptr is set to the current event callback for the bufferevent. |
| `cbarg_ptr` | `void * *` | if cbarg_ptr is nonnull, *cbarg_ptr is set to the current callback argument for the bufferevent. |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_getcb ( struct bufferevent * bufev , bufferevent_data_cb * readcb_ptr , bufferevent_data_cb * writecb_ptr , bufferevent_event_cb * eventcb_ptr , void * * cbarg_ptr )
```

Retrieves the callbacks for a bufferevent.

**Native result:** `void`.

see: buffervent_setcb()

**Call shape:**

```lm2
net\event\libevent\bufferevent_getcb(bufev := input_bufev; readcb_ptr := input_readcb_ptr; writecb_ptr := input_writecb_ptr; eventcb_ptr := input_eventcb_ptr; cbarg_ptr := input_cbarg_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L327) · [bufferevent.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L342)


<a id="method-capi_3f7450a88cd6114f"></a>
## `bufferevent_getfd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL evutil_socket_t bufferevent_getfd ( struct bufferevent * bufev )
```

Returns the file descriptor associated with a bufferevent, or -1 if no file descriptor is associated with the bufferevent.

**Native result:** `evutil_socket_t`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_getfd(bufev := input_bufev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L358) · [bufferevent.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L363)


<a id="method-capi_abf062d82d39df6d"></a>
## `bufferevent_getwatermark`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent to be examined |
| `events` | `short` | EV_READ or EV_WRITE |
| `lowmark` | `size_t *` | receives the lower watermark if not NULL |
| `highmark` | `size_t *` | receives the high watermark if not NULL |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_getwatermark ( struct bufferevent * bufev , short events , size_t * lowmark , size_t * highmark )
```

Retrieves the watermarks for read or write events. Returns non-zero if events contains not only EV_READ or EV_WRITE. Returns zero if events equal EV_READ or EV_WRITE

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_getwatermark(bufev := input_bufev; events := input_events; lowmark := input_lowmark; highmark := input_highmark)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L540) · [bufferevent.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L551)


<a id="method-capi_c0ec99ec19cb6454"></a>
## `bufferevent_incref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent to increase the refcount on |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_incref ( struct bufferevent * bufev )
```

Public interface to manually increase the reference count of a bufferevent this is useful in situations where a user may reference the bufferevent somewhere else (unknown to libevent)

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_incref(bufev := input_bufev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L569) · [bufferevent.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L578)


<a id="method-capi_f2aca39eb986df91"></a>
## `bufferevent_lock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_lock ( struct bufferevent * bufev )
```

Acquire the lock on a bufferevent. Has no effect if locking was not enabled with BEV_OPT_THREADSAFE.

For use by user programs only; internally, we should be calling
either bufferevent_incref_and_lock_(), or BEV_LOCK.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_lock(bufev := input_bufev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.c:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent.c#L1024) · [bufferevent.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L554) · [bufferevent.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L559)


<a id="method-capi_b5c49ff44eb2cf5e"></a>
## `bufferevent_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fd` | `evutil_socket_t` | the file descriptor from which data is read and written to. This file descriptor is not allowed to be a pipe(2). |
| `readcb` | `evbuffercb` | callback to invoke when there is data to be read, or NULL if no callback is desired |
| `writecb` | `evbuffercb` | callback to invoke when the file descriptor is ready for writing, or NULL if no callback is desired |
| `errorcb` | `everrorcb` | callback to invoke when there is an error on the file descriptor |
| `cbarg` | `void *` | an argument that will be supplied to each of the callbacks (readcb, writecb, and errorcb) |

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_new ( evutil_socket_t fd , evbuffercb readcb , evbuffercb writecb , everrorcb errorcb , void * cbarg )
```

Create a new bufferevent for an fd.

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

**Result:** a pointer to a newly allocated bufferevent struct, or NULL if an
error occurred

deprecated: This function is deprecated because it uses the current
event base, and as such can be error prone for multithreaded programs.
Use bufferevent_socket_new() instead.

see: bufferevent_base_set(), bufferevent_free()

**Call shape:**

```lm2
net\event\libevent\bufferevent_new(fd := input_fd; readcb := input_readcb; writecb := input_writecb; errorcb := input_errorcb; cbarg := input_cbarg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent_compat.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_compat.h#L36) · [bufferevent_compat.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_compat.h#L78)


<a id="method-capi_b4b139712bbbdbb8"></a>
## `bufferevent_openssl_filter_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | An event_base to use to detect reading and writing.  It must also be the base for the underlying bufferevent. |
| `underlying` | `struct bufferevent *` | A socket to use for this SSL |
| `ssl` | `struct ssl_st *` | A SSL* object from openssl. |
| `state` | `enum bufferevent_ssl_state` | The current state of the SSL connection |
| `options` | `int` | One or more bufferevent_options |

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_openssl_filter_new ( struct event_base * base , struct bufferevent * underlying , struct ssl_st * ssl , enum bufferevent_ssl_state state , int options )
```

Create a new SSL bufferevent to send its data over another bufferevent.

**Result:** A new bufferevent on success, or NULL on failure

**Call shape:**

```lm2
net\event\libevent\bufferevent_openssl_filter_new(base := input_base; underlying := input_underlying; ssl := input_ssl; state := input_state; options := input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent_ssl.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L56) · [bufferevent_ssl.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L69)


<a id="method-capi_39a3f257e34dbd57"></a>
## `bufferevent_openssl_get_allow_dirty_shutdown`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_openssl_get_allow_dirty_shutdown ( struct bufferevent * bev )
```

Control how to report dirty SSL shutdowns.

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

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_openssl_get_allow_dirty_shutdown(bev := input_bev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent_ssl.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L93) · [bufferevent_ssl.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L110)


<a id="method-capi_cb8dd7f1d0e8c25e"></a>
## `bufferevent_openssl_get_ssl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct ssl_st * bufferevent_openssl_get_ssl ( struct bufferevent * bufev )
```

Return the underlying openssl SSL * object for an SSL bufferevent.

**Native result:** `struct ssl_st *`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_openssl_get_ssl(bufev := input_bufev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent_ssl.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L115) · [bufferevent_ssl.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L118)


<a id="method-capi_706283a598bf318c"></a>
## `bufferevent_openssl_set_allow_dirty_shutdown`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |
| `allow_dirty_shutdown` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_openssl_set_allow_dirty_shutdown ( struct bufferevent * bev , int allow_dirty_shutdown )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_openssl_set_allow_dirty_shutdown(bev := input_bev; allow_dirty_shutdown := input_allow_dirty_shutdown)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent_ssl.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L112)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f7092a1ab731d29a"></a>
## `bufferevent_openssl_socket_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | An event_base to use to detect reading and writing |
| `fd` | `evutil_socket_t` | A socket to use for this SSL |
| `ssl` | `struct ssl_st *` | A SSL* object from openssl. |
| `state` | `enum bufferevent_ssl_state` | The current state of the SSL connection |
| `options` | `int` | One or more bufferevent_options |

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_openssl_socket_new ( struct event_base * base , evutil_socket_t fd , struct ssl_st * ssl , enum bufferevent_ssl_state state , int options )
```

Create a new SSL bufferevent to send its data over an SSL * on a socket.

**Result:** A new bufferevent on success, or NULL on failure.

**Call shape:**

```lm2
net\event\libevent\bufferevent_openssl_socket_new(base := input_base; fd := input_fd; ssl := input_ssl; state := input_state; options := input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent_ssl.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L75) · [bufferevent_ssl.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L87)


<a id="method-capi_6736d7c14271b3c2"></a>
## `bufferevent_pair_get_partner`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_pair_get_partner ( struct bufferevent * bev )
```

Given one bufferevent returned by bufferevent_pair_new(), returns the other one if it still exists. Otherwise returns NULL.

**Native result:** `struct bufferevent *`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_pair_get_partner(bev := input_bev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L744) · [bufferevent.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L749)


<a id="method-capi_d20dd404394b1e79"></a>
## `bufferevent_pair_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | The event base to associate with the socketpair. |
| `options` | `int` | A set of options for this bufferevent |
| `pair` | `struct bufferevent * [ 2 ]` | A pointer to an array to hold the two new bufferevent objects. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_pair_new ( struct event_base * base , int options , struct bufferevent * pair [ 2 ] )
```

Allocate a pair of linked bufferevents. The bufferevents behave as would two bufferevent_sock instances connected to opposite ends of a socketpair(), except that no internal socketpair is allocated.

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\bufferevent_pair_new(base := input_base; options := input_options; pair := input_pair)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L730) · [bufferevent.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L741)


<a id="method-capi_eeec07cfb0a8e9e3"></a>
## `bufferevent_priority_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | a bufferevent struct |
| `pri` | `int` | the priority to be assigned |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_priority_set ( struct bufferevent * bufev , int pri )
```

Assign a priority to a bufferevent.

Only supported for socket bufferevents.

XXXX Should non-socket bufferevents support this?

**Result:** 0 if successful, or -1 if an error occurred

**Call shape:**

```lm2
net\event\libevent\bufferevent_priority_set(bufev := input_bufev; pri := input_pri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent_sock.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_sock.c#L652) · [bufferevent.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L276) · [bufferevent.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L286)


<a id="method-capi_ba3dba401b5d422a"></a>
## `bufferevent_rate_limit_group_decrement_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct bufferevent_rate_limit_group *` | Parameter of the source C declaration. |
| `arg2` | `ev_ssize_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_rate_limit_group_decrement_read ( struct bufferevent_rate_limit_group * , ev_ssize_t )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_rate_limit_group_decrement_read(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L977) · [bufferevent.h:991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L991)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9855b531485b6d51"></a>
## `bufferevent_rate_limit_group_decrement_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct bufferevent_rate_limit_group *` | Parameter of the source C declaration. |
| `arg2` | `ev_ssize_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_rate_limit_group_decrement_write ( struct bufferevent_rate_limit_group * , ev_ssize_t )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_rate_limit_group_decrement_write(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L994)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d2ba573208e512e2"></a>
## `bufferevent_rate_limit_group_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct bufferevent_rate_limit_group *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_rate_limit_group_free ( struct bufferevent_rate_limit_group * )
```

Free a rate-limiting group. The group must have no members when this function is called.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_rate_limit_group_free(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L862) · [bufferevent.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L867)


<a id="method-capi_2988151a202248ce"></a>
## `bufferevent_rate_limit_group_get_read_limit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct bufferevent_rate_limit_group *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_rate_limit_group_get_read_limit ( struct bufferevent_rate_limit_group * )
```

Mostly you don't want to use this function from inside libevent; bufferevent_get_read_max_() is more likely what you want

**Native result:** `ev_ssize_t`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_rate_limit_group_get_read_limit(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent_ratelim.c:942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L942) · [bufferevent.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L940) · [bufferevent.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L950)


<a id="method-capi_2d1d8f3645de34db"></a>
## `bufferevent_rate_limit_group_get_totals`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `grp` | `struct bufferevent_rate_limit_group *` | Parameter of the source C declaration. |
| `total_read_out` | `ev_uint64_t *` | Parameter of the source C declaration. |
| `total_written_out` | `ev_uint64_t *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_rate_limit_group_get_totals ( struct bufferevent_rate_limit_group * grp , ev_uint64_t * total_read_out , ev_uint64_t * total_written_out )
```

Inspect the total bytes read/written on a group.

Set the variable pointed to by total_read_out to the total number of bytes
ever read on grp, and the variable pointed to by total_written_out to the
total number of bytes ever written on grp.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_rate_limit_group_get_totals(grp := input_grp; total_read_out := input_total_read_out; total_written_out := input_total_written_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L999) · [bufferevent.h:1006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L1006)


<a id="method-capi_98dcb7b8fada4f17"></a>
## `bufferevent_rate_limit_group_get_write_limit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct bufferevent_rate_limit_group *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_rate_limit_group_get_write_limit ( struct bufferevent_rate_limit_group * )
```

Mostly you don't want to use this function from inside libevent; bufferevent_get_write_max_() is more likely what you want.

**Native result:** `ev_ssize_t`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_rate_limit_group_get_write_limit(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent_ratelim.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L955) · [bufferevent.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L953)


<a id="method-capi_9b173be54831dae7"></a>
## `bufferevent_rate_limit_group_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | An event_base to run any necessary timeouts for the group. Note that all bufferevents in the group do not necessarily need to share this event_base. |
| `cfg` | `const struct ev_token_bucket_cfg *` | The rate-limit for this group.  Note that all rate-limits hare are currently best-effort: future versions of Libevent may implement them more tightly.  Note also that only some bufferevent types currently respect rate-limiting. They are: socket-based bufferevents (normal and IOCP-based), and SSL-based bufferevents. |

```c
EVENT2_EXPORT_SYMBOL struct bufferevent_rate_limit_group * bufferevent_rate_limit_group_new ( struct event_base * base , const struct ev_token_bucket_cfg * cfg )
```

Create a new rate-limit group for bufferevents. A rate-limit group constrains the maximum number of bytes sent and received, in toto, by all of its bufferevents.

**Native result:** `struct bufferevent_rate_limit_group *`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_rate_limit_group_new(base := input_base; cfg := input_cfg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L811) · [bufferevent.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L829)


<a id="method-capi_9a7bf1a6e7778e83"></a>
## `bufferevent_rate_limit_group_reset_totals`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `grp` | `struct bufferevent_rate_limit_group *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_rate_limit_group_reset_totals ( struct bufferevent_rate_limit_group * grp )
```

Reset the total bytes read/written on a group.

Reset the number of bytes read or written on grp as given by
bufferevent_rate_limit_group_reset_totals().

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_rate_limit_group_reset_totals(grp := input_grp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L1010) · [bufferevent.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L1017)


<a id="method-capi_410138064b821df8"></a>
## `bufferevent_rate_limit_group_set_cfg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct bufferevent_rate_limit_group *` | Parameter of the source C declaration. |
| `arg2` | `const struct ev_token_bucket_cfg *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_rate_limit_group_set_cfg ( struct bufferevent_rate_limit_group * , const struct ev_token_bucket_cfg * )
```

Change the rate-limiting settings for a given rate-limiting group.

Return 0 on success, -1 on failure.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_rate_limit_group_set_cfg(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L832) · [bufferevent.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L838)


<a id="method-capi_9ac10ff53b989e93"></a>
## `bufferevent_rate_limit_group_set_min_share`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct bufferevent_rate_limit_group *` | Parameter of the source C declaration. |
| `arg2` | `size_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_rate_limit_group_set_min_share ( struct bufferevent_rate_limit_group * , size_t )
```

Change the smallest quantum we're willing to allocate to any single bufferevent in a group for reading or writing at a time.

The rationale is that, because of TCP/IP protocol overheads and kernel
behavior, if a rate-limiting group is so tight on bandwidth that you're
only willing to send 1 byte per tick per bufferevent, you might instead
want to batch up the reads and writes so that you send N bytes per
1/N of the bufferevents (chosen at random) each tick, so you still wind
up send 1 byte per tick per bufferevent on average, but you don't send
so many tiny packets.

The default min-share is currently 64 bytes.

Returns 0 on success, -1 on failure.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_rate_limit_group_set_min_share(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L842) · [bufferevent.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L859)


<a id="method-capi_32316a48b363b8eb"></a>
## `bufferevent_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent to be read from |
| `data` | `void *` | pointer to a buffer that will store the data |
| `size` | `size_t` | the size of the data buffer, in bytes |

```c
EVENT2_EXPORT_SYMBOL size_t bufferevent_read ( struct bufferevent * bufev , void * data , size_t size )
```

Read data from a bufferevent buffer.

The bufferevent_read() function is used to read data from the input buffer.

**Result:** the amount of data read, in bytes.

**Call shape:**

```lm2
net\event\libevent\bufferevent_read(bufev := input_bufev; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L403) · [bufferevent.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L414)


<a id="method-capi_5065598a6f4c2f37"></a>
## `bufferevent_read_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent to be read from |
| `buf` | `struct evbuffer *` | the evbuffer to which to add data |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_read_buffer ( struct bufferevent * bufev , struct evbuffer * buf )
```

Read data from a bufferevent buffer into an evbuffer. This avoids memory copies.

**Result:** 0 if successful, or -1 if an error occurred.

**Call shape:**

```lm2
net\event\libevent\bufferevent_read_buffer(bufev := input_bufev; buf := input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L416) · [bufferevent.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L425)


<a id="method-capi_6b6df8553b0a1abe"></a>
## `bufferevent_remove_from_rate_limit_group`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_remove_from_rate_limit_group ( struct bufferevent * bev )
```

Remove 'bev' from its current rate-limit group (if any).

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_remove_from_rate_limit_group(bev := input_bev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L883) · [bufferevent.h:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L885)


<a id="method-capi_52506e8a1ad8b7a1"></a>
## `bufferevent_set_max_single_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_set_max_single_read ( struct bufferevent * bev , size_t size )
```

Set the size limit for single read operation.

Set to 0 for a reasonable default.

Return 0 on success and -1 on failure.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_set_max_single_read(bev := input_bev; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L887) · [bufferevent.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L895)


<a id="method-capi_30e01e461c606b03"></a>
## `bufferevent_set_max_single_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_set_max_single_write ( struct bufferevent * bev , size_t size )
```

Set the size limit for single write operation.

Set to 0 for a reasonable default.

Return 0 on success and -1 on failure.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_set_max_single_write(bev := input_bev; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L897) · [bufferevent.h:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L905)


<a id="method-capi_4cf86460fae63aa9"></a>
## `bufferevent_set_rate_limit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |
| `cfg` | `struct ev_token_bucket_cfg *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_set_rate_limit ( struct bufferevent * bev , struct ev_token_bucket_cfg * cfg )
```

Set the rate-limit of a the bufferevent 'bev' to the one specified in 'cfg'. If 'cfg' is NULL, disable any per-bufferevent rate-limiting on 'bev'.

Note that only some bufferevent types currently respect rate-limiting.
They are: socket-based bufferevents (normal and IOCP-based), and SSL-based
bufferevents.

Return 0 on success, -1 on failure.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_set_rate_limit(bev := input_bev; cfg := input_cfg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L796) · [bufferevent.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L808)


<a id="method-capi_d86936f97c63cd68"></a>
## `bufferevent_set_timeouts`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent to be modified |
| `timeout_read` | `const struct timeval *` | the read timeout, or NULL |
| `timeout_write` | `const struct timeval *` | the write timeout, or NULL |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_set_timeouts ( struct bufferevent * bufev , const struct timeval * timeout_read , const struct timeval * timeout_write )
```

Set the read and write timeout for a bufferevent.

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

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_set_timeouts(bufev := input_bufev; timeout_read := input_timeout_read; timeout_write := input_timeout_write)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L485) · [bufferevent.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L512)


<a id="method-capi_e2ca9b661a28719e"></a>
## `bufferevent_setcb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent object for which to change callbacks |
| `readcb` | `bufferevent_data_cb` | callback to invoke when there is data to be read, or NULL if no callback is desired |
| `writecb` | `bufferevent_data_cb` | callback to invoke when the file descriptor is ready for writing, or NULL if no callback is desired |
| `eventcb` | `bufferevent_event_cb` | callback to invoke when there is an event on the file descriptor |
| `cbarg` | `void *` | an argument that will be supplied to each of the callbacks (readcb, writecb, and errorcb) |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_setcb ( struct bufferevent * bufev , bufferevent_data_cb readcb , bufferevent_data_cb writecb , bufferevent_event_cb eventcb , void * cbarg )
```

Changes the callbacks for a bufferevent.

**Native result:** `void`.

see: bufferevent_new()

**Call shape:**

```lm2
net\event\libevent\bufferevent_setcb(bufev := input_bufev; readcb := input_readcb; writecb := input_writecb; eventcb := input_eventcb; cbarg := input_cbarg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L308) · [bufferevent.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L323)


<a id="method-capi_5075b5a423cec1ec"></a>
## `bufferevent_setfd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent object for which to change the file descriptor |
| `fd` | `evutil_socket_t` | the file descriptor to operate on |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_setfd ( struct bufferevent * bufev , evutil_socket_t fd )
```

Changes the file descriptor on which the bufferevent operates. Not supported for all bufferevent types.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_setfd(bufev := input_bufev; fd := input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L348) · [bufferevent.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L356)


<a id="method-capi_257869a5b452b88e"></a>
## `bufferevent_settimeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent to be modified |
| `timeout_read` | `int` | the read timeout |
| `timeout_write` | `int` | the write timeout |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_settimeout ( struct bufferevent * bufev , int timeout_read , int timeout_write )
```

Set the read and write timeout for a buffered event.

Obsolete; use bufferevent_set_timeouts

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_settimeout(bufev := input_bufev; timeout_read := input_timeout_read; timeout_write := input_timeout_write)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.c:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent.c#L531) · [bufferevent_compat.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_compat.h#L82) · [bufferevent_compat.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_compat.h#L90)


<a id="method-capi_8544342c0102e0ac"></a>
## `bufferevent_setwatermark`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent to be modified |
| `events` | `short` | EV_READ, EV_WRITE or both |
| `lowmark` | `size_t` | the lower watermark to set |
| `highmark` | `size_t` | the high watermark to set |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_setwatermark ( struct bufferevent * bufev , short events , size_t lowmark , size_t highmark )
```

Sets the watermarks for read and write events.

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

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_setwatermark(bufev := input_bufev; events := input_events; lowmark := input_lowmark; highmark := input_highmark)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.c:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent.c#L589) · [bufferevent.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L515) · [bufferevent.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L537)


<a id="method-capi_8e11c81fc875ce47"></a>
## `bufferevent_socket_connect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct bufferevent *` | Parameter of the source C declaration. |
| `arg2` | `const struct sockaddr *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_socket_connect ( struct bufferevent * , const struct sockaddr * , int )
```

Launch a connect() attempt with a socket-based bufferevent.

When the connect succeeds, the eventcb will be invoked with
BEV_EVENT_CONNECTED set.

If the bufferevent does not already have a socket set, we allocate a new
socket here and make it nonblocking before we begin.

If no address is provided, we assume that the socket is already connecting,
and configure the bufferevent so that a BEV_EVENT_CONNECTED event will be
yielded when it is done connecting.

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\bufferevent_socket_connect(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L192) · [bufferevent.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L212)


<a id="method-capi_af1c99d06144c004"></a>
## `bufferevent_socket_connect_hostname`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct bufferevent *` | Parameter of the source C declaration. |
| `arg2` | `struct evdns_base *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `arg4` | `const char *` | Parameter of the source C declaration. |
| `arg5` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_socket_connect_hostname ( struct bufferevent * , struct evdns_base * , int , const char * , int )
```

Resolve the hostname 'hostname' and connect to it as with bufferevent_socket_connect().

**Result:** 0 if successful, -1 on failure.

Recognized hostname formats are:

www.example.com	(hostname)
1.2.3.4		(ipv4address)
::1		(ipv6address)
[::1]		([ipv6address])

Performance note: If you do not provide an evdns_base, this function
may block while it waits for a DNS response.	 This is probably not
what you want.

**Call shape:**

```lm2
net\event\libevent\bufferevent_socket_connect_hostname(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L215) · [bufferevent.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L242)


<a id="method-capi_efd64d25a278d60a"></a>
## `bufferevent_socket_get_dns_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | The bufferevent object. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_socket_get_dns_error ( struct bufferevent * bev )
```

Return the error code for the last failed DNS lookup attempt made by bufferevent_socket_connect_hostname().

**Result:** DNS error code.

see: evutil_gai_strerror()

**Call shape:**

```lm2
net\event\libevent\bufferevent_socket_get_dns_error(bev := input_bev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L245) · [bufferevent.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L254)


<a id="method-capi_51690e70e7eca968"></a>
## `bufferevent_socket_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | the event base to associate with the new bufferevent. |
| `fd` | `evutil_socket_t` | the file descriptor from which data is read and written to. This file descriptor is not allowed to be a pipe(2). It is safe to set the fd to -1, so long as you later set it with bufferevent_setfd or bufferevent_socket_connect(). |
| `options` | `int` | Zero or more BEV_OPT_* flags |

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_socket_new ( struct event_base * base , evutil_socket_t fd , int options )
```

Create a new socket bufferevent over an existing socket.

**Result:** a pointer to a newly allocated bufferevent struct, or NULL if an
error occurred

see: bufferevent_free()

**Call shape:**

```lm2
net\event\libevent\bufferevent_socket_new(base := input_base; fd := input_fd; options := input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L176) · [bufferevent.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L190)


<a id="method-capi_4c97194268e08c2e"></a>
## `bufferevent_ssl_renegotiate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_ssl_renegotiate ( struct bufferevent * bev )
```

Tells a bufferevent to begin SSL renegotiation.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_ssl_renegotiate(bev := input_bev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent_ssl.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L120) · [bufferevent_ssl.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L122)


<a id="method-capi_142aef84ecf6949d"></a>
## `bufferevent_trigger`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent object |
| `iotype` | `short` | either EV_READ or EV_WRITE or both. |
| `options` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_trigger ( struct bufferevent * bufev , short iotype , int options )
```

Triggers bufferevent data callbacks.

The function will honor watermarks unless options contain
BEV_TRIG_IGNORE_WATERMARKS. If the options contain BEV_OPT_DEFER_CALLBACKS,
the callbacks are deferred.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_trigger(bufev := input_bufev; iotype := input_iotype; options := input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L637) · [bufferevent.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L649)


<a id="method-capi_492b387935babc8f"></a>
## `bufferevent_trigger_event`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent object |
| `what` | `short` | the flags to pass onto the event callback |
| `options` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_trigger_event ( struct bufferevent * bufev , short what , int options )
```

Triggers the bufferevent event callback.

If the options contain BEV_OPT_DEFER_CALLBACKS, the callbacks are deferred.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_trigger_event(bufev := input_bufev; what := input_what; options := input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L652) · [bufferevent.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L662)


<a id="method-capi_47ed4d90ae9b532c"></a>
## `bufferevent_unlock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_unlock ( struct bufferevent * bufev )
```

Release the lock on a bufferevent. Has no effect if locking was not enabled with BEV_OPT_THREADSAFE.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\bufferevent_unlock(bufev := input_bufev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L561) · [bufferevent.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L566)


<a id="method-capi_764036394060779f"></a>
## `bufferevent_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent to be written to |
| `data` | `const void *` | a pointer to the data to be written |
| `size` | `size_t` | the length of the data, in bytes |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_write ( struct bufferevent * bufev , const void * data , size_t size )
```

Write data to a bufferevent buffer.

The bufferevent_write() function can be used to write data to the file
descriptor.  The data is appended to the output buffer and written to the
descriptor automatically as it becomes available for writing.

**Result:** 0 if successful, or -1 if an error occurred

see: bufferevent_write_buffer()

**Call shape:**

```lm2
net\event\libevent\bufferevent_write(bufev := input_bufev; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L372) · [bufferevent.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L386)


<a id="method-capi_34adc39941e45758"></a>
## `bufferevent_write_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bufev` | `struct bufferevent *` | the bufferevent to be written to |
| `buf` | `struct evbuffer *` | the evbuffer to be written |

```c
EVENT2_EXPORT_SYMBOL int bufferevent_write_buffer ( struct bufferevent * bufev , struct evbuffer * buf )
```

Write data from an evbuffer to a bufferevent buffer. The evbuffer is being drained as a result.

**Result:** 0 if successful, or -1 if an error occurred

see: bufferevent_write()

**Call shape:**

```lm2
net\event\libevent\bufferevent_write_buffer(bufev := input_bufev; buf := input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L390) · [bufferevent.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L400)


<a id="method-capi_2634b817fef112ed"></a>
## `ev_token_bucket_cfg_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cfg` | `struct ev_token_bucket_cfg *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void ev_token_bucket_cfg_free ( struct ev_token_bucket_cfg * cfg )
```

Free all storage held in 'cfg'.

Note: 'cfg' is not currently reference-counted; it is not safe to free it
until no bufferevent is using it.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\ev_token_bucket_cfg_free(cfg := input_cfg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L788) · [bufferevent.h:794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L794)


<a id="method-capi_f0f94c534d83c796"></a>
## `ev_token_bucket_cfg_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `read_rate` | `size_t` | The maximum number of bytes to read per tick on average. |
| `read_burst` | `size_t` | The maximum number of bytes to read in any single tick. |
| `write_rate` | `size_t` | The maximum number of bytes to write per tick on average. |
| `write_burst` | `size_t` | The maximum number of bytes to write in any single tick. |
| `tick_len` | `const struct timeval *` | The length of a single tick.	 Defaults to one second. Any fractions of a millisecond are ignored.  Note that all rate-limits hare are currently best-effort: future versions of Libevent may implement them more tightly. |

```c
EVENT2_EXPORT_SYMBOL struct ev_token_bucket_cfg * ev_token_bucket_cfg_new ( size_t read_rate , size_t read_burst , size_t write_rate , size_t write_burst , const struct timeval * tick_len )
```

Initialize and return a new object to configure the rate-limiting behavior of bufferevents.

**Native result:** `struct ev_token_bucket_cfg *`.

**Call shape:**

```lm2
net\event\libevent\ev_token_bucket_cfg_new(read_rate := input_read_rate; read_burst := input_read_burst; write_rate := input_write_rate; write_burst := input_write_burst; tick_len := input_tick_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bufferevent.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L766) · [bufferevent.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L783)


<a id="method-capi_b0e425fd988ccb6a"></a>
## `evbuffer_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | the evbuffer to be appended to |
| `data` | `const void *` | pointer to the beginning of the data buffer |
| `datlen` | `size_t` | the number of bytes to be copied from the data buffer |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add ( struct evbuffer * buf , const void * data , size_t datlen )
```

Append data to the end of an evbuffer.

Adds data to an event buffer

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\evbuffer_add(buf := input_buf; data := input_data; datlen := input_datlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.c:1732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1732) · [buffer.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L327) · [buffer.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L336)


<a id="method-capi_7802a076827cbab9"></a>
## `evbuffer_add_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `outbuf` | `struct evbuffer *` | the output buffer |
| `inbuf` | `struct evbuffer *` | the input buffer |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_buffer ( struct evbuffer * outbuf , struct evbuffer * inbuf )
```

Move all data from one evbuffer into another evbuffer.

This is a destructive add.  The data from one buffer moves into
the other buffer.  However, no unnecessary memory copies occur.

**Result:** 0 if successful, or -1 if an error occurred

see: evbuffer_remove_buffer()

**Call shape:**

```lm2
net\event\libevent\evbuffer_add_buffer(outbuf := input_outbuf; inbuf := input_inbuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L441) · [buffer.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L454)


<a id="method-capi_2d9b4a1cbd5ad969"></a>
## `evbuffer_add_buffer_reference`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `outbuf` | `struct evbuffer *` | the output buffer |
| `inbuf` | `struct evbuffer *` | the input buffer |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_buffer_reference ( struct evbuffer * outbuf , struct evbuffer * inbuf )
```

Copy data from one evbuffer into another evbuffer.

This is a non-destructive add.  The data from one buffer is copied
into the other buffer.  However, no unnecessary memory copies occur.

Note that buffers already containing buffer references can't be added
to other buffers.

**Result:** 0 if successful, or -1 if an error occurred

**Call shape:**

```lm2
net\event\libevent\evbuffer_add_buffer_reference(outbuf := input_outbuf; inbuf := input_inbuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L456) · [buffer.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L470)


<a id="method-capi_1d1e1a9cfb4eee91"></a>
## `evbuffer_add_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer to be monitored |
| `cb` | `evbuffer_cb_func` | the callback function to invoke when the evbuffer is modified, or NULL to remove all callbacks. |
| `cbarg` | `void *` | an argument to be provided to the callback function |

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_cb_entry * evbuffer_add_cb ( struct evbuffer * buffer , evbuffer_cb_func cb , void * cbarg )
```

Add a new callback to an evbuffer.

Subsequent calls to evbuffer_add_cb() add new callbacks.  To remove this
callback, call evbuffer_remove_cb or evbuffer_remove_cb_entry.

**Result:** a handle to the callback on success, or NULL on failure.

**Call shape:**

```lm2
net\event\libevent\evbuffer_add_cb(buffer := input_buffer; cb := input_cb; cbarg := input_cbarg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L895) · [buffer.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L907)


<a id="method-capi_624540f1d381286f"></a>
## `evbuffer_add_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `outbuf` | `struct evbuffer *` | the output buffer |
| `fd` | `int` | the file descriptor |
| `offset` | `ev_off_t` | the offset from which to read data |
| `length` | `ev_off_t` | how much data to read, or -1 to read as much as possible. (-1 requires that 'fd' support fstat.) |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_file ( struct evbuffer * outbuf , int fd , ev_off_t offset , ev_off_t length )
```

Copy data from a file into the evbuffer for writing to a socket.

This function avoids unnecessary data copies between userland and
kernel.  If sendfile is available and the EVBUFFER_FLAG_DRAINS_TO_FD
flag is set, it uses those functions.  Otherwise, it tries to use
mmap (or CreateFileMapping on Windows).

The function owns the resulting file descriptor and will close it
when finished transferring data.

The results of using evbuffer_remove() or evbuffer_pullup() on
evbuffers whose data was added using this function are undefined.

For more fine-grained control, use evbuffer_add_file_segment.

**Result:** 0 if successful, or -1 if an error occurred

**Call shape:**

```lm2
net\event\libevent\evbuffer_add_file(outbuf := input_outbuf; fd := input_fd; offset := input_offset; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L502) · [buffer.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L527)


<a id="method-capi_f66bed401731c3e7"></a>
## `evbuffer_add_file_segment`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | the evbuffer to append to |
| `seg` | `struct evbuffer_file_segment *` | the segment to add |
| `offset` | `ev_off_t` | the offset within the segment to start from |
| `length` | `ev_off_t` | the amount of data to add, or -1 to add it all. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_file_segment ( struct evbuffer * buf , struct evbuffer_file_segment * seg , ev_off_t offset , ev_off_t length )
```

Insert some or all of an evbuffer_file_segment at the end of an evbuffer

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

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\evbuffer_add_file_segment(buf := input_buf; seg := input_seg; offset := input_offset; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L623) · [buffer.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L646)


<a id="method-capi_4847650a7e057a14"></a>
## `evbuffer_add_iovec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the destination buffer |
| `vec` | `struct evbuffer_iovec *` | the source iovec |
| `n_vec` | `int` | the number of iovec structures. |

```c
EVENT2_EXPORT_SYMBOL size_t evbuffer_add_iovec ( struct evbuffer * buffer , struct evbuffer_iovec * vec , int n_vec )
```

Append data from 1 or more iovec's to an evbuffer

Calculates the number of bytes needed for an iovec structure and guarantees
all data will fit into a single chain. Can be used in lieu of functionality
which calls evbuffer_add() constantly before being used to increase
performance.

**Result:** the number of bytes successfully written to the output buffer.

**Call shape:**

```lm2
net\event\libevent\evbuffer_add_iovec(buffer := input_buffer; vec := input_vec; n_vec := input_n_vec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1057) · [buffer.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1071)


<a id="method-capi_c35aa7a491da2b58"></a>
## `evbuffer_add_printf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | the evbuffer that will be appended to |
| `fmt` | `const char *` | a format string |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_printf ( struct evbuffer * buf , const char * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

Append a formatted string to the end of an evbuffer.

The string is formated as printf.

... arguments that will be passed to printf(3)

**Result:** The number of bytes added if successful, or -1 if an error occurred.

see: evutil_printf(), evbuffer_add_vprintf()

**Call form:** variadic arguments require a finite typed specialization

Source: [buffer.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L649) · [buffer.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L662)


<a id="method-capi_705c425142cd951b"></a>
## `evbuffer_add_reference`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `outbuf` | `struct evbuffer *` | the output buffer |
| `data` | `const void *` | the memory to reference |
| `datlen` | `size_t` | how memory to reference |
| `cleanupfn` | `evbuffer_ref_cleanup_cb` | callback to be invoked when the memory is no longer referenced by this evbuffer. |
| `cleanupfn_arg` | `void *` | optional argument to the cleanup callback |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_reference ( struct evbuffer * outbuf , const void * data , size_t datlen , evbuffer_ref_cleanup_cb cleanupfn , void * cleanupfn_arg )
```

Reference memory into an evbuffer without copying.

The memory needs to remain valid until all the added data has been
read.  This function keeps just a reference to the memory without
actually incurring the overhead of a copy.

**Result:** 0 if successful, or -1 if an error occurred

**Call shape:**

```lm2
net\event\libevent\evbuffer_add_reference(outbuf := input_outbuf; data := input_data; datlen := input_datlen; cleanupfn := input_cleanupfn; cleanupfn_arg := input_cleanupfn_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L482) · [buffer.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L498)


<a id="method-capi_b99905c032e28617"></a>
## `evbuffer_add_vprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | the evbuffer that will be appended to |
| `fmt` | `const char *` | a format string |
| `ap` | `va_list` | a varargs va_list argument array that will be passed to vprintf(3) |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_vprintf ( struct evbuffer * buf , const char * fmt , va_list ap ) __attribute__ ( ( format ( printf , 2 , 0 ) ) )
```

Append a va_list formatted string to the end of an evbuffer.

**Result:** The number of bytes added if successful, or -1 if an error occurred.

**Call shape:**

```lm2
net\event\libevent\evbuffer_add_vprintf(buf := input_buf; fmt := input_fmt; ap := input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L668) · [buffer.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L677)


<a id="method-capi_b8017abb69869fec"></a>
## `evbuffer_cb_clear_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer that the callback is watching. |
| `cb` | `struct evbuffer_cb_entry *` | the callback whose status we want to change. |
| `flags` | `ev_uint32_t` | EVBUFFER_CB_ENABLED to disable the callback. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_cb_clear_flags ( struct evbuffer * buffer , struct evbuffer_cb_entry * cb , ev_uint32_t flags )
```

Change the flags that are set for a callback on a buffer by removing some

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\evbuffer_cb_clear_flags(buffer := input_buffer; cb := input_cb; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L948) · [buffer.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L956)


<a id="method-capi_0f0d9298e468b4eb"></a>
## `evbuffer_cb_set_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer that the callback is watching. |
| `cb` | `struct evbuffer_cb_entry *` | the callback whose status we want to change. |
| `flags` | `ev_uint32_t` | EVBUFFER_CB_ENABLED to re-enable the callback. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_cb_set_flags ( struct evbuffer * buffer , struct evbuffer_cb_entry * cb , ev_uint32_t flags )
```

Change the flags that are set for a callback on a buffer by adding more.

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\evbuffer_cb_set_flags(buffer := input_buffer; cb := input_cb; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L937) · [buffer.h:945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L945)


<a id="method-capi_8c934c0bbb0246b6"></a>
## `evbuffer_clear_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `flags` | `ev_uint64_t` | One or more EVBUFFER_FLAG_* options |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_clear_flags ( struct evbuffer * buf , ev_uint64_t flags )
```

Change the flags that are set for an evbuffer by removing some.

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\evbuffer_clear_flags(buf := input_buf; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L217) · [buffer.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L225)


<a id="method-capi_1237d10fcae842ab"></a>
## `evbuffer_commit_space`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | the evbuffer in which to reserve space. |
| `vec` | `struct evbuffer_iovec *` | one or two extents returned by evbuffer_reserve_space. |
| `n_vecs` | `int` | the number of extents. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_commit_space ( struct evbuffer * buf , struct evbuffer_iovec * vec , int n_vecs )
```

Commits previously reserved space.

Commits some of the space previously reserved with
evbuffer_reserve_space().  It then becomes available for reading.

This function may return an error if the pointer in the extents do
not match those returned from evbuffer_reserve_space, or if data
has been added to the buffer since the space was reserved.

If you want to commit less data than you got reserved space for,
modify the iov_len pointer of the appropriate extent to a smaller
value.  Note that you may have received more space than you
requested if it was available!

**Result:** 0 on success, -1 on error

see: evbuffer_reserve_space()

**Call shape:**

```lm2
net\event\libevent\evbuffer_commit_space(buf := input_buf; vec := input_vec; n_vecs := input_n_vecs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L302) · [buffer.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L324)


<a id="method-capi_028e2337c95b04e3"></a>
## `evbuffer_copyout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | the evbuffer to be read from |
| `data_out` | `void *` | the destination buffer to store the result |
| `datlen` | `size_t` | the maximum size of the destination buffer |

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t evbuffer_copyout ( struct evbuffer * buf , void * data_out , size_t datlen )
```

Read data from an evbuffer, and leave the buffer unchanged.

If more bytes are requested than are available in the evbuffer, we
only extract as many bytes as were available.

**Result:** the number of bytes read, or -1 if we can't drain the buffer.

**Call shape:**

```lm2
net\event\libevent\evbuffer_copyout(buf := input_buf; data_out := input_data_out; datlen := input_datlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L353) · [buffer.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L365)


<a id="method-capi_2f8e510e096b3774"></a>
## `evbuffer_copyout_from`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | the evbuffer to be read from |
| `pos` | `const struct evbuffer_ptr *` | the position to start reading from |
| `data_out` | `void *` | the destination buffer to store the result |
| `datlen` | `size_t` | the maximum size of the destination buffer |

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t evbuffer_copyout_from ( struct evbuffer * buf , const struct evbuffer_ptr * pos , void * data_out , size_t datlen )
```

Read data from the middle of an evbuffer, and leave the buffer unchanged.

If more bytes are requested than are available in the evbuffer, we
only extract as many bytes as were available.

**Result:** the number of bytes read, or -1 if we can't drain the buffer.

**Call shape:**

```lm2
net\event\libevent\evbuffer_copyout_from(buf := input_buf; pos := input_pos; data_out := input_data_out; datlen := input_datlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L367) · [buffer.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L380)


<a id="method-capi_d63eb49f4194c8ef"></a>
## `evbuffer_defer_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | Parameter of the source C declaration. |
| `base` | `struct event_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_defer_callbacks ( struct evbuffer * buffer , struct event_base * base )
```

Force all the callbacks on an evbuffer to be run, not immediately after the evbuffer is altered, but instead from inside the event loop.

This can be used to serialize all the callbacks to a single thread
of execution.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evbuffer_defer_callbacks(buffer := input_buffer; base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1047) · [buffer.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1055)


<a id="method-capi_4b059911dfbbe405"></a>
## `evbuffer_drain`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | the evbuffer to be drained |
| `len` | `size_t` | the number of bytes to drain from the beginning of the buffer |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_drain ( struct evbuffer * buf , size_t len )
```

Remove a specified number of bytes data from the beginning of an evbuffer.

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\evbuffer_drain(buf := input_buf; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L684) · [buffer.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L692)


<a id="method-capi_c44610cd7f8a0f1d"></a>
## `evbuffer_enable_locking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | An evbuffer to make lockable. |
| `lock` | `void *` | A lock object, or NULL if we should allocate our own. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_enable_locking ( struct evbuffer * buf , void * lock )
```

Enable locking on an evbuffer so that it can safely be used by multiple threads at the same time.

NOTE: when locking is enabled, the lock will be held when callbacks are
invoked.  This could result in deadlock if you aren't careful.  Plan
accordingly!

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\evbuffer_enable_locking(buf := input_buf; lock := input_lock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L161) · [buffer.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L174)


<a id="method-capi_0389714bb2b23d99"></a>
## `evbuffer_expand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | the evbuffer to be expanded |
| `datlen` | `size_t` | the new minimum length requirement |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_expand ( struct evbuffer * buf , size_t datlen )
```

Expands the available space in an evbuffer.

Expands the available space in the evbuffer to at least datlen, so that
appending datlen additional bytes will not require any new allocations.

**Result:** 0 if successful, or -1 if an error occurred

**Call shape:**

```lm2
net\event\libevent\evbuffer_expand(buf := input_buf; datlen := input_datlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L251) · [buffer.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L262)


<a id="method-capi_ae09cfaa3780e092"></a>
## `evbuffer_file_segment_add_cleanup_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `seg` | `struct evbuffer_file_segment *` | Parameter of the source C declaration. |
| `cb` | `evbuffer_file_segment_cleanup_cb` | Parameter of the source C declaration. |
| `arg` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_file_segment_add_cleanup_cb ( struct evbuffer_file_segment * seg , evbuffer_file_segment_cleanup_cb cb , void * arg )
```

Add cleanup callback and argument for the callback to an evbuffer_file_segment.

The cleanup callback will be invoked when no more references to the
evbuffer_file_segment exist.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evbuffer_file_segment_add_cleanup_cb(seg := input_seg; cb := input_cb; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L612) · [buffer.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L620)


<a id="method-capi_6ded1e3a9fff4faf"></a>
## `evbuffer_file_segment_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `seg` | `struct evbuffer_file_segment *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_file_segment_free ( struct evbuffer_file_segment * seg )
```

Free an evbuffer_file_segment

It is safe to call this function even if the segment has been added to
one or more evbuffers.  The evbuffer_file_segment will not be freed
until no more references to it exist.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evbuffer_file_segment_free(seg := input_seg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L602) · [buffer.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L610)


<a id="method-capi_7cbec1fceb92412f"></a>
## `evbuffer_file_segment_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fd` | `int` | an open file to read from. |
| `offset` | `ev_off_t` | an index within the file at which to start reading |
| `length` | `ev_off_t` | how much data to read, or -1 to read as much as possible. (-1 requires that 'fd' support fstat.) |
| `flags` | `unsigned` | any number of the EVBUF_FS_* flags |

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_file_segment * evbuffer_file_segment_new ( int fd , ev_off_t offset , ev_off_t length , unsigned flags )
```

Create and return a new evbuffer_file_segment for reading data from a file and sending it out via an evbuffer.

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

**Result:** a new evbuffer_file_segment, or NULL on failure.

**Call shape:**

```lm2
net\event\libevent\evbuffer_file_segment_new(fd := input_fd; offset := input_offset; length := input_length; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.c:2965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L2965) · [buffer.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L576) · [buffer.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L599)


<a id="method-capi_643d7c7ed8f34ea6"></a>
## `evbuffer_find`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer to be searched |
| `what` | `const unsigned char *` | the string to be searched for |
| `len` | `size_t` | the length of the search string |

```c
EVENT2_EXPORT_SYMBOL unsigned char * evbuffer_find ( struct evbuffer * buffer , const unsigned char * what , size_t len )
```

Find a string within an evbuffer.

**Result:** a pointer to the beginning of the search string, or NULL if the search failed.

**Call shape:**

```lm2
net\event\libevent\evbuffer_find(buffer := input_buffer; what := input_what; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer_compat.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L99) · [buffer_compat.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L108)


<a id="method-capi_11158103da0a59d2"></a>
## `evbuffer_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | pointer to the evbuffer to be freed |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_free ( struct evbuffer * buf )
```

Deallocate storage for an evbuffer.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evbuffer_free(buf := input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L153) · [buffer.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L159)


<a id="method-capi_e943363c3a6fc5d9"></a>
## `evbuffer_freeze`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | The buffer to freeze |
| `at_front` | `int` | If true, we freeze the front of the buffer.  If false, we freeze the back. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_freeze ( struct evbuffer * buf , int at_front )
```

Prevent calls that modify an evbuffer from succeeding. A buffer may frozen at the front, at the back, or at both the front and the back.

If the front of a buffer is frozen, operations that drain data from
the front of the buffer, or that prepend data to the buffer, will
fail until it is unfrozen.   If the back a buffer is frozen, operations
that append data from the buffer will fail until it is unfrozen.

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\evbuffer_freeze(buf := input_buf; at_front := input_at_front)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1019) · [buffer.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1034)


<a id="method-capi_b4d4af7d8f99346d"></a>
## `evbuffer_get_contiguous_space`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `const struct evbuffer *` | pointer to the evbuffer |

```c
EVENT2_EXPORT_SYMBOL size_t evbuffer_get_contiguous_space ( const struct evbuffer * buf )
```

Returns the number of contiguous available bytes in the first buffer chain.

This is useful when processing data that might be split into multiple
chains, or that might all be in the first chain.  Calls to
evbuffer_pullup() that cause reallocation and copying of data can thus be
avoided.

**Result:** 0 if no data is available, otherwise the number of available bytes
in the first buffer chain.

**Call shape:**

```lm2
net\event\libevent\evbuffer_get_contiguous_space(buf := input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L236) · [buffer.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L249)


<a id="method-capi_72cf4e02aeee7df6"></a>
## `evbuffer_get_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `const struct evbuffer *` | pointer to the evbuffer |

```c
EVENT2_EXPORT_SYMBOL size_t evbuffer_get_length ( const struct evbuffer * buf )
```

Returns the total number of bytes stored in the evbuffer

**Result:** the number of bytes stored in the evbuffer

**Call shape:**

```lm2
net\event\libevent\evbuffer_get_length(buf := input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L227) · [buffer.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L234)


<a id="method-capi_ab5f7f8fca590f64"></a>
## `evbuffer_lock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_lock ( struct evbuffer * buf )
```

Acquire the lock on an evbuffer. Has no effect if locking was not enabled with evbuffer_enable_locking.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evbuffer_lock(buf := input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L176) · [buffer.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L181)


<a id="method-capi_a3988625fe2c8b6e"></a>
## `evbuffer_new`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * evbuffer_new ( void )
```

Allocate storage for a new evbuffer.

**Result:** a pointer to a newly allocated evbuffer struct, or NULL if an error
occurred

**Call shape:**

```lm2
net\event\libevent\evbuffer_new()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [buffer.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L145) · [buffer.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L152)


<a id="method-capi_5660f15d3f8efe3e"></a>
## `evbuffer_peek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer to peek into, |
| `len` | `ev_ssize_t` | the number of bytes to try to peek.  If len is negative, we will try to fill as much of vec_out as we can.  If len is negative and vec_out is not provided, we return the number of evbuffer_iovecs that would be needed to get all the data in the buffer. |
| `start_at` | `struct evbuffer_ptr *` | an evbuffer_ptr indicating the point at which we should start looking for data.  NULL means, "At the start of the buffer." |
| `vec_out` | `struct evbuffer_iovec *` | an array of evbuffer_iovec |
| `n_vec` | `int` | the length of vec_out.  If 0, we only count how many extents would be necessary to point to the requested amount of data. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_peek ( struct evbuffer * buffer , ev_ssize_t len , struct evbuffer_ptr * start_at , struct evbuffer_iovec * vec_out , int n_vec )
```

Function to peek at data inside an evbuffer without removing it or copying it out.

Pointers to the data are returned by filling the 'vec_out' array
with pointers to one or more extents of data inside the buffer.

The total data in the extents that you get back may be more than
you requested (if there is more data last extent than you asked
for), or less (if you do not provide enough evbuffer_iovecs, or if
the buffer does not have as much data as you asked to see).

**Result:** The number of extents needed.  This may be less than n_vec
if we didn't need all the evbuffer_iovecs we were given, or more
than n_vec if we would need more to return all the data that was
requested.

**Call shape:**

```lm2
net\event\libevent\evbuffer_peek(buffer := input_buffer; len := input_len; start_at := input_start_at; vec_out := input_vec_out; n_vec := input_n_vec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L825) · [buffer.h:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L854)


<a id="method-capi_648ced87792f0757"></a>
## `evbuffer_prepend`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | the evbuffer to which to prepend data |
| `data` | `const void *` | a pointer to the memory to prepend |
| `size` | `size_t` | the number of bytes to prepend |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_prepend ( struct evbuffer * buf , const void * data , size_t size )
```

Prepends data to the beginning of the evbuffer

**Result:** 0 if successful, or -1 otherwise

**Call shape:**

```lm2
net\event\libevent\evbuffer_prepend(buf := input_buf; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L996) · [buffer.h:1006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1006)


<a id="method-capi_34e127f50a504c0d"></a>
## `evbuffer_prepend_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `struct evbuffer *` | the evbuffer to which to prepend data |
| `src` | `struct evbuffer *` | the evbuffer to prepend; it will be emptied as a result |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_prepend_buffer ( struct evbuffer * dst , struct evbuffer * src )
```

Prepends all data from the src evbuffer to the beginning of the dst evbuffer.

**Result:** 0 if successful, or -1 otherwise

**Call shape:**

```lm2
net\event\libevent\evbuffer_prepend_buffer(dst := input_dst; src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:1008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1008) · [buffer.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1017)


<a id="method-capi_5c1392d6294477ea"></a>
## `evbuffer_ptr_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer to be search |
| `ptr` | `struct evbuffer_ptr *` | a pointer to a struct evbuffer_ptr |
| `position` | `size_t` | the position at which to start the next search |
| `how` | `enum evbuffer_ptr_how` | determines how the pointer should be manipulated. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_ptr_set ( struct evbuffer * buffer , struct evbuffer_ptr * ptr , size_t position , enum evbuffer_ptr_how how )
```

Sets the search pointer in the buffer to position.

There are two ways to use this function: you can call
evbuffer_ptr_set(buf, &pos, N, EVBUFFER_PTR_SET)
to move 'pos' to a position 'N' bytes after the start of the buffer, or
evbuffer_ptr_set(buf, &pos, N, EVBUFFER_PTR_ADD)
to move 'pos' forward by 'N' bytes.

If evbuffer_ptr is not initialized, this function can only be called
with EVBUFFER_PTR_SET.

An evbuffer_ptr can represent any position from the start of the buffer to
a position immediately after the end of the buffer.

**Result:** 0 on success or -1 otherwise

**Call shape:**

```lm2
net\event\libevent\evbuffer_ptr_set(buffer := input_buffer; ptr := input_ptr; position := input_position; how := input_how)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L780) · [buffer.h:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L803)


<a id="method-capi_0a56f3c7e1d0dd23"></a>
## `evbuffer_pullup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | the evbuffer to make contiguous |
| `size` | `ev_ssize_t` | the number of bytes to make contiguous, or -1 to make the entire buffer contiguous. |

```c
EVENT2_EXPORT_SYMBOL unsigned char * evbuffer_pullup ( struct evbuffer * buf , ev_ssize_t size )
```

Makes the data at the beginning of an evbuffer contiguous.

**Result:** a pointer to the contiguous memory array, or NULL if param size
requested more data than is present in the buffer.

**Call shape:**

```lm2
net\event\libevent\evbuffer_pullup(buf := input_buf; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L983) · [buffer.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L994)


<a id="method-capi_949c8ef7e4a95156"></a>
## `evbuffer_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer to store the result |
| `fd` | `evutil_socket_t` | the file descriptor to read from |
| `howmuch` | `int` | the number of bytes to be read. If the given number is negative or out of maximum bytes per one read, as many bytes as we can will be read. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_read ( struct evbuffer * buffer , evutil_socket_t fd , int howmuch )
```

Read from a file descriptor and store the result in an evbuffer.

TODO(niels): should this function return ev_ssize_t and take ev_ssize_t
as howmuch?

**Result:** the number of bytes read, or -1 if an error occurred

see: evbuffer_write()

**Call shape:**

```lm2
net\event\libevent\evbuffer_read(buffer := input_buffer; fd := input_fd; howmuch := input_howmuch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.c:2286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L2286) · [buffer.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L724) · [buffer.h:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L735)


<a id="method-capi_86c5f9075ffbefcc"></a>
## `evbuffer_readline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer to read from |

```c
EVENT2_EXPORT_SYMBOL char * evbuffer_readline ( struct evbuffer * buffer )
```

Obsolete alias for evbuffer_readln(buffer, NULL, EVBUFFER_EOL_ANY).

Reads a line terminated by either '\r\n', '\n\r' or '\r' or '\n'.
The returned buffer needs to be freed by the called.

**Result:** pointer to a single line, or NULL if an error occurred

deprecated: This function is deprecated because its behavior is not correct
for almost any protocol, and also because it's wholly subsumed by
evbuffer_readln().

**Call shape:**

```lm2
net\event\libevent\evbuffer_readline(buffer := input_buffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.c:1468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1468) · [buffer_compat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L39) · [buffer_compat.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L51)


<a id="method-capi_ba96eb7180da3634"></a>
## `evbuffer_readln`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer to read from |
| `n_read_out` | `size_t *` | if non-NULL, points to a size_t that is set to the number of characters in the returned string.  This is useful for strings that can contain NUL characters. |
| `eol_style` | `enum evbuffer_eol_style` | the style of line-ending to use. |

```c
EVENT2_EXPORT_SYMBOL char * evbuffer_readln ( struct evbuffer * buffer , size_t * n_read_out , enum evbuffer_eol_style eol_style )
```

Read a single line from an evbuffer.

Reads a line terminated by an EOL as determined by the evbuffer_eol_style
argument.  Returns a newly allocated nul-terminated string; the caller must
free the returned value.  The EOL is not included in the returned string.

**Result:** pointer to a single line, or NULL if an error occurred

**Call shape:**

```lm2
net\event\libevent\evbuffer_readln(buffer := input_buffer; n_read_out := input_n_read_out; eol_style := input_eol_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L423) · [buffer.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L438)


<a id="method-capi_c4b2d2df298741c6"></a>
## `evbuffer_remove`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | the evbuffer to be read from |
| `data` | `void *` | the destination buffer to store the result |
| `datlen` | `size_t` | the maximum size of the destination buffer |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_remove ( struct evbuffer * buf , void * data , size_t datlen )
```

Read data from an evbuffer and drain the bytes read.

If more bytes are requested than are available in the evbuffer, we
only extract as many bytes as were available.

Reads data from an event buffer and drains the bytes read

**Result:** the number of bytes read, or -1 if we can't drain the buffer.

**Call shape:**

```lm2
net\event\libevent\evbuffer_remove(buf := input_buf; data := input_data; datlen := input_datlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.c:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1173) · [buffer.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L339) · [buffer.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L351)


<a id="method-capi_814884cfe44fb79e"></a>
## `evbuffer_remove_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `struct evbuffer *` | the evbuffer to be read from |
| `dst` | `struct evbuffer *` | the destination evbuffer to store the result into |
| `datlen` | `size_t` | the maximum numbers of bytes to transfer |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_remove_buffer ( struct evbuffer * src , struct evbuffer * dst , size_t datlen )
```

Read data from an evbuffer into another evbuffer, draining the bytes from the source buffer. This function avoids copy operations to the extent possible.

If more bytes are requested than are available in src, the src
buffer is drained completely.

XXXX should return ev_ssize_t

**Result:** the number of bytes read

**Call shape:**

```lm2
net\event\libevent\evbuffer_remove_buffer(src := input_src; dst := input_dst; datlen := input_datlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.c:1263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1263) · [buffer.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L382) · [buffer.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L396)


<a id="method-capi_d842805fe012271c"></a>
## `evbuffer_remove_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | Parameter of the source C declaration. |
| `cb` | `evbuffer_cb_func` | Parameter of the source C declaration. |
| `cbarg` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_remove_cb ( struct evbuffer * buffer , evbuffer_cb_func cb , void * cbarg )
```

Remove a callback from an evbuffer, given the function and argument used to add it.

**Result:** 0 if a callback was removed, or -1 if no matching callback was
found.

**Call shape:**

```lm2
net\event\libevent\evbuffer_remove_cb(buffer := input_buffer; cb := input_cb; cbarg := input_cbarg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L921) · [buffer.h:928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L928)


<a id="method-capi_9e885280a6afc133"></a>
## `evbuffer_remove_cb_entry`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | Parameter of the source C declaration. |
| `ent` | `struct evbuffer_cb_entry *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_remove_cb_entry ( struct evbuffer * buffer , struct evbuffer_cb_entry * ent )
```

Remove a callback from an evbuffer, given a handle returned from evbuffer_add_cb.

Calling this function invalidates the handle.

**Result:** 0 if a callback was removed, or -1 if no matching callback was
found.

**Call shape:**

```lm2
net\event\libevent\evbuffer_remove_cb_entry(buffer := input_buffer; ent := input_ent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L909) · [buffer.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L918)


<a id="method-capi_6dc354419e0f524e"></a>
## `evbuffer_reserve_space`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | the evbuffer in which to reserve space. |
| `size` | `ev_ssize_t` | how much space to make available, at minimum.  The total length of the extents may be greater than the requested length. |
| `vec` | `struct evbuffer_iovec *` | an array of one or more evbuffer_iovec structures to hold pointers to the reserved extents of memory. |
| `n_vec` | `int` | The length of the vec array.  Must be at least 1; 2 is more efficient. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_reserve_space ( struct evbuffer * buf , ev_ssize_t size , struct evbuffer_iovec * vec , int n_vec )
```

Reserves space in the last chain or chains of an evbuffer.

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

**Result:** the number of provided extents, or -1 on error.

see: evbuffer_commit_space()

**Call shape:**

```lm2
net\event\libevent\evbuffer_reserve_space(buf := input_buf; size := input_size; vec := input_vec; n_vec := input_n_vec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L264) · [buffer.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L299)


<a id="method-capi_c0a03c7647626e96"></a>
## `evbuffer_search`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer to be searched |
| `what` | `const char *` | the string to be searched for |
| `len` | `size_t` | the length of the search string |
| `start` | `const struct evbuffer_ptr *` | NULL or a pointer to a valid struct evbuffer_ptr. |

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_ptr evbuffer_search ( struct evbuffer * buffer , const char * what , size_t len , const struct evbuffer_ptr * start )
```

Search for a string within an evbuffer.

**Result:** a struct evbuffer_ptr whose 'pos' field has the offset of the
first occurrence of the string in the buffer after 'start'.  The 'pos'
field of the result is -1 if the string was not found.

**Call shape:**

```lm2
net\event\libevent\evbuffer_search(buffer := input_buffer; what := input_what; len := input_len; start := input_start)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L737) · [buffer.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L749)


<a id="method-capi_d1d5fe817e5b8610"></a>
## `evbuffer_search_eol`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer to be searched |
| `start` | `struct evbuffer_ptr *` | NULL or a pointer to a valid struct evbuffer_ptr to start searching at. |
| `eol_len_out` | `size_t *` | If non-NULL, the pointed-to value will be set to the length of the end-of-line string. |
| `eol_style` | `enum evbuffer_eol_style` | The kind of EOL to look for; see evbuffer_readln() for more information |

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_ptr evbuffer_search_eol ( struct evbuffer * buffer , struct evbuffer_ptr * start , size_t * eol_len_out , enum evbuffer_eol_style eol_style )
```

Search for an end-of-line string within an evbuffer.

**Result:** a struct evbuffer_ptr whose 'pos' field has the offset of the
first occurrence EOL in the buffer after 'start'.  The 'pos'
field of the result is -1 if the string was not found.

**Call shape:**

```lm2
net\event\libevent\evbuffer_search_eol(buffer := input_buffer; start := input_start; eol_len_out := input_eol_len_out; eol_style := input_eol_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L806) · [buffer.h:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L821)


<a id="method-capi_eed07744eba6205b"></a>
## `evbuffer_search_range`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer to be searched |
| `what` | `const char *` | the string to be searched for |
| `len` | `size_t` | the length of the search string |
| `start` | `const struct evbuffer_ptr *` | NULL or a pointer to a valid struct evbuffer_ptr that indicates where we should start searching. |
| `end` | `const struct evbuffer_ptr *` | NULL or a pointer to a valid struct evbuffer_ptr that indicates where we should stop searching. |

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_ptr evbuffer_search_range ( struct evbuffer * buffer , const char * what , size_t len , const struct evbuffer_ptr * start , const struct evbuffer_ptr * end )
```

Search for a string within part of an evbuffer.

**Result:** a struct evbuffer_ptr whose 'pos' field has the offset of the
first occurrence of the string in the buffer after 'start'.  The 'pos'
field of the result is -1 if the string was not found.

**Call shape:**

```lm2
net\event\libevent\evbuffer_search_range(buffer := input_buffer; what := input_what; len := input_len; start := input_start; end := input_end)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L751) · [buffer.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L766)


<a id="method-capi_e02238133067da18"></a>
## `evbuffer_set_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `flags` | `ev_uint64_t` | One or more EVBUFFER_FLAG_* options |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_set_flags ( struct evbuffer * buf , ev_uint64_t flags )
```

Change the flags that are set for an evbuffer by adding more.

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\evbuffer_set_flags(buf := input_buf; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L208) · [buffer.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L216)


<a id="method-capi_c3661f1613d8897d"></a>
## `evbuffer_setcb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer to be monitored |
| `cb` | `evbuffer_cb` | the callback function to invoke when the evbuffer is modified, or NULL to remove all callbacks. |
| `cbarg` | `void *` | an argument to be provided to the callback function |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_setcb ( struct evbuffer * buffer , evbuffer_cb cb , void * cbarg )
```

Replace all callbacks on an evbuffer with a single new callback, or remove them.

Subsequent calls to evbuffer_setcb() replace callbacks set by previous
calls.  Setting the callback to NULL removes any previously set callback.

**Result:** 0 if successful, or -1 on error

deprecated: This function is deprecated because it clears all previous
callbacks set on the evbuffer, which can cause confusing behavior if
multiple parts of the code all want to add their own callbacks on a
buffer.  Instead, use evbuffer_add(), evbuffer_del(), and
evbuffer_setflags() to manage your own evbuffer callbacks without
interfering with callbacks set by others.

**Call shape:**

```lm2
net\event\libevent\evbuffer_setcb(buffer := input_buffer; cb := input_cb; cbarg := input_cbarg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer_compat.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L75) · [buffer_compat.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L96)


<a id="method-capi_c21ce1dd972764a5"></a>
## `evbuffer_unfreeze`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | The buffer to un-freeze |
| `at_front` | `int` | If true, we unfreeze the front of the buffer.  If false, we unfreeze the back. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_unfreeze ( struct evbuffer * buf , int at_front )
```

Re-enable calls that modify an evbuffer.

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\evbuffer_unfreeze(buf := input_buf; at_front := input_at_front)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1035) · [buffer.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1044)


<a id="method-capi_63bb26fa61d84ce3"></a>
## `evbuffer_unlock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_unlock ( struct evbuffer * buf )
```

Release the lock on an evbuffer. Has no effect if locking was not enabled with evbuffer_enable_locking.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evbuffer_unlock(buf := input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L183) · [buffer.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L188)


<a id="method-capi_592aa37cf267c117"></a>
## `evbuffer_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer to be written and drained |
| `fd` | `evutil_socket_t` | the file descriptor to be written to |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_write ( struct evbuffer * buffer , evutil_socket_t fd )
```

Write the contents of an evbuffer to a file descriptor.

The evbuffer will be drained after the bytes have been successfully written.

**Result:** the number of bytes written, or -1 if an error occurred

see: evbuffer_read()

**Call shape:**

```lm2
net\event\libevent\evbuffer_write(buffer := input_buffer; fd := input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L695) · [buffer.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L706)


<a id="method-capi_5fc51324cb92d00d"></a>
## `evbuffer_write_atmost`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `struct evbuffer *` | the evbuffer to be written and drained |
| `fd` | `evutil_socket_t` | the file descriptor to be written to |
| `howmuch` | `ev_ssize_t` | the largest allowable number of bytes to write, or -1 to write as many bytes as we can. |

```c
EVENT2_EXPORT_SYMBOL int evbuffer_write_atmost ( struct evbuffer * buffer , evutil_socket_t fd , ev_ssize_t howmuch )
```

Write some of the contents of an evbuffer to a file descriptor.

The evbuffer will be drained after the bytes have been successfully written.

**Result:** the number of bytes written, or -1 if an error occurred

see: evbuffer_read()

**Call shape:**

```lm2
net\event\libevent\evbuffer_write_atmost(buffer := input_buffer; fd := input_fd; howmuch := input_howmuch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [buffer.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L708) · [buffer.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L721)


<a id="method-capi_9dbdf34711134aa9"></a>
## `evconnlistener_disable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lev` | `struct evconnlistener *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evconnlistener_disable ( struct evconnlistener * lev )
```

Stop listening for connections on an evconnlistener.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evconnlistener_disable(lev := input_lev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [listener.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L163) · [listener.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L167)


<a id="method-capi_b5d470def06317ef"></a>
## `evconnlistener_enable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lev` | `struct evconnlistener *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evconnlistener_enable ( struct evconnlistener * lev )
```

Re-enable an evconnlistener that has been disabled.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evconnlistener_enable(lev := input_lev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [listener.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L158) · [listener.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L162)


<a id="method-capi_bd4cc8834e9ca45a"></a>
## `evconnlistener_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lev` | `struct evconnlistener *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evconnlistener_free ( struct evconnlistener * lev )
```

Disable and deallocate an evconnlistener.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evconnlistener_free(lev := input_lev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [listener.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L153) · [listener.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L157)


<a id="method-capi_7194d1849c432b97"></a>
## `evconnlistener_get_base`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lev` | `struct evconnlistener *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct event_base * evconnlistener_get_base ( struct evconnlistener * lev )
```

Return an evconnlistener's associated event_base.

**Native result:** `struct event_base *`.

**Call shape:**

```lm2
net\event\libevent\evconnlistener_get_base(lev := input_lev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [listener.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L169) · [listener.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L171)


<a id="method-capi_ce52c2ea240c76f3"></a>
## `evconnlistener_get_fd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lev` | `struct evconnlistener *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL evutil_socket_t evconnlistener_get_fd ( struct evconnlistener * lev )
```

Return the socket that an evconnlistner is listening on.

**Native result:** `evutil_socket_t`.

**Call shape:**

```lm2
net\event\libevent\evconnlistener_get_fd(lev := input_lev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [listener.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L173) · [listener.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L175)


<a id="method-capi_73d6553b008a99e0"></a>
## `evconnlistener_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | The event base to associate the listener with. |
| `cb` | `evconnlistener_cb` | A callback to be invoked when a new connection arrives.  If the callback is NULL, the listener will be treated as disabled until the callback is set. |
| `ptr` | `void *` | A user-supplied pointer to give to the callback. |
| `flags` | `unsigned` | Any number of LEV_OPT_* flags |
| `backlog` | `int` | Passed to the listen() call to determine the length of the acceptable connection backlog.  Set to -1 for a reasonable default. Set to 0 if the socket is already listening. |
| `fd` | `evutil_socket_t` | The file descriptor to listen on.  It must be a nonblocking file descriptor, and it should already be bound to an appropriate port and address. |

```c
EVENT2_EXPORT_SYMBOL struct evconnlistener * evconnlistener_new ( struct event_base * base , evconnlistener_cb cb , void * ptr , unsigned flags , int backlog , evutil_socket_t fd )
```

Allocate a new evconnlistener object to listen for incoming TCP connections on a given file descriptor.

**Native result:** `struct evconnlistener *`.

**Call shape:**

```lm2
net\event\libevent\evconnlistener_new(base := input_base; cb := input_cb; ptr := input_ptr; flags := input_flags; backlog := input_backlog; fd := input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [listener.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L113) · [listener.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L131)


<a id="method-capi_27184447febf8ebe"></a>
## `evconnlistener_new_bind`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | The event base to associate the listener with. |
| `cb` | `evconnlistener_cb` | A callback to be invoked when a new connection arrives. If the callback is NULL, the listener will be treated as disabled until the callback is set. |
| `ptr` | `void *` | A user-supplied pointer to give to the callback. |
| `flags` | `unsigned` | Any number of LEV_OPT_* flags |
| `backlog` | `int` | Passed to the listen() call to determine the length of the acceptable connection backlog.  Set to -1 for a reasonable default. |
| `sa` | `const struct sockaddr *` | Parameter of the source C declaration. |
| `socklen` | `int` | The length of the address. |

```c
EVENT2_EXPORT_SYMBOL struct evconnlistener * evconnlistener_new_bind ( struct event_base * base , evconnlistener_cb cb , void * ptr , unsigned flags , int backlog , const struct sockaddr * sa , int socklen )
```

Allocate a new evconnlistener object to listen for incoming TCP connections on a given address.

**Native result:** `struct evconnlistener *`.

**Call shape:**

```lm2
net\event\libevent\evconnlistener_new_bind(base := input_base; cb := input_cb; ptr := input_ptr; flags := input_flags; backlog := input_backlog; sa := input_sa; socklen := input_socklen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [listener.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L134) · [listener.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L150)


<a id="method-capi_80573c199290c681"></a>
## `evconnlistener_set_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lev` | `struct evconnlistener *` | Parameter of the source C declaration. |
| `cb` | `evconnlistener_cb` | Parameter of the source C declaration. |
| `arg` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evconnlistener_set_cb ( struct evconnlistener * lev , evconnlistener_cb cb , void * arg )
```

Change the callback on the listener to cb and its user_data to arg.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evconnlistener_set_cb(lev := input_lev; cb := input_cb; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [listener.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L177) · [listener.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L180)


<a id="method-capi_a43d430d05ffdc5e"></a>
## `evconnlistener_set_error_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lev` | `struct evconnlistener *` | Parameter of the source C declaration. |
| `errorcb` | `evconnlistener_errorcb` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evconnlistener_set_error_cb ( struct evconnlistener * lev , evconnlistener_errorcb errorcb )
```

Set an evconnlistener's error callback.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evconnlistener_set_error_cb(lev := input_lev; errorcb := input_errorcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [listener.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L183) · [listener.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L185)


<a id="method-capi_8fa483fc2c17b195"></a>
## `evdns_add_server_port`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `socket` | `evutil_socket_t` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |
| `callback` | `evdns_request_callback_fn_type` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evdns_server_port * evdns_add_server_port ( evutil_socket_t socket , int flags , evdns_request_callback_fn_type callback , void * user_data )
```

As evdns_server_new_with_base.

**Native result:** `struct evdns_server_port *`.

deprecated: This function is deprecated because it does not allow the
caller to specify which even_base it uses.  The recommended
function is evdns_add_server_port_with_base().

**Call shape:**

```lm2
net\event\libevent\evdns_add_server_port(socket := input_socket; flags := input_flags; callback := input_callback; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns_compat.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L335) · [dns_compat.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L345)


<a id="method-capi_799f57d505f061f5"></a>
## `evdns_add_server_port_with_base`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | The event base to handle events for the server port. |
| `socket` | `evutil_socket_t` | A UDP socket to accept DNS requests. |
| `flags` | `int` | Always 0 for now. |
| `callback` | `evdns_request_callback_fn_type` | A function to invoke whenever we get a DNS request on the socket. |
| `user_data` | `void *` | Data to pass to the callback. |

```c
EVENT2_EXPORT_SYMBOL struct evdns_server_port * evdns_add_server_port_with_base ( struct event_base * base , evutil_socket_t socket , int flags , evdns_request_callback_fn_type callback , void * user_data )
```

Create a new DNS server port.

exported function

**Result:** an evdns_server_port structure for this server port or NULL if
an error occurred.

**Call shape:**

```lm2
net\event\libevent\evdns_add_server_port_with_base(base := input_base; socket := input_socket; flags := input_flags; callback := input_callback; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1724) · [dns.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L643) · [dns.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L655)


<a id="method-capi_006dd407b75d3f05"></a>
## `evdns_base_clear_host_addresses`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_clear_host_addresses ( struct evdns_base * base )
```

Remove all hosts entries that have been loaded into the event_base via evdns_base_load_hosts or via event_base_resolv_conf_parse.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evdns_base_clear_host_addresses(base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L276) · [dns.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L283)


<a id="method-capi_d945bf513b071b85"></a>
## `evdns_base_clear_nameservers_and_suspend`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | the evdns_base to which to apply this operation |

```c
EVENT2_EXPORT_SYMBOL int evdns_base_clear_nameservers_and_suspend ( struct evdns_base * base )
```

Remove all configured nameservers, and suspend all pending resolves.

Resolves will not necessarily be re-attempted until evdns_base_resume() is called.

exported function

**Result:** 0 if successful, or -1 if an error occurred

see: evdns_base_resume()

**Call shape:**

```lm2
net\event\libevent\evdns_base_clear_nameservers_and_suspend(base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:2414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2414) · [dns.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L325) · [dns.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L335)


<a id="method-capi_e1fe4c94a7706979"></a>
## `evdns_base_config_windows_nameservers`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct evdns_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evdns_base_config_windows_nameservers ( struct evdns_base * )
```

Obtain nameserver information using the Windows API.

Attempt to configure a set of nameservers based on platform settings on
a win32 host.  Preferentially tries to use GetNetworkParams; if that fails,
looks in the registry.

**Result:** 0 if successful, or -1 if an error occurred

see: evdns_resolv_conf_parse()

**Call shape:**

```lm2
net\event\libevent\evdns_base_config_windows_nameservers(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L515) · [dns.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L526)


<a id="method-capi_34eb19bbe7fc2b7f"></a>
## `evdns_base_count_nameservers`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | the evdns_base to which to apply this operation |

```c
EVENT2_EXPORT_SYMBOL int evdns_base_count_nameservers ( struct evdns_base * base )
```

Get the number of configured nameservers.

This returns the number of configured nameservers (not necessarily the
number of running nameservers).  This is useful for double-checking
whether our calls to the various nameserver configuration functions
have been successful.

exported function

**Result:** the number of configured nameservers

see: evdns_base_nameserver_add()

**Call shape:**

```lm2
net\event\libevent\evdns_base_count_nameservers(base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:2388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2388) · [dns.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L310) · [dns.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L323)


<a id="method-capi_5c3183154252f58f"></a>
## `evdns_base_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | Parameter of the source C declaration. |
| `fail_requests` | `int` | if zero, active requests will be aborted; if non-zero, active requests will return DNS_ERR_SHUTDOWN. |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_free ( struct evdns_base * base , int fail_requests )
```

Shut down the asynchronous DNS resolver and terminate all active requests.

If the 'fail_requests' option is enabled, all active requests will return
an empty result with the error flag set to DNS_ERR_SHUTDOWN. Otherwise,
the requests will be silently discarded.

**Native result:** `void`.

see: evdns_base_new()

**Call shape:**

```lm2
net\event\libevent\evdns_base_free(base := input_base; fail_requests := input_fail_requests)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L261) · [dns.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L274)


<a id="method-capi_5cc04eb8f8ad92bb"></a>
## `evdns_base_get_nameserver_addr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | The evdns_base to examine. |
| `idx` | `int` | The index of the nameserver to get the address of. |
| `sa` | `struct sockaddr *` | A location to receive the server's address. |
| `len` | `ev_socklen_t` | The number of bytes available at sa. |

```c
EVENT2_EXPORT_SYMBOL int evdns_base_get_nameserver_addr ( struct evdns_base * base , int idx , struct sockaddr * sa , ev_socklen_t len )
```

Retrieve the address of the 'idx'th configured nameserver.

**Result:** the number of bytes written into sa on success.  On failure, returns
-1 if idx is greater than the number of configured nameservers, or a
value greater than 'len' if len was not high enough.

**Call shape:**

```lm2
net\event\libevent\evdns_base_get_nameserver_addr(base := input_base; idx := input_idx; sa := input_sa; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L731) · [dns.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L744)


<a id="method-capi_4fade54cf054025b"></a>
## `evdns_base_load_hosts`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | Parameter of the source C declaration. |
| `hosts_fname` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evdns_base_load_hosts ( struct evdns_base * base , const char * hosts_fname )
```

Load an /etc/hosts-style file from 'hosts_fname' into 'base'.

If hosts_fname is NULL, add minimal entries for localhost, and nothing
else.

Note that only evdns_getaddrinfo uses the /etc/hosts entries.

This function does not replace previously loaded hosts entries; to do that,
call evdns_base_clear_host_addresses first.

Return 0 on success, negative on failure.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evdns_base_load_hosts(base := input_base; hosts_fname := input_hosts_fname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L498) · [dns.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L512)


<a id="method-capi_cf5d9cd26e0346cc"></a>
## `evdns_base_nameserver_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | the evdns_base to which to add the name server |
| `address` | `unsigned long int` | an IP address in network byte order |

```c
EVENT2_EXPORT_SYMBOL int evdns_base_nameserver_add ( struct evdns_base * base , unsigned long int address )
```

Add a nameserver.

The address should be an IPv4 address in network byte order.
The type of address is chosen so that it matches in_addr.s_addr.

exported function

**Result:** 0 if successful, or -1 if an error occurred

see: evdns_base_nameserver_ip_add()

**Call shape:**

```lm2
net\event\libevent\evdns_base_nameserver_add(base := input_base; address := input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:2603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2603) · [dns.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L295) · [dns.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L307)


<a id="method-capi_3824488bd37c7c83"></a>
## `evdns_base_nameserver_ip_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | the evdns_base to which to apply this operation |
| `ip_as_string` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evdns_base_nameserver_ip_add ( struct evdns_base * base , const char * ip_as_string )
```

Add a nameserver by string address.

This function parses a n IPv4 or IPv6 address from a string and adds it as a
nameserver.  It supports the following formats:
- [IPv6Address]:port
- [IPv6Address]
- IPv6Address
- IPv4Address:port
- IPv4Address

If no port is specified, it defaults to 53.

exported function

**Result:** 0 if successful, or -1 if an error occurred

see: evdns_base_nameserver_add()

**Call shape:**

```lm2
net\event\libevent\evdns_base_nameserver_ip_add(base := input_base; ip_as_string := input_ip_as_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:2648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2648) · [dns.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L351) · [dns.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L369)


<a id="method-capi_7f24a65f8ff2e9d7"></a>
## `evdns_base_nameserver_sockaddr_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | Parameter of the source C declaration. |
| `sa` | `const struct sockaddr *` | Parameter of the source C declaration. |
| `len` | `ev_socklen_t` | Parameter of the source C declaration. |
| `flags` | `unsigned` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evdns_base_nameserver_sockaddr_add ( struct evdns_base * base , const struct sockaddr * sa , ev_socklen_t len , unsigned flags )
```

Add a nameserver by sockaddr.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evdns_base_nameserver_sockaddr_add(base := input_base; sa := input_sa; len := input_len; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L372) · [dns.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L377)


<a id="method-capi_1bcfab65d6580d34"></a>
## `evdns_base_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `event_base` | `struct event_base *` | the event base to associate the dns client with |
| `initialize_nameservers` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evdns_base * evdns_base_new ( struct event_base * event_base , int initialize_nameservers )
```

Initialize the asynchronous DNS library.

This function initializes support for non-blocking name resolution by
calling evdns_resolv_conf_parse() on UNIX and
evdns_config_windows_nameservers() on Windows.

**Result:** evdns_base object if successful, or NULL if an error occurred.

see: evdns_base_free()

**Call shape:**

```lm2
net\event\libevent\evdns_base_new(event_base := input_event_base; initialize_nameservers := input_initialize_nameservers)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L244) · [dns.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L258)


<a id="method-capi_9ab972531dc51df6"></a>
## `evdns_base_resolv_conf_parse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | the evdns_base to which to apply this operation |
| `flags` | `int` | any of DNS_OPTION_NAMESERVERS\|DNS_OPTION_SEARCH\|DNS_OPTION_MISC\| DNS_OPTION_HOSTSFILE\|DNS_OPTIONS_ALL\|DNS_OPTION_NAMESERVERS_NO_DEFAULT |
| `filename` | `const char * const` | the path to the resolv.conf file |

```c
EVENT2_EXPORT_SYMBOL int evdns_base_resolv_conf_parse ( struct evdns_base * base , int flags , const char * const filename )
```

Parse a resolv.conf file.

The 'flags' parameter determines what information is parsed from the
resolv.conf file. See the man page for resolv.conf for the format of this
file.

The following directives are not parsed from the file: sortlist, rotate,
no-check-names, inet6, debug.

If this function encounters an error, the possible return values are: 1 =
failed to open file, 2 = failed to stat file, 3 = file too large, 4 = out of
memory, 5 = short read from file, 6 = no nameservers listed in the file

5 short read from file

**Result:** 0 if successful, or various positive error codes if an error
occurred (see above)

see: resolv.conf(3), evdns_config_windows_nameservers()

**Call shape:**

```lm2
net\event\libevent\evdns_base_resolv_conf_parse(base := input_base; flags := input_flags; filename := input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:3630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3630) · [dns.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L473) · [dns.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L496)


<a id="method-capi_02cc02a7111188e2"></a>
## `evdns_base_resolve_ipv4`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | the evdns_base to which to apply this operation |
| `name` | `const char *` | a DNS hostname |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `void *` | an argument to pass to the callback function |

```c
EVENT2_EXPORT_SYMBOL struct evdns_request * evdns_base_resolve_ipv4 ( struct evdns_base * base , const char * name , int flags , evdns_callback_type callback , void * ptr )
```

Lookup an A record for a given name.

exported function

**Result:** an evdns_request object if successful, or NULL if an error occurred.

see: evdns_resolve_ipv6(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6(), evdns_cancel_request()

**Call shape:**

```lm2
net\event\libevent\evdns_base_resolve_ipv4(base := input_base; name := input_name; flags := input_flags; callback := input_callback; ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:2916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2916) · [dns.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L382) · [dns.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L394)


<a id="method-capi_fbac7dc5f8b88385"></a>
## `evdns_base_resolve_ipv6`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | the evdns_base to which to apply this operation |
| `name` | `const char *` | a DNS hostname |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `void *` | an argument to pass to the callback function |

```c
EVENT2_EXPORT_SYMBOL struct evdns_request * evdns_base_resolve_ipv6 ( struct evdns_base * base , const char * name , int flags , evdns_callback_type callback , void * ptr )
```

Lookup an AAAA record for a given name.

exported function

**Result:** an evdns_request object if successful, or NULL if an error occurred.

see: evdns_resolve_ipv4(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6(), evdns_cancel_request()

**Call shape:**

```lm2
net\event\libevent\evdns_base_resolve_ipv6(base := input_base; name := input_name; flags := input_flags; callback := input_callback; ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:2953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2953) · [dns.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L396) · [dns.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L408)


<a id="method-capi_8eddfd2058a04b44"></a>
## `evdns_base_resolve_reverse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | the evdns_base to which to apply this operation |
| `in` | `const struct in_addr *` | an IPv4 address |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `void *` | an argument to pass to the callback function |

```c
EVENT2_EXPORT_SYMBOL struct evdns_request * evdns_base_resolve_reverse ( struct evdns_base * base , const struct in_addr * in , int flags , evdns_callback_type callback , void * ptr )
```

Lookup a PTR record for a given IP address.

**Result:** an evdns_request object if successful, or NULL if an error occurred.

see: evdns_resolve_reverse_ipv6(), evdns_cancel_request()

**Call shape:**

```lm2
net\event\libevent\evdns_base_resolve_reverse(base := input_base; in := input_in; flags := input_flags; callback := input_callback; ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L413) · [dns.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L425)


<a id="method-capi_225bcf2b3c13c06d"></a>
## `evdns_base_resolve_reverse_ipv6`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | the evdns_base to which to apply this operation |
| `in` | `const struct in6_addr *` | an IPv6 address |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `void *` | an argument to pass to the callback function |

```c
EVENT2_EXPORT_SYMBOL struct evdns_request * evdns_base_resolve_reverse_ipv6 ( struct evdns_base * base , const struct in6_addr * in , int flags , evdns_callback_type callback , void * ptr )
```

Lookup a PTR record for a given IPv6 address.

**Result:** an evdns_request object if successful, or NULL if an error occurred.

see: evdns_resolve_reverse_ipv6(), evdns_cancel_request()

**Call shape:**

```lm2
net\event\libevent\evdns_base_resolve_reverse_ipv6(base := input_base; in := input_in; flags := input_flags; callback := input_callback; ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L428) · [dns.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L440)


<a id="method-capi_2b924d11610d13b9"></a>
## `evdns_base_resume`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | the evdns_base to which to apply this operation |

```c
EVENT2_EXPORT_SYMBOL int evdns_base_resume ( struct evdns_base * base )
```

Resume normal operation and continue any suspended resolve requests.

Re-attempt resolves left in limbo after an earlier call to
evdns_base_clear_nameservers_and_suspend().

exported function

**Result:** 0 if successful, or -1 if an error occurred

see: evdns_base_clear_nameservers_and_suspend()

**Call shape:**

```lm2
net\event\libevent\evdns_base_resume(base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:2487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2487) · [dns.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L338) · [dns.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L349)


<a id="method-capi_46bd7f292c672611"></a>
## `evdns_base_search_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | Parameter of the source C declaration. |
| `domain` | `const char *` | the domain to be added to the search list |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_search_add ( struct evdns_base * base , const char * domain )
```

Add a domain to the list of search domains

exported function

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evdns_base_search_add(base := input_base; domain := input_domain)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:3173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3173) · [dns.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L538) · [dns.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L544)


<a id="method-capi_f0510649d1dafadd"></a>
## `evdns_base_search_clear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_search_clear ( struct evdns_base * base )
```

Clear the list of search domains.

exported function

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evdns_base_search_clear(base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:3121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3121) · [dns.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L531) · [dns.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L535)


<a id="method-capi_f9cdd4c5d977a792"></a>
## `evdns_base_search_ndots_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | Parameter of the source C declaration. |
| `ndots` | `const int` | the new ndots parameter |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_search_ndots_set ( struct evdns_base * base , const int ndots )
```

Set the 'ndots' parameter for searches.

Sets the number of dots which, when found in a name, causes
the first query to be without any search domain.

exported function

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evdns_base_search_ndots_set(base := input_base; ndots := input_ndots)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:3185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3185) · [dns.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L547) · [dns.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L556)


<a id="method-capi_a4c06117174516a3"></a>
## `evdns_base_set_option`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | the evdns_base to which to apply this operation |
| `option` | `const char *` | the name of the configuration option to be modified |
| `val` | `const char *` | the value to be set |

```c
EVENT2_EXPORT_SYMBOL int evdns_base_set_option ( struct evdns_base * base , const char * option , const char * val )
```

Set the value of a configuration option.

The currently available configuration options are:

ndots, timeout, max-timeouts, max-inflight, attempts, randomize-case,
bind-to, initial-probe-timeout, getaddrinfo-allow-skew,
so-rcvbuf, so-sndbuf.

In versions before Libevent 2.0.3-alpha, the option name needed to end with
a colon.

exported function

**Result:** 0 if successful, or -1 if an error occurred

**Call shape:**

```lm2
net\event\libevent\evdns_base_set_option(base := input_base; option := input_option; val := input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:3459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3459) · [dns.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L452) · [dns.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L470)


<a id="method-capi_54500d07803e88fa"></a>
## `evdns_cancel_request`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evdns_base *` | the evdns_base that was used to make the request |
| `req` | `struct evdns_request *` | the evdns_request that was returned by calling a resolve function |

```c
EVENT2_EXPORT_SYMBOL void evdns_cancel_request ( struct evdns_base * base , struct evdns_request * req )
```

Cancels a pending DNS resolution request.

exported function

**Native result:** `void`.

see: evdns_base_resolve_ipv4(), evdns_base_resolve_ipv6, evdns_base_resolve_reverse

**Call shape:**

```lm2
net\event\libevent\evdns_cancel_request(base := input_base; req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:2880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2880) · [dns.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L442) · [dns.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L450)


<a id="method-capi_3380e5269ae40c3e"></a>
## `evdns_clear_nameservers_and_suspend`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL int evdns_clear_nameservers_and_suspend ( void )
```

Remove all configured nameservers, and suspend all pending resolves.

Resolves will not necessarily be re-attempted until evdns_resume() is called.

**Result:** 0 if successful, or -1 if an error occurred

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_clear_nameservers_and_suspend().

see: evdns_resume()

**Call shape:**

```lm2
net\event\libevent\evdns_clear_nameservers_and_suspend()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dns_compat.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L137) · [dns_compat.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L150)


<a id="method-capi_039eb0cadd5352fe"></a>
## `evdns_close_server_port`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `port` | `struct evdns_server_port *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evdns_close_server_port ( struct evdns_server_port * port )
```

Close down a DNS server port, and free associated structures.

exported function

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evdns_close_server_port(port := input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:1762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1762) · [dns.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L656) · [dns.h:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L658)


<a id="method-capi_ee87eee98a881e67"></a>
## `evdns_config_windows_nameservers`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL int evdns_config_windows_nameservers ( void )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evdns_config_windows_nameservers()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dns_compat.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L350)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_de13133b74486fb3"></a>
## `evdns_count_nameservers`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL int evdns_count_nameservers ( void )
```

Get the number of configured nameservers.

This returns the number of configured nameservers (not necessarily the
number of running nameservers).  This is useful for double-checking
whether our calls to the various nameserver configuration functions
have been successful.

**Result:** the number of configured nameservers

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_count_nameservers().

see: evdns_nameserver_add()

**Call shape:**

```lm2
net\event\libevent\evdns_count_nameservers()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dns_compat.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L119) · [dns_compat.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L135)


<a id="method-capi_8cfa2f49ac4f6674"></a>
## `evdns_err_to_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `err` | `int` | the DNS error code |

```c
EVENT2_EXPORT_SYMBOL const char * evdns_err_to_string ( int err )
```

Convert a DNS error code to a string.

**Result:** a string containing an explanation of the error code

**Call shape:**

```lm2
net\event\libevent\evdns_err_to_string(err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L285) · [dns.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L292)


<a id="method-capi_c28b906639162a8c"></a>
## `evdns_get_global_base`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL struct evdns_base * evdns_get_global_base ( void )
```

Return the global evdns_base created by event_init() and used by the other deprecated functions.

**Native result:** `struct evdns_base *`.

deprecated: This function is deprecated because use of the global
evdns_base is error-prone.

**Call shape:**

```lm2
net\event\libevent\evdns_get_global_base()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dns_compat.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L74) · [dns_compat.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L82)


<a id="method-capi_cce549c09fbf80d3"></a>
## `evdns_getaddrinfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dns_base` | `struct evdns_base *` | Parameter of the source C declaration. |
| `nodename` | `const char *` | Parameter of the source C declaration. |
| `servname` | `const char *` | Parameter of the source C declaration. |
| `hints_in` | `const struct evutil_addrinfo *` | Parameter of the source C declaration. |
| `cb` | `evdns_getaddrinfo_cb` | Parameter of the source C declaration. |
| `arg` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evdns_getaddrinfo_request * evdns_getaddrinfo ( struct evdns_base * dns_base , const char * nodename , const char * servname , const struct evutil_addrinfo * hints_in , evdns_getaddrinfo_cb cb , void * arg )
```

Make a non-blocking getaddrinfo request using the dns_base in 'dns_base'.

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

**Native result:** `struct evdns_getaddrinfo_request *`.

**Call shape:**

```lm2
net\event\libevent\evdns_getaddrinfo(dns_base := input_dns_base; nodename := input_nodename; servname := input_servname; hints_in := input_hints_in; cb := input_cb; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L701) · [dns.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L719)


<a id="method-capi_3b87e7b31e4110b3"></a>
## `evdns_getaddrinfo_cancel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evdns_getaddrinfo_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evdns_getaddrinfo_cancel ( struct evdns_getaddrinfo_request * req )
```

Cancel an in-progress evdns_getaddrinfo. This MUST NOT be called after the getaddrinfo's callback has been invoked. The resolves will be canceled, and the callback will be invoked with the error EVUTIL_EAI_CANCEL.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evdns_getaddrinfo_cancel(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L725) · [dns.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L729)


<a id="method-capi_ed1be4a534686786"></a>
## `evdns_init`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL int evdns_init ( void )
```

Initialize the asynchronous DNS library.

This function initializes support for non-blocking name resolution by
calling evdns_resolv_conf_parse() on UNIX and
evdns_config_windows_nameservers() on Windows.

**Result:** 0 if successful, or -1 if an error occurred

deprecated: This function is deprecated because it always uses the current
event base, and is easily confused by multiple calls to event_init(), and
so is not safe for multithreaded use.  Additionally, it allocates a global
structure that only one thread can use. The replacement is
evdns_base_new().

see: evdns_shutdown()

**Call shape:**

```lm2
net\event\libevent\evdns_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dns_compat.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L54) · [dns_compat.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L71)


<a id="method-capi_0a8e0a2dc3c013b7"></a>
## `evdns_nameserver_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `address` | `unsigned long int` | an IP address in network byte order |

```c
EVENT2_EXPORT_SYMBOL int evdns_nameserver_add ( unsigned long int address )
```

Add a nameserver.

The address should be an IPv4 address in network byte order.
The type of address is chosen so that it matches in_addr.s_addr.

**Result:** 0 if successful, or -1 if an error occurred

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_nameserver_add().

see: evdns_nameserver_ip_add()

**Call shape:**

```lm2
net\event\libevent\evdns_nameserver_add(address := input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns_compat.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L102) · [dns_compat.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L117)


<a id="method-capi_85c60de4273b12f6"></a>
## `evdns_nameserver_ip_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ip_as_string` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evdns_nameserver_ip_add ( const char * ip_as_string )
```

Add a nameserver.

This wraps the evdns_nameserver_add() function by parsing a string as an IP
address and adds it as a nameserver.

**Result:** 0 if successful, or -1 if an error occurred

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_nameserver_ip_add().

see: evdns_nameserver_add()

**Call shape:**

```lm2
net\event\libevent\evdns_nameserver_ip_add(ip_as_string := input_ip_as_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns_compat.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L168) · [dns_compat.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L182)


<a id="method-capi_b64b653ea7facd00"></a>
## `evdns_resolv_conf_parse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `flags` | `int` | any of DNS_OPTION_NAMESERVERS\|DNS_OPTION_SEARCH\|DNS_OPTION_MISC\| DNS_OPTIONS_ALL |
| `filename` | `const char * const` | the path to the resolv.conf file |

```c
EVENT2_EXPORT_SYMBOL int evdns_resolv_conf_parse ( int flags , const char * const filename )
```

Parse a resolv.conf file.

The 'flags' parameter determines what information is parsed from the
resolv.conf file. See the man page for resolv.conf for the format of this
file.

The following directives are not parsed from the file: sortlist, rotate,
no-check-names, inet6, debug.

If this function encounters an error, the possible return values are: 1 =
failed to open file, 2 = failed to stat file, 3 = file too large, 4 = out of
memory, 5 = short read from file, 6 = no nameservers listed in the file

**Result:** 0 if successful, or various positive error codes if an error
occurred (see above)

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_resolv_conf_parse().

see: resolv.conf(3), evdns_config_windows_nameservers()

**Call shape:**

```lm2
net\event\libevent\evdns_resolv_conf_parse(flags := input_flags; filename := input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns_compat.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L270) · [dns_compat.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L296)


<a id="method-capi_040544eb9f3899d0"></a>
## `evdns_resolve_ipv4`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `name` | `const char *` | a DNS hostname |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `void *` | an argument to pass to the callback function |

```c
EVENT2_EXPORT_SYMBOL int evdns_resolve_ipv4 ( const char * name , int flags , evdns_callback_type callback , void * ptr )
```

Lookup an A record for a given name.

**Result:** 0 if successful, or -1 if an error occurred

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_resolve_ipv4().

see: evdns_resolve_ipv6(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6()

**Call shape:**

```lm2
net\event\libevent\evdns_resolve_ipv4(name := input_name; flags := input_flags; callback := input_callback; ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns_compat.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L184) · [dns_compat.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L199)


<a id="method-capi_e0a3d05a8394a85c"></a>
## `evdns_resolve_ipv6`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `name` | `const char *` | a DNS hostname |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `void *` | an argument to pass to the callback function |

```c
EVENT2_EXPORT_SYMBOL int evdns_resolve_ipv6 ( const char * name , int flags , evdns_callback_type callback , void * ptr )
```

Lookup an AAAA record for a given name.

**Result:** 0 if successful, or -1 if an error occurred

see: evdns_resolve_ipv4(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6()

**Call shape:**

```lm2
net\event\libevent\evdns_resolve_ipv6(name := input_name; flags := input_flags; callback := input_callback; ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns_compat.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L201) · [dns_compat.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L212)


<a id="method-capi_01dc36860f7d1a5b"></a>
## `evdns_resolve_reverse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `in` | `const struct in_addr *` | an IPv4 address |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `void *` | an argument to pass to the callback function |

```c
EVENT2_EXPORT_SYMBOL int evdns_resolve_reverse ( const struct in_addr * in , int flags , evdns_callback_type callback , void * ptr )
```

Lookup a PTR record for a given IP address.

**Result:** 0 if successful, or -1 if an error occurred

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_resolve_reverse().

see: evdns_resolve_reverse_ipv6()

**Call shape:**

```lm2
net\event\libevent\evdns_resolve_reverse(in := input_in; flags := input_flags; callback := input_callback; ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns_compat.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L217) · [dns_compat.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L232)


<a id="method-capi_9fb0ad58aaf8746d"></a>
## `evdns_resolve_reverse_ipv6`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `in` | `const struct in6_addr *` | an IPv6 address |
| `flags` | `int` | either 0, or DNS_QUERY_NO_SEARCH to disable searching for this query. |
| `callback` | `evdns_callback_type` | a callback function to invoke when the request is completed |
| `ptr` | `void *` | an argument to pass to the callback function |

```c
EVENT2_EXPORT_SYMBOL int evdns_resolve_reverse_ipv6 ( const struct in6_addr * in , int flags , evdns_callback_type callback , void * ptr )
```

Lookup a PTR record for a given IPv6 address.

**Result:** 0 if successful, or -1 if an error occurred

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_resolve_reverse_ipv6().

see: evdns_resolve_reverse_ipv6()

**Call shape:**

```lm2
net\event\libevent\evdns_resolve_reverse_ipv6(in := input_in; flags := input_flags; callback := input_callback; ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns_compat.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L234) · [dns_compat.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L249)


<a id="method-capi_981755167c6bbbd1"></a>
## `evdns_resume`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL int evdns_resume ( void )
```

Resume normal operation and continue any suspended resolve requests.

Re-attempt resolves left in limbo after an earlier call to
evdns_clear_nameservers_and_suspend().

**Result:** 0 if successful, or -1 if an error occurred

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_resume().

see: evdns_clear_nameservers_and_suspend()

**Call shape:**

```lm2
net\event\libevent\evdns_resume()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dns_compat.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L152) · [dns_compat.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L166)


<a id="method-capi_eb6a83188878671b"></a>
## `evdns_search_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `domain` | `const char *` | the domain to be added to the search list |

```c
EVENT2_EXPORT_SYMBOL void evdns_search_add ( const char * domain )
```

Add a domain to the list of search domains

**Native result:** `void`.

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_search_add().

**Call shape:**

```lm2
net\event\libevent\evdns_search_add(domain := input_domain)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns_compat.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L308) · [dns_compat.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L318)


<a id="method-capi_afe93db6ce0b69e1"></a>
## `evdns_search_clear`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL void evdns_search_clear ( void )
```

Clear the list of search domains.

**Native result:** `void`.

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_search_clear().

**Call shape:**

```lm2
net\event\libevent\evdns_search_clear()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dns_compat.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L298) · [dns_compat.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L306)


<a id="method-capi_f2e3f52ddc9703a3"></a>
## `evdns_search_ndots_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ndots` | `const int` | the new ndots parameter |

```c
EVENT2_EXPORT_SYMBOL void evdns_search_ndots_set ( const int ndots )
```

Set the 'ndots' parameter for searches.

Sets the number of dots which, when found in a name, causes
the first query to be without any search domain.

**Native result:** `void`.

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_search_ndots_set().

**Call shape:**

```lm2
net\event\libevent\evdns_search_ndots_set(ndots := input_ndots)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns_compat.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L320) · [dns_compat.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L333)


<a id="method-capi_381cc6042d1846c0"></a>
## `evdns_server_request_add_a_reply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evdns_server_request *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `addrs` | `const void *` | Parameter of the source C declaration. |
| `ttl` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_a_reply ( struct evdns_server_request * req , const char * name , int n , const void * addrs , int ttl )
```

exported function

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evdns_server_request_add_a_reply(req := input_req; name := input_name; n := input_n; addrs := input_addrs; ttl := input_ttl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:1849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1849) · [dns.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L671)


<a id="method-capi_2e5760c67a7bafc9"></a>
## `evdns_server_request_add_aaaa_reply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evdns_server_request *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `addrs` | `const void *` | Parameter of the source C declaration. |
| `ttl` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_aaaa_reply ( struct evdns_server_request * req , const char * name , int n , const void * addrs , int ttl )
```

exported function

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evdns_server_request_add_aaaa_reply(req := input_req; name := input_name; n := input_n; addrs := input_addrs; ttl := input_ttl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:1858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1858) · [dns.h:673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L673)


<a id="method-capi_b81c8bbe519985c0"></a>
## `evdns_server_request_add_cname_reply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evdns_server_request *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `cname` | `const char *` | Parameter of the source C declaration. |
| `ttl` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_cname_reply ( struct evdns_server_request * req , const char * name , const char * cname , int ttl )
```

exported function

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evdns_server_request_add_cname_reply(req := input_req; name := input_name; cname := input_cname; ttl := input_ttl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:1891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1891) · [dns.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L677)


<a id="method-capi_66b6066da8cddcab"></a>
## `evdns_server_request_add_ptr_reply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evdns_server_request *` | Parameter of the source C declaration. |
| `in` | `struct in_addr *` | Parameter of the source C declaration. |
| `inaddr_name` | `const char *` | Parameter of the source C declaration. |
| `hostname` | `const char *` | Parameter of the source C declaration. |
| `ttl` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_ptr_reply ( struct evdns_server_request * req , struct in_addr * in , const char * inaddr_name , const char * hostname , int ttl )
```

exported function

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evdns_server_request_add_ptr_reply(req := input_req; in := input_in; inaddr_name := input_inaddr_name; hostname := input_hostname; ttl := input_ttl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:1867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1867) · [dns.h:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L675)


<a id="method-capi_43ea2308600523bd"></a>
## `evdns_server_request_add_reply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evdns_server_request *` | Parameter of the source C declaration. |
| `section` | `int` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `type` | `int` | Parameter of the source C declaration. |
| `dns_class` | `int` | Parameter of the source C declaration. |
| `ttl` | `int` | Parameter of the source C declaration. |
| `datalen` | `int` | Parameter of the source C declaration. |
| `is_name` | `int` | Parameter of the source C declaration. |
| `data` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_reply ( struct evdns_server_request * req , int section , const char * name , int type , int dns_class , int ttl , int datalen , int is_name , const char * data )
```

Functions to add an answer to an in-progress DNS reply.

exported function

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evdns_server_request_add_reply(req := input_req; section := input_section; name := input_name; type := input_type; dns_class := input_dns_class; ttl := input_ttl; datalen := input_datalen; is_name := input_is_name; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:1776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1776) · [dns.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L666) · [dns.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L669)


<a id="method-capi_ac091d22e584d78b"></a>
## `evdns_server_request_drop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evdns_server_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_drop ( struct evdns_server_request * req )
```

Free a DNS request without sending back a reply.

exported function

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evdns_server_request_drop(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:2154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2154) · [dns.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L684) · [dns.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L688)


<a id="method-capi_0cbbb6b3e89a932b"></a>
## `evdns_server_request_get_requesting_addr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evdns_server_request *` | Parameter of the source C declaration. |
| `sa` | `struct sockaddr *` | Parameter of the source C declaration. |
| `addr_len` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_get_requesting_addr ( struct evdns_server_request * req , struct sockaddr * sa , int addr_len )
```

Get the address that made a DNS request.

exported function

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evdns_server_request_get_requesting_addr(req := input_req; sa := input_sa; addr_len := input_addr_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:2163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2163) · [dns.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L690) · [dns.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L694)


<a id="method-capi_a1a786dcc153bc7a"></a>
## `evdns_server_request_respond`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evdns_server_request *` | Parameter of the source C declaration. |
| `err` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_respond ( struct evdns_server_request * req , int err )
```

Send back a response to a DNS request, and free the request structure.

exported function

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evdns_server_request_respond(req := input_req; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:2006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2006) · [dns.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L679) · [dns.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L683)


<a id="method-capi_10e2d0e9ad3ea970"></a>
## `evdns_server_request_set_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evdns_server_request *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evdns_server_request_set_flags ( struct evdns_server_request * req , int flags )
```

Sets some flags in a reply we're building. Allows setting of the AA or RD flags

exported function

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evdns_server_request_set_flags(req := input_req; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evdns.c:1900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1900) · [dns.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L660) · [dns.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L664)


<a id="method-capi_14a2f8295f36de73"></a>
## `evdns_set_log_fn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fn` | `evdns_debug_log_fn_type` | the callback to be invoked when a log message is generated |

```c
EVENT2_EXPORT_SYMBOL void evdns_set_log_fn ( evdns_debug_log_fn_type fn )
```

Set the callback function to handle DNS log messages. If this callback is not set, evdns log messages are handled with the regular Libevent logging system.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evdns_set_log_fn(fn := input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L567) · [dns.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L575)


<a id="method-capi_7bc999be1e9ea6bd"></a>
## `evdns_set_option`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `option` | `const char *` | the name of the configuration option to be modified |
| `val` | `const char *` | the value to be set |
| `flags` | `int` | Ignored. |

```c
EVENT2_EXPORT_SYMBOL int evdns_set_option ( const char * option , const char * val , int flags )
```

Set the value of a configuration option.

The currently available configuration options are:

ndots, timeout, max-timeouts, max-inflight, and attempts

**Result:** 0 if successful, or -1 if an error occurred

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_set_option().

**Call shape:**

```lm2
net\event\libevent\evdns_set_option(option := input_option; val := input_val; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns_compat.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L251) · [dns_compat.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L268)


<a id="method-capi_e681641ccf39b6aa"></a>
## `evdns_set_random_bytes_fn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fn` | `void ( * ) ( char * , size_t )` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evdns_set_random_bytes_fn ( void ( * fn ) ( char * , size_t ) )
```

Set a callback used to generate random bytes. By default, we use the same function as passed to evdns_set_transaction_id_fn to generate bytes two at a time. If a function is provided here, it's also used to generate transaction IDs.

NOTE: This function has no effect in Libevent 2.0.4-alpha and later,
since Libevent now provides its own secure RNG.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evdns_set_random_bytes_fn(fn := input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L590) · [dns.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L600)


<a id="method-capi_95dccda8052e2146"></a>
## `evdns_set_transaction_id_fn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fn` | `ev_uint16_t ( * ) ( void )` | the new callback, or NULL to use the default.  NOTE: This function has no effect in Libevent 2.0.4-alpha and later, since Libevent now provides its own secure RNG. |

```c
EVENT2_EXPORT_SYMBOL void evdns_set_transaction_id_fn ( ev_uint16_t ( * fn ) ( void ) )
```

Set a callback that will be invoked to generate transaction IDs. By default, we pick transaction IDs based on the current clock time, which is bad for security.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evdns_set_transaction_id_fn(fn := input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L577) · [dns.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L588)


<a id="method-capi_b761cb3f5bd608a4"></a>
## `evdns_shutdown`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fail_requests` | `int` | if zero, active requests will be aborted; if non-zero, active requests will return DNS_ERR_SHUTDOWN. |

```c
EVENT2_EXPORT_SYMBOL void evdns_shutdown ( int fail_requests )
```

Shut down the asynchronous DNS resolver and terminate all active requests.

If the 'fail_requests' option is enabled, all active requests will return
an empty result with the error flag set to DNS_ERR_SHUTDOWN. Otherwise,
the requests will be silently discarded.

**Native result:** `void`.

deprecated: This function is deprecated because it does not allow the
caller to specify which evdns_base it applies to.  The recommended
function is evdns_base_shutdown().

see: evdns_init()

**Call shape:**

```lm2
net\event\libevent\evdns_shutdown(fail_requests := input_fail_requests)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns_compat.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L84) · [dns_compat.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L100)


<a id="method-capi_aa37703d68629e10"></a>
## `event_active`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ev` | `struct event *` | an event to make active. |
| `res` | `int` | a set of flags to pass to the event's callback. |
| `ncalls` | `short` | an obsolete argument: this is ignored. |

```c
EVENT2_EXPORT_SYMBOL void event_active ( struct event * ev , int res , short ncalls )
```

Make an event active.

You can use this function on a pending or a non-pending event to make it
active, so that its callback will be run by event_base_dispatch() or
event_base_loop().

One common use in multithreaded programs is to wake the thread running
event_base_loop() from another thread.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\active(ev := input_ev; res := input_res; ncalls := input_ncalls)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1276) · [event.h:1291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1291)


<a id="method-capi_2778bef8bf38c4f4"></a>
## `event_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ev` | `struct event *` | an event struct initialized via event_assign() or event_new() |
| `timeout` | `const struct timeval *` | the maximum amount of time to wait for the event, or NULL to wait forever |

```c
EVENT2_EXPORT_SYMBOL int event_add ( struct event * ev , const struct timeval * timeout )
```

Add an event to the set of pending events.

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

**Result:** 0 if successful, or -1 if an error occurred

see: event_del(), event_assign(), event_new()

**Call shape:**

```lm2
net\event\libevent\add(ev := input_ev; timeout := input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1211) · [event.h:1233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1233)


<a id="method-capi_51b37fa35eef5070"></a>
## `event_assign`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event *` | Parameter of the source C declaration. |
| `arg2` | `struct event_base *` | Parameter of the source C declaration. |
| `arg3` | `evutil_socket_t` | Parameter of the source C declaration. |
| `arg4` | `short` | Parameter of the source C declaration. |
| `arg5` | `event_callback_fn` | Parameter of the source C declaration. |
| `arg6` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_assign ( struct event * , struct event_base * , evutil_socket_t , short , event_callback_fn , void * )
```

Prepare a new, already-allocated event structure to be added.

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

**Result:** 0 if success, or -1 on invalid arguments.

see: event_new(), event_add(), event_del(), event_base_once(),
event_get_struct_event_size()

**Call shape:**

```lm2
net\event\libevent\assign(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1093) · [event.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1132)


<a id="method-capi_cfa23c3fd857adaf"></a>
## `event_base_active_by_fd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | the event_base on which to activate the events. |
| `fd` | `evutil_socket_t` | An fd to active events on. |
| `events` | `short` | One or more of EV_{READ,WRITE,TIMEOUT}. |

```c
EVENT2_EXPORT_SYMBOL void event_base_active_by_fd ( struct event_base * base , evutil_socket_t fd , short events )
```

Activates all pending events for the given fd and event mask.

This function activates pending events only.  Events which have not been
added will not become active.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\base_active_by_fd(base := input_base; fd := input_fd; events := input_events)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1562) · [event.h:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1573)


<a id="method-capi_62734ad1bcca81ce"></a>
## `event_base_active_by_signal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | the event_base on which to activate the events. |
| `sig` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void event_base_active_by_signal ( struct event_base * base , int sig )
```

Activates all pending signals with a given signal number

This function activates pending events only.  Events which have not been
added will not become active.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\base_active_by_signal(base := input_base; sig := input_sig)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1575) · [event.h:1585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1585)


<a id="method-capi_32409816402c5b1f"></a>
## `event_base_dispatch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_dispatch ( struct event_base * )
```

Event dispatching loop

This loop will run the event base until either there are no more pending or
active, or until something calls event_base_loopbreak() or
event_base_loopexit().

**Result:** 0 if successful, -1 if an error occurred, or 1 if we exited because
no events were pending or active.

see: event_base_loop()

**Call shape:**

```lm2
net\event\libevent\base_dispatch(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L359) · [event.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L373)


<a id="method-capi_c84316023cb6570f"></a>
## `event_base_dump_events`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |
| `arg2` | `FILE *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void event_base_dump_events ( struct event_base * , FILE * )
```

Writes a human-readable description of all inserted and/or active events to a provided stdio stream.

This is intended for debugging; its format is not guaranteed to be the same
between libevent versions.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\base_dump_events(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1548) · [event.h:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1559)


<a id="method-capi_16e4f7480de8b912"></a>
## `event_base_foreach_event`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | An event_base on which to scan the events. |
| `fn` | `event_base_foreach_event_cb` | A callback function to receive the events. |
| `arg` | `void *` | An argument passed to the callback function. |

```c
EVENT2_EXPORT_SYMBOL int event_base_foreach_event ( struct event_base * base , event_base_foreach_event_cb fn , void * arg )
```

Iterate over all added or active events events in an event loop, and invoke a given callback on each one.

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

**Result:** 0 if we iterated over every event, or the value returned by the
callback function if the loop exited early.

**Call shape:**

```lm2
net\event\libevent\base_foreach_event(base := input_base; fn := input_fn; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1592) · [event.h:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1618)


<a id="method-capi_4a48b24cff169686"></a>
## `event_base_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void event_base_free ( struct event_base * )
```

Deallocate all memory associated with an event_base, and free the base.

Note that this function will not close any fds or free any memory passed
to event_new as the argument to callback.

If there are any pending finalizer callbacks, this function will invoke
them.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\base_free(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L680) · [event.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L692)


<a id="method-capi_09bd217470e59479"></a>
## `event_base_free_nofinalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void event_base_free_nofinalize ( struct event_base * )
```

As event_base_free, but do not run finalizers.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\base_free_nofinalize(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L694) · [event.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L698)


<a id="method-capi_92c9cde96a6fb1d2"></a>
## `event_base_get_features`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `const struct event_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_get_features ( const struct event_base * base )
```

Return a bitmask of the features implemented by an event base. This will be a bitwise OR of one or more of the values of event_method_feature

**Native result:** `int`.

see: event_method_feature

**Call shape:**

```lm2
net\event\libevent\base_get_features(base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L576) · [event.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L584)


<a id="method-capi_2b7b0bbd45a3ad46"></a>
## `event_base_get_max_events`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |
| `arg2` | `unsigned int` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_get_max_events ( struct event_base * , unsigned int , int )
```

Get the maximum number of events in a given event_base as specified in the flags.

**Result:** the number of events specified in the flags

**Call shape:**

```lm2
net\event\libevent\base_get_max_events(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L443) · [event.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L454)


<a id="method-capi_59469cea266f6a57"></a>
## `event_base_get_method`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct event_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const char * event_base_get_method ( const struct event_base * )
```

Get the kernel event notification mechanism used by Libevent.

**Result:** a string identifying the kernel event mechanism (kqueue, epoll, etc.)

**Call shape:**

```lm2
net\event\libevent\base_get_method(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L375) · [event.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L382)


<a id="method-capi_908f177a39f2cda5"></a>
## `event_base_get_npriorities`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `eb` | `struct event_base *` | the event_base structure returned by event_base_new() |

```c
EVENT2_EXPORT_SYMBOL int event_base_get_npriorities ( struct event_base * eb )
```

Get the number of different event priorities.

**Result:** Number of different event priorities

see: event_base_priority_init()

**Call shape:**

```lm2
net\event\libevent\base_get_npriorities(eb := input_eb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1471) · [event.h:1479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1479)


<a id="method-capi_f39065169f2b00fa"></a>
## `event_base_get_num_events`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |
| `arg2` | `unsigned int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_get_num_events ( struct event_base * , unsigned int )
```

Gets the number of events in event_base, as specified in the flags.

Since event base has some internal events added to make some of its
functionalities work, EVENT_BASE_COUNT_ADDED may return more than the
number of events you added using event_add().

If you pass EVENT_BASE_COUNT_ACTIVE and EVENT_BASE_COUNT_ADDED together, an
active event will be counted twice. However, this might not be the case in
future libevent versions.  The return value is an indication of the work
load, but the user shouldn't rely on the exact value as this may change in
the future.

**Result:** the number of events specified in the flags

**Call shape:**

```lm2
net\event\libevent\base_get_num_events(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L422) · [event.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L441)


<a id="method-capi_6dda938c70b4c28b"></a>
## `event_base_get_running_event`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct event * event_base_get_running_event ( struct event_base * base )
```

If called from within the callback for an event, returns that event.

The behavior of this function is not defined when called from outside the
callback function for an event.

**Native result:** `struct event *`.

**Call shape:**

```lm2
net\event\libevent\base_get_running_event(base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1309) · [event.h:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1316)


<a id="method-capi_1076e3ce8a395c35"></a>
## `event_base_gettimeofday_cached`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | Parameter of the source C declaration. |
| `tv` | `struct timeval *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_gettimeofday_cached ( struct event_base * base , struct timeval * tv )
```

Sets 'tv' to the current time (as returned by gettimeofday()), looking at the cached value in 'base' if possible, and calling gettimeofday() or clock_gettime() as appropriate if there is no cached time.

Generally, this value will only be cached while actually
processing event callbacks, and may be very inaccurate if your
callbacks take a long time to execute.

Returns 0 on success, negative on failure.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\base_gettimeofday_cached(base := input_base; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1621) · [event.h:1633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1633)


<a id="method-capi_f4c02001c59e8b83"></a>
## `event_base_got_break`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_got_break ( struct event_base * )
```

Checks if the event loop was told to abort immediately by event_base_loopbreak().

This function will return true for an event_base at every point after
event_base_loopbreak() is called, until the event loop is next entered.

**Result:** true if event_base_loopbreak() was called on this event base,
or 0 otherwise

see: event_base_loopbreak()
see: event_base_got_exit()

**Call shape:**

```lm2
net\event\libevent\base_got_break(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L897) · [event.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L910)


<a id="method-capi_31fd4ec49747bbb6"></a>
## `event_base_got_exit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_got_exit ( struct event_base * )
```

Checks if the event loop was told to exit by event_base_loopexit().

This function will return true for an event_base at every point after
event_loopexit() is called, until the event loop is next entered.

**Result:** true if event_base_loopexit() was called on this event base,
or 0 otherwise

see: event_base_loopexit()
see: event_base_got_break()

**Call shape:**

```lm2
net\event\libevent\base_got_exit(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L882) · [event.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L895)


<a id="method-capi_4fef9bfbb6a0040c"></a>
## `event_base_init_common_timeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | Parameter of the source C declaration. |
| `duration` | `const struct timeval *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const struct timeval * event_base_init_common_timeout ( struct event_base * base , const struct timeval * duration )
```

Prepare an event_base to use a large number of timeouts with the same duration.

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

**Native result:** `const struct timeval *`.

**Call shape:**

```lm2
net\event\libevent\base_init_common_timeout(base := input_base; duration := input_duration)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1492) · [event.h:1512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1512)


<a id="method-capi_078414b9fe964ae4"></a>
## `event_base_loop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |
| `arg2` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_loop ( struct event_base * , int )
```

Wait for events to become active, and run their callbacks.

This is a more flexible version of event_base_dispatch().

By default, this loop will run the event base until either there are no more
pending or active events, or until something calls event_base_loopbreak() or
event_base_loopexit().  You can override this behavior with the 'flags'
argument.

**Result:** 0 if successful, -1 if an error occurred, or 1 if we exited because
no events were pending or active.

see: event_base_loopexit(), event_base_dispatch(), EVLOOP_ONCE,
EVLOOP_NONBLOCK

**Call shape:**

```lm2
net\event\libevent\base_loop(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L807) · [event.h:826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L826)


<a id="method-capi_484f1091a0b8b1ba"></a>
## `event_base_loopbreak`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_loopbreak ( struct event_base * )
```

Abort the active event_base_loop() immediately.

event_base_loop() will abort the loop after the next event is completed;
event_base_loopbreak() is typically invoked from this event's callback.
This behavior is analogous to the "break;" statement.

Subsequent invocations of event_base_loop() will proceed normally.

**Result:** 0 if successful, or -1 if an error occurred

see: event_base_loopexit()

**Call shape:**

```lm2
net\event\libevent\base_loopbreak(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L846) · [event.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L860)


<a id="method-capi_cfa33e90186fe5db"></a>
## `event_base_loopcontinue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_loopcontinue ( struct event_base * )
```

Tell the active event_base_loop() to scan for new events immediately.

Calling this function makes the currently active event_base_loop()
start the loop over again (scanning for new events) after the current
event callback finishes.  If the event loop is not running, this
function has no effect.

event_base_loopbreak() is typically invoked from this event's callback.
This behavior is analogous to the "continue;" statement.

Subsequent invocations of event loop will proceed normally.

**Result:** 0 if successful, or -1 if an error occurred

see: event_base_loopbreak()

**Call shape:**

```lm2
net\event\libevent\base_loopcontinue(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L862) · [event.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L880)


<a id="method-capi_6198be5e3c1b5d10"></a>
## `event_base_loopexit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |
| `arg2` | `const struct timeval *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_loopexit ( struct event_base * , const struct timeval * )
```

Exit the event loop after the specified time

The next event_base_loop() iteration after the given timer expires will
complete normally (handling all queued events) then exit without
blocking for events again.

Subsequent invocations of event_base_loop() will proceed normally.

**Result:** 0 if successful, or -1 if an error occurred

see: event_base_loopbreak()

**Call shape:**

```lm2
net\event\libevent\base_loopexit(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L828) · [event.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L844)


<a id="method-capi_085861865ad929fa"></a>
## `event_base_new`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL struct event_base * event_base_new ( void )
```

Create and return a new event_base to use with the rest of Libevent.

**Result:** a new event_base on success, or NULL on failure.

see: event_base_free(), event_base_new_with_config()

**Call shape:**

```lm2
net\event\libevent\base_new()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [event.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L336) · [event.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L344)


<a id="method-capi_ee64172afe9db741"></a>
## `event_base_new_with_config`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct event_config *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct event_base * event_base_new_with_config ( const struct event_config * )
```

Initialize the event API.

Use event_base_new_with_config() to initialize a new event base, taking
the specified configuration under consideration.  The configuration object
can currently be used to avoid certain event notification mechanisms.

**Result:** an initialized event_base that can be used to registering events,
or NULL if no event base can be created with the requested event_config.

see: event_base_new(), event_base_free(), event_init(), event_assign()

**Call shape:**

```lm2
net\event\libevent\base_new_with_config(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L665) · [event.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L678)


<a id="method-capi_cc31fc81ea9fdc12"></a>
## `event_base_once`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |
| `arg2` | `evutil_socket_t` | Parameter of the source C declaration. |
| `arg3` | `short` | Parameter of the source C declaration. |
| `arg4` | `event_callback_fn` | Parameter of the source C declaration. |
| `arg5` | `void *` | Parameter of the source C declaration. |
| `arg6` | `const struct timeval *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_once ( struct event_base * , evutil_socket_t , short , event_callback_fn , void * , const struct timeval * )
```

Schedule a one-time event

The function event_base_once() is similar to event_new().  However, it
schedules a callback to be called exactly once, and does not require the
caller to prepare an event structure.

Note that in Libevent 2.0 and earlier, if the event is never triggered, the
internal memory used to hold it will never be freed.  In Libevent 2.1,
the internal memory will get freed by event_base_free() if the event
is never triggered.  The 'arg' value, however, will not get freed in either
case--you'll need to free that on your own if you want it to go away.

**Result:** 0 if successful, or -1 if an error occurred

**Call shape:**

```lm2
net\event\libevent\base_once(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1184) · [event.h:1209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1209)


<a id="method-capi_3477461d34689354"></a>
## `event_base_priority_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |
| `arg2` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_priority_init ( struct event_base * , int )
```

Set the number of different event priorities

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

**Result:** 0 if successful, or -1 if an error occurred

see: event_priority_set()

**Call shape:**

```lm2
net\event\libevent\base_priority_init(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1441) · [event.h:1469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1469)


<a id="method-capi_fcecdccc8b9e7b79"></a>
## `event_base_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |
| `arg2` | `struct event *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_set ( struct event_base * , struct event * )
```

Associate a different event base with an event.

The event to be associated must not be currently active or pending.

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\base_set(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L777) · [event.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L787)


<a id="method-capi_3ab997edb248fb3a"></a>
## `event_base_update_cache_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_base_update_cache_time ( struct event_base * base )
```

Update cached_tv in the 'base' to the current time

You can use this function is useful for selectively increasing
the accuracy of the cached time value in 'base' during callbacks
that take a long time to execute.

This function has no effect if the base is currently not in its
event loop, or if timeval caching is disabled via
EVENT_BASE_FLAG_NO_CACHE_TIME.

**Result:** 0 on success, -1 on failure

**Call shape:**

```lm2
net\event\libevent\base_update_cache_time(base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1636) · [event.h:1649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1649)


<a id="method-capi_eb8d012952d41e6d"></a>
## `event_config_avoid_method`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cfg` | `struct event_config *` | the event configuration object |
| `method` | `const char *` | the name of the event method to avoid |

```c
EVENT2_EXPORT_SYMBOL int event_config_avoid_method ( struct event_config * cfg , const char * method )
```

Enters an event method that should be avoided into the configuration.

This can be used to avoid event mechanisms that do not support certain
file descriptor types, or for debugging to avoid certain event
mechanisms.  An application can make use of multiple event bases to
accommodate incompatible file descriptor types.

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\config_avoid_method(cfg := input_cfg; method := input_method)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L477) · [event.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L490)


<a id="method-capi_ac141703798839e9"></a>
## `event_config_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cfg` | `struct event_config *` | the event configuration object to be freed. |

```c
EVENT2_EXPORT_SYMBOL void event_config_free ( struct event_config * cfg )
```

Deallocates all memory associated with an event configuration object

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\config_free(cfg := input_cfg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L469) · [event.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L475)


<a id="method-capi_112cf53faa61fce1"></a>
## `event_config_new`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL struct event_config * event_config_new ( void )
```

Allocates a new event configuration object.

The event configuration object can be used to change the behavior of
an event base.

**Result:** an event_config object that can be used to store configuration, or
NULL if an error is encountered.

see: event_base_new_with_config(), event_config_free(), event_config

**Call shape:**

```lm2
net\event\libevent\config_new()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [event.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L456) · [event.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L467)


<a id="method-capi_5e070aac9bcbdc0f"></a>
## `event_config_require_features`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cfg` | `struct event_config *` | the event configuration object |
| `feature` | `int` | a bitfield of one or more event_method_feature values. Replaces values from previous calls to this function. |

```c
EVENT2_EXPORT_SYMBOL int event_config_require_features ( struct event_config * cfg , int feature )
```

Enters a required event method feature that the application demands.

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

**Result:** 0 on success, -1 on failure.

see: event_method_feature, event_base_new_with_config()

**Call shape:**

```lm2
net\event\libevent\config_require_features(cfg := input_cfg; feature := input_feature)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L586) · [event.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L609)


<a id="method-capi_0caeb88ecdeb45ba"></a>
## `event_config_set_flag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cfg` | `struct event_config *` | Parameter of the source C declaration. |
| `flag` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_config_set_flag ( struct event_config * cfg , int flag )
```

Sets one or more flags to configure what parts of the eventual event_base will be initialized, and how they'll work.

**Native result:** `int`.

see: event_base_config_flags, event_base_new_with_config()

**Call shape:**

```lm2
net\event\libevent\config_set_flag(cfg := input_cfg; flag := input_flag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L611) · [event.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L618)


<a id="method-capi_f9bfeda706c15992"></a>
## `event_config_set_max_dispatch_interval`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cfg` | `struct event_config *` | The event_base configuration object. |
| `max_interval` | `const struct timeval *` | An interval after which Libevent should stop running callbacks and check for more events, or NULL if there should be no such interval. |
| `max_callbacks` | `int` | A number of callbacks after which Libevent should stop running callbacks and check for more events, or -1 if there should be no such limit. |
| `min_priority` | `int` | A priority below which max_interval and max_callbacks should not be enforced.  If this is set to 0, they are enforced for events of every priority; if it's set to 1, they're enforced for events of priority 1 and above, and so on. |

```c
EVENT2_EXPORT_SYMBOL int event_config_set_max_dispatch_interval ( struct event_config * cfg , const struct timeval * max_interval , int max_callbacks , int min_priority )
```

Record an interval and/or a number of callbacks after which the event base should check for new events. By default, the event base will run as many events are as activated at the highest activated priority before checking for new events. If you configure it by setting max_interval, it will check the time after each callback, and not allow more than max_interval to elapse before checking for new events. If you configure it by setting max_callbacks to a value >= 0, it will run no more than max_callbacks callbacks before checking for new events.

This option can decrease the latency of high-priority events, and
avoid priority inversions where multiple low-priority events keep us from
polling for high-priority events, but at the expense of slightly decreasing
the throughput.  Use it with caution!

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\config_set_max_dispatch_interval(cfg := input_cfg; max_interval := input_max_interval; max_callbacks := input_max_callbacks; min_priority := input_min_priority)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L632) · [event.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L661)


<a id="method-capi_04f0409438304710"></a>
## `event_config_set_num_cpus_hint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cfg` | `struct event_config *` | the event configuration object |
| `cpus` | `int` | the number of cpus |

```c
EVENT2_EXPORT_SYMBOL int event_config_set_num_cpus_hint ( struct event_config * cfg , int cpus )
```

Records a hint for the number of CPUs in the system. This is used for tuning thread pools, etc, for optimal performance. In Libevent 2.0, it is only on Windows, and only when IOCP is in use.

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\config_set_num_cpus_hint(cfg := input_cfg; cpus := input_cpus)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L620) · [event.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L630)


<a id="method-capi_119b9432b55ba9d2"></a>
## `event_debug_unassign`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void event_debug_unassign ( struct event * )
```

When debugging mode is enabled, informs Libevent that an event should no longer be considered as assigned. When debugging mode is not enabled, does nothing.

This function must only be called on a non-added event.

**Native result:** `void`.

see: event_enable_debug_mode()

**Call shape:**

```lm2
net\event\libevent\debug_unassign(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L324) · [event.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L334)


<a id="method-capi_ed45d876d0d16da8"></a>
## `event_del`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_del ( struct event * )
```

Remove an event from the set of monitored events.

The function event_del() will cancel the event in the argument ev.  If the
event has already executed or has never been added the call will have no
effect.

**Result:** 0 if successful, or -1 if an error occurred

see: event_add()

**Call shape:**

```lm2
net\event\libevent\del(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1247) · [event.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1259)


<a id="method-capi_18d4867401e46262"></a>
## `event_del_block`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ev` | `struct event *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_del_block ( struct event * ev )
```

As event_del(), but always blocks while the event's callback is running in another thread, even if the event was constructed with the EV_FINALIZE flag.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\del_block(ev := input_ev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1268) · [event.h:1274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1274)


<a id="method-capi_bdf387f0cc5f561c"></a>
## `event_del_noblock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ev` | `struct event *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_del_noblock ( struct event * ev )
```

As event_del(), but never blocks while the event's callback is running in another thread, even if the event was constructed without the EV_FINALIZE flag.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\del_noblock(ev := input_ev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1261) · [event.h:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1267)


<a id="method-capi_714cab424469dae7"></a>
## `event_dispatch`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL int event_dispatch ( void )
```

Loop to process events.

Like event_base_dispatch(), but uses the "current" base.

Wait continuously for events.  We exit only if no events are left.

**Native result:** `int`.

deprecated: This function is deprecated because it is easily confused by
multiple calls to event_init(), and because it is not safe for
multithreaded use.  The replacement is event_base_dispatch().

see: event_base_dispatch(), event_init()

**Call shape:**

```lm2
net\event\libevent\dispatch()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [event.c:1818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1818) · [event_compat.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L77) · [event_compat.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L89)


<a id="method-capi_efc3bbd289e3c4ab"></a>
## `event_enable_debug_logging`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `which` | `ev_uint32_t` | Controls which debug messages are turned on.  This option is unused for now; for forward compatibility, you must pass in the constant "EVENT_DBG_ALL" to turn debugging logs on, or "EVENT_DBG_NONE" to turn debugging logs off. |

```c
EVENT2_EXPORT_SYMBOL void event_enable_debug_logging ( ev_uint32_t which )
```

Turn on debugging logs and have them sent to the default log handler.

This is a global setting; if you are going to call it, you must call this
before any calls that create an event-base.  You must call it before any
multithreaded use of Libevent.

Debug logs are verbose.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\enable_debug_logging(which := input_which)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L760) · [event.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L775)


<a id="method-capi_e9b803f2008e5ae7"></a>
## `event_enable_debug_mode`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL void event_enable_debug_mode ( void )
```

Enable some relatively expensive debugging checks in Libevent that would normally be turned off. Generally, these checks cause code that would otherwise crash mysteriously to fail earlier with an assertion failure. Note that this method MUST be called before any events or event_bases have been created.

Debug mode can currently catch the following errors:
An event is re-assigned while it is added
Any function is called on a non-assigned event

Note that debugging mode uses memory to track every event that has been
initialized (via event_assign, event_set, or event_new) but not yet
released (via event_free or event_debug_unassign).  If you want to use
debug mode, and you find yourself running out of memory, you will need
to use event_debug_unassign to explicitly stop tracking events that
are no longer considered set-up.

**Native result:** `void`.

see: event_debug_unassign()

**Call shape:**

```lm2
net\event\libevent\enable_debug_mode()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [event.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L301) · [event.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L322)


<a id="method-capi_1f6439cc0eccf628"></a>
## `event_finalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `unsigned` | Parameter of the source C declaration. |
| `arg2` | `struct event *` | Parameter of the source C declaration. |
| `arg3` | `event_finalize_callback_fn` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_finalize ( unsigned , struct event * , event_finalize_callback_fn )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\finalize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1179)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc8d1f5cbcad48ff"></a>
## `event_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void event_free ( struct event * )
```

Deallocate a struct event * returned by event_new().

If the event is pending or active, this function makes it non-pending
and non-active first.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\free(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1134) · [event.h:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1141)


<a id="method-capi_746a868276127e3e"></a>
## `event_free_finalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `unsigned` | Parameter of the source C declaration. |
| `arg2` | `struct event *` | Parameter of the source C declaration. |
| `arg3` | `event_finalize_callback_fn` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_free_finalize ( unsigned , struct event * , event_finalize_callback_fn )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\free_finalize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1181)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b312bc72d410bb17"></a>
## `event_get_assignment`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `event` | `const struct event *` | Parameter of the source C declaration. |
| `base_out` | `struct event_base * *` | Parameter of the source C declaration. |
| `fd_out` | `evutil_socket_t *` | Parameter of the source C declaration. |
| `events_out` | `short *` | Parameter of the source C declaration. |
| `callback_out` | `event_callback_fn *` | Parameter of the source C declaration. |
| `arg_out` | `void * *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void event_get_assignment ( const struct event * event , struct event_base * * base_out , evutil_socket_t * fd_out , short * events_out , event_callback_fn * callback_out , void * * arg_out )
```

Extract _all_ of arguments given to construct a given event. The event_base is copied into *base_out, the fd is copied into *fd_out, and so on.

If any of the "_out" arguments is NULL, it will be ignored.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\get_assignment(event := input_event; base_out := input_base_out; fd_out := input_fd_out; events_out := input_events_out; callback_out := input_callback_out; arg_out := input_arg_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1379) · [event.h:1387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1387)


<a id="method-capi_876d5ec66524be9a"></a>
## `event_get_base`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ev` | `const struct event *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct event_base * event_get_base ( const struct event * ev )
```

Get the event_base associated with an event.

**Native result:** `struct event_base *`.

**Call shape:**

```lm2
net\event\libevent\get_base(ev := input_ev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1348) · [event.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1352)


<a id="method-capi_2754c559ffe777be"></a>
## `event_get_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ev` | `const struct event *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL event_callback_fn event_get_callback ( const struct event * ev )
```

Return the callback assigned to an event.

**Native result:** `event_callback_fn`.

**Call shape:**

```lm2
net\event\libevent\get_callback(ev := input_ev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1360) · [event.h:1364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1364)


<a id="method-capi_af6efc3fea85cb56"></a>
## `event_get_callback_arg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ev` | `const struct event *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void * event_get_callback_arg ( const struct event * ev )
```

Return the callback argument assigned to an event.

**Native result:** `void *`.

**Call shape:**

```lm2
net\event\libevent\get_callback_arg(ev := input_ev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1366) · [event.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1370)


<a id="method-capi_04636c34fce4a57e"></a>
## `event_get_events`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ev` | `const struct event *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL short event_get_events ( const struct event * ev )
```

Return the events (EV_READ, EV_WRITE, etc) assigned to an event.

**Native result:** `short`.

**Call shape:**

```lm2
net\event\libevent\get_events(ev := input_ev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1354) · [event.h:1358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1358)


<a id="method-capi_02b8e224202ffb03"></a>
## `event_get_fd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ev` | `const struct event *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL evutil_socket_t event_get_fd ( const struct event * ev )
```

Get the socket or signal assigned to an event, or -1 if the event has no socket.

**Native result:** `evutil_socket_t`.

**Call shape:**

```lm2
net\event\libevent\get_fd(ev := input_ev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1341) · [event.h:1346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1346)


<a id="method-capi_8de02d7f0609a3eb"></a>
## `event_get_method`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL const char * event_get_method ( void )
```

Get the kernel event notification mechanism used by Libevent.

No thread-safe interface needed - the information should be the same
for all threads.

**Native result:** `const char *`.

deprecated: This function is obsolete, and has been replaced by
event_base_get_method(). Its use is deprecated because it relies on the
"current" base configured by event_init().

see: event_base_get_method()

**Call shape:**

```lm2
net\event\libevent\get_method()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [event.c:3481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L3481) · [event_compat.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L151) · [event_compat.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L161)


<a id="method-capi_eedf035434ef784a"></a>
## `event_get_priority`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ev` | `const struct event *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_get_priority ( const struct event * ev )
```

Return the priority of an event.

**Native result:** `int`.

see: event_priority_init(), event_get_priority()

**Call shape:**

```lm2
net\event\libevent\get_priority(ev := input_ev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1372) · [event.h:1377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1377)


<a id="method-capi_ccce22e58de3d749"></a>
## `event_get_struct_event_size`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL size_t event_get_struct_event_size ( void )
```

Return the size of struct event that the Libevent library was compiled with.

This will be NO GREATER than sizeof(struct event) if you're running with
the same version of Libevent that your application was built with, but
otherwise might not.

Note that it might be SMALLER than sizeof(struct event) if some future
version of Libevent adds extra padding to the end of struct event.
We might do this to help ensure ABI-compatibility between different
versions of Libevent.

**Native result:** `size_t`.

**Call shape:**

```lm2
net\event\libevent\get_struct_event_size()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [event.h:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1391) · [event.h:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1405)


<a id="method-capi_565dea319d22dc70"></a>
## `event_get_supported_methods`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL const char * * event_get_supported_methods ( void )
```

Gets all event notification mechanisms supported by Libevent.

This functions returns the event mechanism in order preferred by
Libevent.  Note that this list will include all backends that
Libevent has compiled-in support for, and will not necessarily check
your OS to see whether it has the required resources.

**Result:** an array with pointers to the names of support methods.
The end of the array is indicated by a NULL pointer.  If an
error is encountered NULL is returned.

**Call shape:**

```lm2
net\event\libevent\get_supported_methods()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [event.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L384) · [event.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L397)


<a id="method-capi_282483f696452efa"></a>
## `event_get_version`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL const char * event_get_version ( void )
```

Get the Libevent version.

Note that this will give you the version of the library that you're
currently linked against, not the version of the headers that you've
compiled against.

Functions for debugging

**Result:** a string containing the version number of Libevent

**Call shape:**

```lm2
net\event\libevent\get_version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [event.c:3467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L3467) · [event.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1407) · [event.h:1417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1417)


<a id="method-capi_b2418429c3610cc0"></a>
## `event_get_version_number`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL ev_uint32_t event_get_version_number ( void )
```

Return a numeric representation of Libevent's version.

Note that this will give you the version of the library that you're
currently linked against, not the version of the headers you've used to
compile.

The format uses one byte each for the major, minor, and patchlevel parts of
the version number.  The low-order byte is unused.  For example, version
2.0.1-alpha has a numeric representation of 0x02000100

**Native result:** `ev_uint32_t`.

**Call shape:**

```lm2
net\event\libevent\get_version_number()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [event.h:1419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1419) · [event.h:1431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1431)


<a id="method-capi_eee68f0be5c6c451"></a>
## `event_gettime_monotonic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | Parameter of the source C declaration. |
| `tp` | `struct timeval *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_gettime_monotonic ( struct event_base * base , struct timeval * tp )
```

Query the current monotonic time from a the timer for a struct event_base.

Get the monotonic time for this event_base' timer

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\gettime_monotonic(base := input_base; tp := input_tp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.c:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1088) · [event.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L399) · [event.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L403)


<a id="method-capi_69f3cf2b2df44ac0"></a>
## `event_init`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL struct event_base * event_init ( void )
```

Initialize the event API.

The event API needs to be initialized with event_init() before it can be
used.  Sets the global current base that gets used for events that have no
base associated with them.

**Native result:** `struct event_base *`.

deprecated: This function is deprecated because it replaces the "current"
event_base, and is totally unsafe for multithreaded use.  The replacement
is event_base_new().

see: event_base_set(), event_base_new()

**Call shape:**

```lm2
net\event\libevent\init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [event_compat.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L61) · [event_compat.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L75)


<a id="method-capi_9ac9ba8148ed8528"></a>
## `event_initialized`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ev` | `const struct event *` | an event structure to be tested |

```c
EVENT2_EXPORT_SYMBOL int event_initialized ( const struct event * ev )
```

Test if an event structure might be initialized.

The event_initialized() function can be used to check if an event has been
initialized.

Warning: This function is only useful for distinguishing a zeroed-out
piece of memory from an initialized event, it can easily be confused by
uninitialized memory.  Thus, it should ONLY be used to distinguish an
initialized event from zero.

**Result:** 1 if the structure might be initialized, or 0 if it has not been
initialized

**Call shape:**

```lm2
net\event\libevent\initialized(ev := input_ev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1318) · [event.h:1334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1334)


<a id="method-capi_b78a67b32c0d5076"></a>
## `event_loop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_loop ( int )
```

Handle events.

This function behaves like event_base_loop(), but uses the "current" base

not thread safe

**Native result:** `int`.

deprecated: This function is deprecated because it uses the event base from
the last call to event_init, and is therefore not safe for multithreaded
use.  The replacement is event_base_loop().

see: event_base_loop(), event_init()

**Call shape:**

```lm2
net\event\libevent\loop(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.c:1928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1928) · [event_compat.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L91) · [event_compat.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L103)


<a id="method-capi_c53d66998a1b17a8"></a>
## `event_loopbreak`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL int event_loopbreak ( void )
```

Abort the active event_loop() immediately.

This function behaves like event_base_loopbreakt(), except that it uses the
"current" base.

**Native result:** `int`.

deprecated: This function is deprecated because it uses the event base from
the last call to event_init, and is therefore not safe for multithreaded
use.  The replacement is event_base_loopbreak().

see: event_base_loopbreak(), event_init()

**Call shape:**

```lm2
net\event\libevent\loopbreak()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [event_compat.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L122) · [event_compat.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L135)


<a id="method-capi_3431ed0ada413295"></a>
## `event_loopexit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct timeval *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_loopexit ( const struct timeval * )
```

Exit the event loop after the specified time.

This function behaves like event_base_loopexit(), except that it uses the
"current" base.

**Native result:** `int`.

deprecated: This function is deprecated because it uses the event base from
the last call to event_init, and is therefore not safe for multithreaded
use.  The replacement is event_base_loopexit().

see: event_init, event_base_loopexit()

**Call shape:**

```lm2
net\event\libevent\loopexit(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_compat.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L106) · [event_compat.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L119)


<a id="method-capi_accc9cbe27e2fbae"></a>
## `event_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event_base *` | Parameter of the source C declaration. |
| `arg2` | `evutil_socket_t` | Parameter of the source C declaration. |
| `arg3` | `short` | Parameter of the source C declaration. |
| `arg4` | `event_callback_fn` | Parameter of the source C declaration. |
| `arg5` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct event * event_new ( struct event_base * , evutil_socket_t , short , event_callback_fn , void * )
```

Allocate and assign a new event structure, ready to be added.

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

**Result:** a newly allocated struct event that must later be freed with
event_free() or NULL if an error occurred.

see: event_free(), event_add(), event_del(), event_assign()

**Call shape:**

```lm2
net\event\libevent\new(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1041) · [event.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1090)


<a id="method-capi_f3a71d0a07fff951"></a>
## `event_once`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `evutil_socket_t` | Parameter of the source C declaration. |
| `arg2` | `short` | Parameter of the source C declaration. |
| `arg3` | `void ( * ) ( evutil_socket_t , short , void * )` | Parameter of the source C declaration. |
| `arg4` | `void *` | Parameter of the source C declaration. |
| `arg5` | `const struct timeval *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_once ( evutil_socket_t , short , void ( * ) ( evutil_socket_t , short , void * ) , void * , const struct timeval * )
```

Schedule a one-time event to occur.

not threadsafe, event scheduled once.

**Native result:** `int`.

deprecated: This function is obsolete, and has been replaced by
event_base_once(). Its use is deprecated because it relies on the
"current" base configured by event_init().

see: event_base_once()

**Call shape:**

```lm2
net\event\libevent\once(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.c:2054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L2054) · [event_compat.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L137) · [event_compat.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L147)


<a id="method-capi_3d029b55a8ce4e45"></a>
## `event_pending`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ev` | `const struct event *` | an event struct previously passed to event_add() |
| `events` | `short` | the requested event type; any of EV_TIMEOUT\|EV_READ\| EV_WRITE\|EV_SIGNAL |
| `tv` | `struct timeval *` | if this field is not NULL, and the event has a timeout, this field is set to hold the time at which the timeout will expire. |

```c
EVENT2_EXPORT_SYMBOL int event_pending ( const struct event * ev , short events , struct timeval * tv )
```

Checks if a specific event is pending or scheduled.

**Result:** true if the event is pending on any of the events in 'what', (that
is to say, it has been added), or 0 if the event is not added.

**Call shape:**

```lm2
net\event\libevent\pending(ev := input_ev; events := input_events; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1293) · [event.h:1307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1307)


<a id="method-capi_fce1877ea7d570ea"></a>
## `event_priority_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_priority_init ( int )
```

Set the number of different event priorities.

**Native result:** `int`.

deprecated: This function is deprecated because it is easily confused by
multiple calls to event_init(), and because it is not safe for
multithreaded use.  The replacement is event_base_priority_init().

see: event_base_priority_init()

**Call shape:**

```lm2
net\event\libevent\priority_init(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_compat.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L164) · [event_compat.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L174)


<a id="method-capi_b4a6eecfbab6efc9"></a>
## `event_priority_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event *` | Parameter of the source C declaration. |
| `arg2` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int event_priority_set ( struct event * , int )
```

Assign a priority to an event.

Set's the priority of an event - if an event is already scheduled
changing the priority is going to fail.

**Result:** 0 if successful, or -1 if an error occurred

see: event_priority_init(), event_get_priority()

**Call shape:**

```lm2
net\event\libevent\priority_set(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.c:2364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L2364) · [event.h:1481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1481) · [event.h:1490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1490)


<a id="method-capi_98430fd82ca93f36"></a>
## `event_reinit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | the event base that needs to be re-initialized |

```c
EVENT2_EXPORT_SYMBOL int event_reinit ( struct event_base * base )
```

Reinitialize the event base after a fork

Some event mechanisms do not survive across fork.   The event base needs
to be reinitialized with the event_reinit() function.

reinitialize the event base after a fork

**Result:** 0 if successful, or -1 if some events could not be re-added.

see: event_base_new()

**Call shape:**

```lm2
net\event\libevent\reinit(base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.c:979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L979) · [event.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L346) · [event.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L357)


<a id="method-capi_49cb31e91471149a"></a>
## `event_remove_timer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ev` | `struct event *` | an event struct initialized via event_assign() or event_new() |

```c
EVENT2_EXPORT_SYMBOL int event_remove_timer ( struct event * ev )
```

Remove a timer from a pending event without removing the event itself.

If the event has a scheduled timeout, this function unschedules it but
leaves the event otherwise pending.

**Result:** 0 on success, or -1 if an error occurred.

**Call shape:**

```lm2
net\event\libevent\remove_timer(ev := input_ev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1235) · [event.h:1245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1245)


<a id="method-capi_0c0a9029fd0d6ad0"></a>
## `event_self_cbarg`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL void * event_self_cbarg ( void )
```

Return a value used to specify that the event itself must be used as the callback argument.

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

**Result:** a value to be passed as the callback argument to event_new() or
event_assign().

see: event_new(), event_assign()

**Call shape:**

```lm2
net\event\libevent\self_cbarg()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [event.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1016) · [event.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1039)


<a id="method-capi_f3df4d48eb089c26"></a>
## `event_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct event *` | Parameter of the source C declaration. |
| `arg2` | `evutil_socket_t` | Parameter of the source C declaration. |
| `arg3` | `short` | Parameter of the source C declaration. |
| `arg4` | `void ( * ) ( evutil_socket_t , short , void * )` | Parameter of the source C declaration. |
| `arg5` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void event_set ( struct event * , evutil_socket_t , short , void ( * ) ( evutil_socket_t , short , void * ) , void * )
```

Prepare an event structure to be added.

**Native result:** `void`.

deprecated: event_set() is not recommended for new code, because it requires
a subsequent call to event_base_set() to be safe under most circumstances.
Use event_assign() or event_new() instead.

**Call shape:**

```lm2
net\event\libevent\set(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_compat.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L176) · [event_compat.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L184)


<a id="method-capi_13e00eb557254393"></a>
## `event_set_fatal_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cb` | `event_fatal_cb` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void event_set_fatal_callback ( event_fatal_cb cb )
```

Override Libevent's behavior in the event of a fatal internal error.

By default, Libevent will call exit(1) if a programming error makes it
impossible to continue correct operation.  This function allows you to supply
another callback instead.  Note that if the function is ever invoked,
something is wrong with your program, or with Libevent: any subsequent calls
to Libevent may result in undefined behavior.

Libevent will (almost) always log an EVENT_LOG_ERR message before calling
this function; look at the last log message to see why Libevent has died.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\set_fatal_callback(cb := input_cb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L742) · [event.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L755)


<a id="method-capi_5140adb135a0dd90"></a>
## `event_set_log_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cb` | `event_log_cb` | a function taking two arguments: an integer severity between EVENT_LOG_DEBUG and EVENT_LOG_ERR, and a string.  If cb is NULL, then the default log is used.  NOTE: The function you provide *must not* call any other libevent functionality.  Doing so can produce undefined behavior. |

```c
EVENT2_EXPORT_SYMBOL void event_set_log_callback ( event_log_cb cb )
```

Redirect Libevent's log messages.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\set_log_callback(cb := input_cb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L722) · [event.h:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L733)


<a id="method-capi_3581fd1e57f8cde2"></a>
## `event_set_mem_functions`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `malloc_fn` | `void * ( * ) ( size_t sz )` | A replacement for malloc. |
| `realloc_fn` | `void * ( * ) ( void * ptr , size_t sz )` | A replacement for realloc |
| `free_fn` | `void ( * ) ( void * ptr )` | A replacement for free. |

```c
EVENT2_EXPORT_SYMBOL void event_set_mem_functions ( void * ( * malloc_fn ) ( size_t sz ) , void * ( * realloc_fn ) ( void * ptr , size_t sz ) , void ( * free_fn ) ( void * ptr ) )
```

Override the functions that Libevent uses for memory management.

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

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\set_mem_functions(malloc_fn := input_malloc_fn; realloc_fn := input_realloc_fn; free_fn := input_free_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1516) · [event.h:1539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1539)


<a id="method-capi_5c55989ab83d6f48"></a>
## `evhttp_accept_socket`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | a pointer to an evhttp object |
| `fd` | `evutil_socket_t` | a socket fd that is ready for accepting connections |

```c
EVENT2_EXPORT_SYMBOL int evhttp_accept_socket ( struct evhttp * http , evutil_socket_t fd )
```

Makes an HTTP server accept connections on the specified socket.

This may be useful to create a socket and then fork multiple instances
of an http server, or when a socket has been communicated via file
descriptor passing in situations where an http servers does not have
permissions to bind to a low-numbered port.

Can be called multiple times to have the http server listen to
multiple different sockets.

**Result:** 0 on success, -1 on failure.

see: evhttp_bind_socket()

**Call shape:**

```lm2
net\event\libevent\evhttp_accept_socket(http := input_http; fd := input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L117) · [http.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L134)


<a id="method-capi_5bb74b73b35094a2"></a>
## `evhttp_accept_socket_with_handle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | a pointer to an evhttp object |
| `fd` | `evutil_socket_t` | a socket fd that is ready for accepting connections |

```c
EVENT2_EXPORT_SYMBOL struct evhttp_bound_socket * evhttp_accept_socket_with_handle ( struct evhttp * http , evutil_socket_t fd )
```

Like evhttp_accept_socket(), but returns a handle for referencing the socket.

The returned pointer is not valid after `http` is freed.

**Result:** Handle for the socket on success, NULL on failure.

see: evhttp_accept_socket(), evhttp_del_accept_socket()

**Call shape:**

```lm2
net\event\libevent\evhttp_accept_socket_with_handle(http := input_http; fd := input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L136) · [http.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L147)


<a id="method-capi_a9bcb9001b826de8"></a>
## `evhttp_add_header`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `headers` | `struct evkeyvalq *` | the evkeyvalq object to which to add a header |
| `key` | `const char *` | the name of the header |
| `value` | `const char *` | the value belonging to the header |

```c
EVENT2_EXPORT_SYMBOL int evhttp_add_header ( struct evkeyvalq * headers , const char * key , const char * value )
```

Adds a header to a list of existing headers.

**Result:** 0 on success, -1  otherwise.

see: evhttp_find_header(), evhttp_clear_headers()

**Call shape:**

```lm2
net\event\libevent\evhttp_add_header(headers := input_headers; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L877) · [http.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L887)


<a id="method-capi_2bd6e4f6532a56b5"></a>
## `evhttp_add_server_alias`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | the evhttp object |
| `alias` | `const char *` | the alias to add |

```c
EVENT2_EXPORT_SYMBOL int evhttp_add_server_alias ( struct evhttp * http , const char * alias )
```

Add a server alias to an http object. The http object can be a virtual host or the main server.

**Native result:** `int`.

see: evhttp_add_remove_alias()

**Call shape:**

```lm2
net\event\libevent\evhttp_add_server_alias(http := input_http; alias := input_alias)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L338) · [http.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L347)


<a id="method-capi_bde3e99fb7c38eaa"></a>
## `evhttp_add_virtual_host`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | the evhttp object to which to add a virtual host |
| `pattern` | `const char *` | the glob pattern against which the hostname is matched. The match is case insensitive and follows otherwise regular shell matching. |
| `vhost` | `struct evhttp *` | the virtual host to add the regular http server. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_add_virtual_host ( struct evhttp * http , const char * pattern , struct evhttp * vhost )
```

Adds a virtual host to the http server.

A virtual host is a newly initialized evhttp object that has request
callbacks set on it via evhttp_set_cb() or evhttp_set_gencb().  It
most not have any listing sockets associated with it.

If the virtual host has not been removed by the time that evhttp_free()
is called on the main http server, it will be automatically freed, too.

It is possible to have hierarchical vhosts.  For example: A vhost
with the pattern *.example.com may have other vhosts with patterns
foo.example.com and bar.example.com associated with it.

**Result:** 0 on success, -1 on failure

see: evhttp_remove_virtual_host()

**Call shape:**

```lm2
net\event\libevent\evhttp_add_virtual_host(http := input_http; pattern := input_pattern; vhost := input_vhost)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L301) · [http.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L324)


<a id="method-capi_eabf091a57387b23"></a>
## `evhttp_bind_listener`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | Parameter of the source C declaration. |
| `listener` | `struct evconnlistener *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evhttp_bound_socket * evhttp_bind_listener ( struct evhttp * http , struct evconnlistener * listener )
```

The most low-level evhttp_bind/accept method: takes an evconnlistener, and returns an evhttp_bound_socket. The listener will be freed when the bound socket is freed.

**Native result:** `struct evhttp_bound_socket *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_bind_listener(http := input_http; listener := input_listener)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L149) · [http.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L155)


<a id="method-capi_ca643d15856b170c"></a>
## `evhttp_bind_socket`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | a pointer to an evhttp object |
| `address` | `const char *` | a string containing the IP address to listen(2) on |
| `port` | `ev_uint16_t` | the port number to listen on |

```c
EVENT2_EXPORT_SYMBOL int evhttp_bind_socket ( struct evhttp * http , const char * address , ev_uint16_t port )
```

Binds an HTTP server on the specified address and port.

Can be called multiple times to bind the same http server
to multiple different ports.

**Result:** 0 on success, -1 on failure.

see: evhttp_accept_socket()

**Call shape:**

```lm2
net\event\libevent\evhttp_bind_socket(http := input_http; address := input_address; port := input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L88) · [http.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L101)


<a id="method-capi_a2a01e26d3708aa8"></a>
## `evhttp_bind_socket_with_handle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | a pointer to an evhttp object |
| `address` | `const char *` | a string containing the IP address to listen(2) on |
| `port` | `ev_uint16_t` | the port number to listen on |

```c
EVENT2_EXPORT_SYMBOL struct evhttp_bound_socket * evhttp_bind_socket_with_handle ( struct evhttp * http , const char * address , ev_uint16_t port )
```

Like evhttp_bind_socket(), but returns a handle for referencing the socket.

The returned pointer is not valid after `http` is freed.

**Result:** Handle for the socket on success, NULL on failure.

see: evhttp_bind_socket(), evhttp_del_accept_socket()

**Call shape:**

```lm2
net\event\libevent\evhttp_bind_socket_with_handle(http := input_http; address := input_address; port := input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L103) · [http.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L115)


<a id="method-capi_d025311c594369c3"></a>
## `evhttp_bound_socket_get_fd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bound_socket` | `struct evhttp_bound_socket *` | a handle returned by evhttp_{bind,accept}_socket_with_handle |

```c
EVENT2_EXPORT_SYMBOL evutil_socket_t evhttp_bound_socket_get_fd ( struct evhttp_bound_socket * bound_socket )
```

Get the raw file descriptor referenced by an evhttp_bound_socket.

**Result:** the file descriptor used by the bound socket

see: evhttp_bind_socket_with_handle(), evhttp_accept_socket_with_handle()

**Call shape:**

```lm2
net\event\libevent\evhttp_bound_socket_get_fd(bound_socket := input_bound_socket)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L197) · [http.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L205)


<a id="method-capi_c2a93e7f95d112a7"></a>
## `evhttp_bound_socket_get_listener`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bound` | `struct evhttp_bound_socket *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evconnlistener * evhttp_bound_socket_get_listener ( struct evhttp_bound_socket * bound )
```

Return the listener used to implement a bound socket.

**Native result:** `struct evconnlistener *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_bound_socket_get_listener(bound := input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L157) · [http.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L161)


<a id="method-capi_dd8499459c0f7981"></a>
## `evhttp_cancel_request`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | the evhttp_request to cancel; req becomes invalid after this call. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_cancel_request ( struct evhttp_request * req )
```

Cancels a pending HTTP request.

Cancels an ongoing HTTP request.  The callback associated with this request
is not executed and the request object is freed.  If the request is
currently being processed, e.g. it is ongoing, the corresponding
evhttp_connection object is going to get reset.

A request cannot be canceled if its callback has executed already. A request
may be canceled reentrantly from its chunked callback.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_cancel_request(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L796) · [http.h:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L810)


<a id="method-capi_c8d397bf731d9387"></a>
## `evhttp_clear_headers`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `headers` | `struct evkeyvalq *` | the evkeyvalq object from which to remove all headers |

```c
EVENT2_EXPORT_SYMBOL void evhttp_clear_headers ( struct evkeyvalq * headers )
```

Removes all headers from the header list.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_clear_headers(headers := input_headers)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L889) · [http.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L895)


<a id="method-capi_93388c2d02ca7f83"></a>
## `evhttp_connection_base_bufferevent_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | the event_base to use for handling the connection |
| `dnsbase` | `struct evdns_base *` | the dns_base to use for resolving host names; if not specified host name resolution will block. |
| `bev` | `struct bufferevent *` | a bufferevent to use for connecting to the server; if NULL, a socket-based bufferevent will be created.  This buffrevent will be freed when the connection closes.  It must have no fd set on it. |
| `address` | `const char *` | the address to which to connect |
| `port` | `ev_uint16_t` | the port to connect to |

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evhttp_connection_base_bufferevent_new ( struct event_base * base , struct evdns_base * dnsbase , struct bufferevent * bev , const char * address , ev_uint16_t port )
```

Create and return a connection object that can be used to for making HTTP requests. The connection object tries to resolve address and establish the connection when it is given an http request object.

**Result:** an evhttp_connection object that can be used for making requests or
NULL on error

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_base_bufferevent_new(base := input_base; dnsbase := input_dnsbase; bev := input_bev; address := input_address; port := input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L507) · [http.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L524)


<a id="method-capi_b1371f0f91385957"></a>
## `evhttp_connection_base_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | the event_base to use for handling the connection |
| `dnsbase` | `struct evdns_base *` | the dns_base to use for resolving host names; if not specified host name resolution will block. |
| `address` | `const char *` | the address to which to connect |
| `port` | `ev_uint16_t` | the port to connect to |

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evhttp_connection_base_new ( struct event_base * base , struct evdns_base * dnsbase , const char * address , ev_uint16_t port )
```

Create and return a connection object that can be used to for making HTTP requests. The connection object tries to resolve address and establish the connection when it is given an http request object.

**Result:** an evhttp_connection object that can be used for making requests or
NULL on error

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_base_new(base := input_base; dnsbase := input_dnsbase; address := input_address; port := input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L631) · [http.h:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L645)


<a id="method-capi_dfc597a067da642c"></a>
## `evhttp_connection_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_free ( struct evhttp_connection * evcon )
```

Frees an http connection

Clean up a connection object

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_free(evcon := input_evcon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:1225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L1225) · [http.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L712) · [http.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L714)


<a id="method-capi_6e39fed00f6fbf29"></a>
## `evhttp_connection_free_on_completion`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_free_on_completion ( struct evhttp_connection * evcon )
```

Disowns a given connection object

Can be used to tell libevent to free the connection object after
the last request has completed or failed.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_free_on_completion(evcon := input_evcon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L716) · [http.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L722)


<a id="method-capi_bea85a12ccce48b0"></a>
## `evhttp_connection_get_addr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const struct sockaddr * evhttp_connection_get_addr ( struct evhttp_connection * evcon )
```

Get the remote address associated with this connection. extracted from getpeername() OR from nameserver.

**Result:** NULL if getpeername() return non success,
or connection is not connected,
otherwise it return pointer to struct sockaddr_storage

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_get_addr(evcon := input_evcon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L768) · [http.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L776)


<a id="method-capi_b82018826c2951d6"></a>
## `evhttp_connection_get_base`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_connection *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct event_base * evhttp_connection_get_base ( struct evhttp_connection * req )
```

Returns the underlying event_base for this connection

**Native result:** `struct event_base *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_get_base(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L698) · [http.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L702)


<a id="method-capi_7ee680783acce6ab"></a>
## `evhttp_connection_get_bufferevent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * evhttp_connection_get_bufferevent ( struct evhttp_connection * evcon )
```

Return the bufferevent that an evhttp_connection is using.

**Native result:** `struct bufferevent *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_get_bufferevent(evcon := input_evcon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L527) · [http.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L531)


<a id="method-capi_8aad19b3b26eaf43"></a>
## `evhttp_connection_get_peer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |
| `address` | `char * *` | Parameter of the source C declaration. |
| `port` | `ev_uint16_t *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_get_peer ( struct evhttp_connection * evcon , char * * address , ev_uint16_t * port )
```

Get the remote address and port associated with this connection.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_get_peer(evcon := input_evcon; address := input_address; port := input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L763) · [http.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L765)


<a id="method-capi_002082a19f16e198"></a>
## `evhttp_connection_get_server`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evhttp * evhttp_connection_get_server ( struct evhttp_connection * evcon )
```

Return the HTTP server associated with this connection, or NULL.

**Native result:** `struct evhttp *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_get_server(evcon := input_evcon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L533) · [http.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L537)


<a id="method-capi_a226a6613f60cb53"></a>
## `evhttp_connection_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `address` | `const char *` | Parameter of the source C declaration. |
| `port` | `ev_uint16_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evhttp_connection_new ( const char * address , ev_uint16_t port )
```

A connection object that can be used to for making HTTP requests. The connection object tries to establish the connection when it is given an http request object.

Creates a TCP connection to the specified port and executes a callback
when finished.  Failure or success is indicate by the passed connection
object.

Although this interface accepts a hostname, it is intended to take
only numeric hostnames so that non-blocking DNS resolution can
happen elsewhere.

**Native result:** `struct evhttp_connection *`.

deprecated: It does not allow an event base to be specified

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_new(address := input_address; port := input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:2528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L2528) · [http_compat.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L65) · [http_compat.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L73)


<a id="method-capi_454bed15c66250e1"></a>
## `evhttp_connection_set_base`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |
| `base` | `struct event_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_base ( struct evhttp_connection * evcon , struct event_base * base )
```

Associates an event base with the connection - can only be called on a freshly created connection object that has not been used yet.

**Native result:** `void`.

deprecated: XXXX Why?

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_set_base(evcon := input_evcon; base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http_compat.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L76) · [http_compat.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L83)


<a id="method-capi_efeeccb38c2a0cf7"></a>
## `evhttp_connection_set_closecb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |
| `arg2` | `void ( * ) ( struct evhttp_connection * , void * )` | Parameter of the source C declaration. |
| `arg3` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_closecb ( struct evhttp_connection * evcon , void ( * ) ( struct evhttp_connection * , void * ) , void * )
```

Set a callback for connection close.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_set_closecb(evcon := input_evcon; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L758) · [http.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L760)


<a id="method-capi_895c80bc392058f9"></a>
## `evhttp_connection_set_family`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |
| `family` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_family ( struct evhttp_connection * evcon , int family )
```

Set family hint for DNS requests.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_set_family(evcon := input_evcon; family := input_family)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L649) · [http.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L653)


<a id="method-capi_b82ff23275d63f4c"></a>
## `evhttp_connection_set_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_connection_set_flags ( struct evhttp_connection * evcon , int flags )
```

Set connection flags.

**Result:** 0 on success, otherwise non zero (for example if flag doesn't
supported).

see: EVHTTP_CON_*

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_set_flags(evcon := input_evcon; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L666) · [http.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L674)


<a id="method-capi_357fefcb26579f06"></a>
## `evhttp_connection_set_initial_retry_tv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |
| `tv` | `const struct timeval *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_initial_retry_tv ( struct evhttp_connection * evcon , const struct timeval * tv )
```

Sets the delay before retrying requests on this connection. This is only used if evhttp_connection_set_retries is used to make the number of retries at least one. Each retry after the first is twice as long as the one before it.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_set_initial_retry_tv(evcon := input_evcon; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L745) · [http.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L750)


<a id="method-capi_35271eff872f1dc9"></a>
## `evhttp_connection_set_local_address`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |
| `address` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_local_address ( struct evhttp_connection * evcon , const char * address )
```

sets the ip address from which http connections are made

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_set_local_address(evcon := input_evcon; address := input_address)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L724) · [http.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L726)


<a id="method-capi_0399a7df95b2ea8f"></a>
## `evhttp_connection_set_local_port`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |
| `port` | `ev_uint16_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_local_port ( struct evhttp_connection * evcon , ev_uint16_t port )
```

sets the local port from which http connections are made

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_set_local_port(evcon := input_evcon; port := input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L729) · [http.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L731)


<a id="method-capi_1d8a18a8801fe72a"></a>
## `evhttp_connection_set_max_body_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |
| `new_max_body_size` | `ev_ssize_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_max_body_size ( struct evhttp_connection * evcon , ev_ssize_t new_max_body_size )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_set_max_body_size(evcon := input_evcon; new_max_body_size := input_new_max_body_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L709)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ba1410d6e7124574"></a>
## `evhttp_connection_set_max_headers_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |
| `new_max_headers_size` | `ev_ssize_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_max_headers_size ( struct evhttp_connection * evcon , ev_ssize_t new_max_headers_size )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_set_max_headers_size(evcon := input_evcon; new_max_headers_size := input_new_max_headers_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L705)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0800f58d49cee447"></a>
## `evhttp_connection_set_retries`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |
| `retry_max` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_retries ( struct evhttp_connection * evcon , int retry_max )
```

Sets the retry limit for this connection - -1 repeats indefinitely

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_set_retries(evcon := input_evcon; retry_max := input_retry_max)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L753) · [http.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L755)


<a id="method-capi_f92bcee24dbc9359"></a>
## `evhttp_connection_set_timeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |
| `timeout_in_secs` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_timeout ( struct evhttp_connection * evcon , int timeout_in_secs )
```

Sets the timeout in seconds for events related to this connection

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_set_timeout(evcon := input_evcon; timeout_in_secs := input_timeout_in_secs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L734) · [http.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L736)


<a id="method-capi_dcb9ed19dc55d4f7"></a>
## `evhttp_connection_set_timeout_tv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | Parameter of the source C declaration. |
| `tv` | `const struct timeval *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_timeout_tv ( struct evhttp_connection * evcon , const struct timeval * tv )
```

Sets the timeout for events related to this connection. Takes a struct timeval.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_connection_set_timeout_tv(evcon := input_evcon; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L739) · [http.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L742)


<a id="method-capi_aca1b0c41c18e394"></a>
## `evhttp_decode_uri`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `const char *` | an encoded URI |

```c
EVENT2_EXPORT_SYMBOL char * evhttp_decode_uri ( const char * uri )
```

Helper function to sort of decode a URI-encoded string. Unlike evhttp_uridecode, it decodes all plus characters that appear _after_ the first question mark character, but no plusses that occur before. This is not a good way to decode URIs in whole or in part.

The returned string must be freed by the caller

deprecated

**Result:** a newly allocated unencoded URI or NULL on failure

deprecated: This function is deprecated; you probably want to use
evhttp_uridecode instead.

**Call shape:**

```lm2
net\event\libevent\evhttp_decode_uri(uri := input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:3369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L3369) · [http.h:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L931) · [http.h:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L946)


<a id="method-capi_30afa1f6ae05543a"></a>
## `evhttp_del_accept_socket`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | a pointer to an evhttp object |
| `bound_socket` | `struct evhttp_bound_socket *` | a handle returned by evhttp_{bind,accept}_socket_with_handle |

```c
EVENT2_EXPORT_SYMBOL void evhttp_del_accept_socket ( struct evhttp * http , struct evhttp_bound_socket * bound_socket )
```

Makes an HTTP server stop accepting connections on the specified socket

This may be useful when a socket has been sent via file descriptor passing
and is no longer needed by the current process.

If you created this bound socket with evhttp_bind_socket_with_handle or
evhttp_accept_socket_with_handle, this function closes the fd you provided.
If you created this bound socket with evhttp_bind_listener, this function
frees the listener you provided.

bound_socket is an invalid pointer after this call returns.

**Native result:** `void`.

see: evhttp_bind_socket_with_handle(), evhttp_accept_socket_with_handle()

**Call shape:**

```lm2
net\event\libevent\evhttp_del_accept_socket(http := input_http; bound_socket := input_bound_socket)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L177) · [http.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L195)


<a id="method-capi_1f3cd0042ad3460d"></a>
## `evhttp_del_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct evhttp *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_del_cb ( struct evhttp * , const char * )
```

Removes the callback for a specified URI

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evhttp_del_cb(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L264) · [http.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L266)


<a id="method-capi_7c8a493b0c15e0d6"></a>
## `evhttp_encode_uri`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const char *` | an unencoded string |

```c
EVENT2_EXPORT_SYMBOL char * evhttp_encode_uri ( const char * str )
```

Helper function to encode a string for inclusion in a URI. All characters are replaced by their hex-escaped (%22) equivalents, except for characters explicitly unreserved by RFC3986 -- that is, ASCII alphanumeric characters, hyphen, dot, underscore, and tilde.

The returned string must be freed by the caller.

**Result:** a newly allocated URI-encoded string or NULL on failure

**Call shape:**

```lm2
net\event\libevent\evhttp_encode_uri(str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L900) · [http.h:912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L912)


<a id="method-capi_e69be39f4123204a"></a>
## `evhttp_find_header`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `headers` | `const struct evkeyvalq *` | the evkeyvalq object in which to find the header |
| `key` | `const char *` | the name of the header to find |

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_find_header ( const struct evkeyvalq * headers , const char * key )
```

Finds the value belonging to a header.

**Result:** a pointer to the value for the header or NULL if the header
could not be found.

see: evhttp_add_header(), evhttp_remove_header()

**Call shape:**

```lm2
net\event\libevent\evhttp_find_header(headers := input_headers; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L853) · [http.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L863)


<a id="method-capi_c26ff7340a8e52d5"></a>
## `evhttp_foreach_bound_socket`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | pointer to an evhttp object |
| `function` | `evhttp_bound_socket_foreach_fn *` | function to apply to every bound socket |
| `argument` | `void *` | pointer value passed to function for every socket iterated |

```c
EVENT2_EXPORT_SYMBOL void evhttp_foreach_bound_socket ( struct evhttp * http , evhttp_bound_socket_foreach_fn * function , void * argument )
```

Applies the function specified in the first argument to all evhttp_bound_sockets associated with "http". The user must not attempt to free or remove any connections, sockets or listeners in the callback "function".

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_foreach_bound_socket(http := input_http; function := input_function; argument := input_argument)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L164) · [http.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L175)


<a id="method-capi_a1c4b0d22b097ff1"></a>
## `evhttp_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | the evhttp server object to be freed |

```c
EVENT2_EXPORT_SYMBOL void evhttp_free ( struct evhttp * http )
```

Free the previously created HTTP server.

Works only if no requests are currently being served.

**Native result:** `void`.

see: evhttp_start()

**Call shape:**

```lm2
net\event\libevent\evhttp_free(http := input_http)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L207) · [http.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L216)


<a id="method-capi_4ab9d71eac35d880"></a>
## `evhttp_htmlescape`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `html` | `const char *` | an unescaped HTML string |

```c
EVENT2_EXPORT_SYMBOL char * evhttp_htmlescape ( const char * html )
```

Escape HTML character entities in a string.

Replaces <, >, ", ' and & with <, >, ",
' and & correspondingly.

The returned string needs to be freed by the caller.

Replaces <, >, ", ' and & with <, >, ",
' and & correspondingly.

The returned string needs to be freed by the caller.

**Result:** an escaped HTML string or NULL on error

**Call shape:**

```lm2
net\event\libevent\evhttp_htmlescape(html := input_html)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L262) · [http.h:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1009) · [http.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1021)


<a id="method-capi_6955299b877232a1"></a>
## `evhttp_make_request`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evcon` | `struct evhttp_connection *` | the evhttp_connection object over which to send the request |
| `req` | `struct evhttp_request *` | the previously created and configured request object |
| `type` | `enum evhttp_cmd_type` | the request type EVHTTP_REQ_GET, EVHTTP_REQ_POST, etc. |
| `uri` | `const char *` | the URI associated with the request |

```c
EVENT2_EXPORT_SYMBOL int evhttp_make_request ( struct evhttp_connection * evcon , struct evhttp_request * req , enum evhttp_cmd_type type , const char * uri )
```

Make an HTTP request over the specified connection.

The connection gets ownership of the request.  On failure, the
request object is no longer valid as it has been freed.

Starts an HTTP request on the provided evhttp_connection object.
If the connection object is not connected to the web server already,
this will start the connection.

**Result:** 0 on success, -1 on failure

see: evhttp_cancel_request()

**Call shape:**

```lm2
net\event\libevent\evhttp_make_request(evcon := input_evcon; req := input_req; type := input_type; uri := input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:2807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L2807) · [http.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L778) · [http.h:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L792)


<a id="method-capi_572f1648d8ca40a0"></a>
## `evhttp_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | (optional) the event base to receive the HTTP events |

```c
EVENT2_EXPORT_SYMBOL struct evhttp * evhttp_new ( struct event_base * base )
```

Create a new HTTP server.

**Result:** a pointer to a newly initialized evhttp server structure or NULL
on error

see: evhttp_free()

**Call shape:**

```lm2
net\event\libevent\evhttp_new(base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L77) · [http.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L86)


<a id="method-capi_2f15a2a0fee8a0fd"></a>
## `evhttp_parse_query`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `const char *` | the request URI |
| `headers` | `struct evkeyvalq *` | the head of the evkeyval queue |

```c
EVENT2_EXPORT_SYMBOL int evhttp_parse_query ( const char * uri , struct evkeyvalq * headers )
```

Helper function to parse out arguments in a query.

Parsing a URI like

http://foo.com/?q=test&s=some+thing

will result in two entries in the key value queue.

The first entry is: key="q", value="test"
The second entry is: key="s", value="some thing"

**Result:** 0 on success, -1 on failure

deprecated: This function is deprecated as of Libevent 2.0.9.  Use
evhttp_uri_parse and evhttp_parse_query_str instead.

**Call shape:**

```lm2
net\event\libevent\evhttp_parse_query(uri := input_uri; headers := input_headers)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L967) · [http.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L987)


<a id="method-capi_f00fc103fd28b9a5"></a>
## `evhttp_parse_query_str`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `const char *` | Parameter of the source C declaration. |
| `headers` | `struct evkeyvalq *` | the head of the evkeyval queue |

```c
EVENT2_EXPORT_SYMBOL int evhttp_parse_query_str ( const char * uri , struct evkeyvalq * headers )
```

Helper function to parse out arguments from the query portion of an HTTP URI.

Parsing a query string like

q=test&s=some+thing

will result in two entries in the key value queue.

The first entry is: key="q", value="test"
The second entry is: key="s", value="some thing"

**Result:** 0 on success, -1 on failure

**Call shape:**

```lm2
net\event\libevent\evhttp_parse_query_str(uri := input_uri; headers := input_headers)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L989) · [http.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1007)


<a id="method-capi_fb1a937be8260ae5"></a>
## `evhttp_remove_header`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `headers` | `struct evkeyvalq *` | the evkeyvalq object from which to remove a header |
| `key` | `const char *` | the name of the header to remove |

```c
EVENT2_EXPORT_SYMBOL int evhttp_remove_header ( struct evkeyvalq * headers , const char * key )
```

Removes a header from a list of existing headers.

Returns 0,  if the header was successfully removed.
Returns -1, if the header could not be found.

**Result:** 0 if the header was removed, -1  otherwise.

see: evhttp_find_header(), evhttp_add_header()

**Call shape:**

```lm2
net\event\libevent\evhttp_remove_header(headers := input_headers; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L1961) · [http.h:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L866) · [http.h:875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L875)


<a id="method-capi_f873a67c69bb23c7"></a>
## `evhttp_remove_server_alias`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | the evhttp object |
| `alias` | `const char *` | the alias to remove |

```c
EVENT2_EXPORT_SYMBOL int evhttp_remove_server_alias ( struct evhttp * http , const char * alias )
```

Remove a server alias from an http object.

**Native result:** `int`.

see: evhttp_add_server_alias()

**Call shape:**

```lm2
net\event\libevent\evhttp_remove_server_alias(http := input_http; alias := input_alias)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L349) · [http.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L357)


<a id="method-capi_d307ed394366d75a"></a>
## `evhttp_remove_virtual_host`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | the evhttp object from which to remove the virtual host |
| `vhost` | `struct evhttp *` | the virtual host to remove from the regular http server. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_remove_virtual_host ( struct evhttp * http , struct evhttp * vhost )
```

Removes a virtual host from the http server.

**Result:** 0 on success, -1 on failure

see: evhttp_add_virtual_host()

**Call shape:**

```lm2
net\event\libevent\evhttp_remove_virtual_host(http := input_http; vhost := input_vhost)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L327) · [http.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L336)


<a id="method-capi_01da5910a3d4e38f"></a>
## `evhttp_request_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_free ( struct evhttp_request * req )
```

Frees the request object and removes associated events.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_free(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L627) · [http.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L629)


<a id="method-capi_43b8199b89b4be7e"></a>
## `evhttp_request_get_command`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `const struct evhttp_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL enum evhttp_cmd_type evhttp_request_get_command ( const struct evhttp_request * req )
```

Returns the request command

**Native result:** `enum evhttp_cmd_type`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_get_command(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L823) · [http.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L825)


<a id="method-capi_01e221f9c5152015"></a>
## `evhttp_request_get_connection`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evhttp_request_get_connection ( struct evhttp_request * req )
```

Returns the connection object associated with the request or NULL

The user needs to either free the request explicitly or call
evhttp_send_reply_end().

**Native result:** `struct evhttp_connection *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_get_connection(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L689) · [http.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L696)


<a id="method-capi_c29a56ba008f85b1"></a>
## `evhttp_request_get_evhttp_uri`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `const struct evhttp_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const struct evhttp_uri * evhttp_request_get_evhttp_uri ( const struct evhttp_request * req )
```

Returns the request URI (parsed)

**Native result:** `const struct evhttp_uri *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_get_evhttp_uri(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L820) · [http.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L822)


<a id="method-capi_cfb17dc50d213332"></a>
## `evhttp_request_get_host`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_request_get_host ( struct evhttp_request * req )
```

Returns the host associated with the request. If a client sends an absolute URI, the host part of that is preferred. Otherwise, the input headers are searched for a Host: header. NULL is returned if no absolute URI or Host: header is provided.

**Native result:** `const char *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_get_host(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L844) · [http.h:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L849)


<a id="method-capi_4016acbccf745e1a"></a>
## `evhttp_request_get_input_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * evhttp_request_get_input_buffer ( struct evhttp_request * req )
```

Returns the input buffer

**Native result:** `struct evbuffer *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_get_input_buffer(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:4367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4367) · [http.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L838) · [http.h:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L840)


<a id="method-capi_70426f64163af811"></a>
## `evhttp_request_get_input_headers`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evkeyvalq * evhttp_request_get_input_headers ( struct evhttp_request * req )
```

Returns the input headers

**Native result:** `struct evkeyvalq *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_get_input_headers(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:4355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4355) · [http.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L832) · [http.h:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L834)


<a id="method-capi_4e94d138804d657e"></a>
## `evhttp_request_get_output_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * evhttp_request_get_output_buffer ( struct evhttp_request * req )
```

Returns the output buffer

**Native result:** `struct evbuffer *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_get_output_buffer(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:4373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4373) · [http.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L841) · [http.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L843)


<a id="method-capi_ea263fd03fca2bf0"></a>
## `evhttp_request_get_output_headers`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evkeyvalq * evhttp_request_get_output_headers ( struct evhttp_request * req )
```

Returns the output headers

**Native result:** `struct evkeyvalq *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_get_output_headers(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:4361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4361) · [http.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L835) · [http.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L837)


<a id="method-capi_f5b1db26f13cd9cc"></a>
## `evhttp_request_get_response_code`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `const struct evhttp_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_request_get_response_code ( const struct evhttp_request * req )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_get_response_code(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L828)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_152274f7869665cd"></a>
## `evhttp_request_get_response_code_line`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `const struct evhttp_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_request_get_response_code_line ( const struct evhttp_request * req )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_get_response_code_line(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L830)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_31fd7fe4a4d98f33"></a>
## `evhttp_request_get_uri`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `const struct evhttp_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_request_get_uri ( const struct evhttp_request * req )
```

Returns the request URI

Allows for inspection of the request URI

**Native result:** `const char *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_get_uri(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:4281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4281) · [http.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L817) · [http.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L819)


<a id="method-capi_eb45204751b91773"></a>
## `evhttp_request_is_owned`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_request_is_owned ( struct evhttp_request * req )
```

Returns 1 if the request is owned by the user

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_is_owned(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L685) · [http.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L687)


<a id="method-capi_eeac49bf6df4d820"></a>
## `evhttp_request_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cb` | `void ( * ) ( struct evhttp_request * , void * )` | Parameter of the source C declaration. |
| `arg` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evhttp_request * evhttp_request_new ( void ( * cb ) ( struct evhttp_request * , void * ) , void * arg )
```

Creates a new request object that needs to be filled in with the request parameters. The callback is executed when the request completed or an error occurred.

Request related functions

**Native result:** `struct evhttp_request *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_new(cb := input_cb; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:4140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4140) · [http.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L539) · [http.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L545)


<a id="method-capi_2c53daff04bab4c5"></a>
## `evhttp_request_own`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_own ( struct evhttp_request * req )
```

Takes ownership of the request object

Can be used in a request callback to keep onto the request until
evhttp_request_free() is explicitly called by the user.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_own(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L677) · [http.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L683)


<a id="method-capi_0664615b530cd24e"></a>
## `evhttp_request_set_chunked_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct evhttp_request *` | Parameter of the source C declaration. |
| `cb` | `void ( * ) ( struct evhttp_request * , void * )` | will be called after every read of data with the same argument as the completion callback. Will never be called on an empty response. May drain the input buffer; it will be drained automatically on return. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_set_chunked_cb ( struct evhttp_request * , void ( * cb ) ( struct evhttp_request * , void * ) )
```

Enable delivery of chunks to requestor.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_set_chunked_cb(arg1 := input_arg1; cb := input_cb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L548) · [http.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L556)


<a id="method-capi_ec08f0282f0c5a54"></a>
## `evhttp_request_set_error_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct evhttp_request *` | Parameter of the source C declaration. |
| `arg2` | `void ( * ) ( enum evhttp_request_error , void * )` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_set_error_cb ( struct evhttp_request * , void ( * ) ( enum evhttp_request_error , void * ) )
```

Set a callback for errors

**Native result:** `void`.

see: evhttp_request_error for error types.

On error, both the error callback and the regular callback will be called,
error callback is called before the regular callback.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_set_error_cb(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L600) · [http.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L608)


<a id="method-capi_dde82ef222567dd0"></a>
## `evhttp_request_set_header_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct evhttp_request *` | Parameter of the source C declaration. |
| `cb` | `int ( * ) ( struct evhttp_request * , void * )` | will be called after receiving and parsing the full header. It allows analyzing the header and possibly closing the connection by returning a value < 0. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_set_header_cb ( struct evhttp_request * , int ( * cb ) ( struct evhttp_request * , void * ) )
```

Register callback for additional parsing of request headers.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_set_header_cb(arg1 := input_arg1; cb := input_cb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L559) · [http.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L566)


<a id="method-capi_01f61cd6724b1a3a"></a>
## `evhttp_request_set_on_complete_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | a request object |
| `cb` | `void ( * ) ( struct evhttp_request * , void * )` | callback function that will be called on request completion |
| `cb_arg` | `void *` | an additional context argument for the callback |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_set_on_complete_cb ( struct evhttp_request * req , void ( * cb ) ( struct evhttp_request * , void * ) , void * cb_arg )
```

Set a callback to be called on request completion of evhttp_send_* function.

The callback function will be called on the completion of the request after
the output data has been written and before the evhttp_request object
is destroyed. This can be useful for tracking resources associated with a
request (ex: timing metrics).

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_request_set_on_complete_cb(req := input_req; cb := input_cb; cb_arg := input_cb_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L611) · [http.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L624)


<a id="method-capi_f7ca4e19496bb2a3"></a>
## `evhttp_send_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | a request object |
| `error` | `int` | the HTTP error code |
| `reason` | `const char *` | a brief explanation of the error.  If this is NULL, we'll just use the standard meaning of the error code. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_error ( struct evhttp_request * req , int error , const char * reason )
```

Send an HTML error message to the client.

Returns an error page.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_send_error(req := input_req; error := input_error; reason := input_reason)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:2962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L2962) · [http.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L392) · [http.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L401)


<a id="method-capi_ce9357ef813eeca1"></a>
## `evhttp_send_reply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | a request object |
| `code` | `int` | the HTTP response code to send |
| `reason` | `const char *` | a brief message to send with the response code |
| `databuf` | `struct evbuffer *` | the body of the response |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply ( struct evhttp_request * req , int code , const char * reason , struct evbuffer * databuf )
```

Send an HTML reply to the client.

The body of the reply consists of the data in databuf.  After calling
evhttp_send_reply() databuf will be empty, but the buffer is still
owned by the caller and needs to be deallocated by the caller if
necessary.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_send_reply(req := input_req; code := input_code; reason := input_reason; databuf := input_databuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L404) · [http.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L418)


<a id="method-capi_6b835b94b91ad8ca"></a>
## `evhttp_send_reply_chunk`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | a request object |
| `databuf` | `struct evbuffer *` | the data chunk to send as part of the reply. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply_chunk ( struct evhttp_request * req , struct evbuffer * databuf )
```

Send another data chunk as part of an ongoing chunked reply.

The reply chunk consists of the data in databuf.  After calling
evhttp_send_reply_chunk() databuf will be empty, but the buffer is
still owned by the caller and needs to be deallocated by the caller
if necessary.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_send_reply_chunk(req := input_req; databuf := input_databuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L441) · [http.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L453)


<a id="method-capi_d9e629ddcc3bd2c2"></a>
## `evhttp_send_reply_chunk_with_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct evhttp_request *` | Parameter of the source C declaration. |
| `arg2` | `struct evbuffer *` | Parameter of the source C declaration. |
| `cb` | `void ( * ) ( struct evhttp_connection * , void * )` | callback funcion |
| `arg` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply_chunk_with_cb ( struct evhttp_request * , struct evbuffer * , void ( * cb ) ( struct evhttp_connection * , void * ) , void * arg )
```

Send another data chunk as part of an ongoing chunked reply.

The reply chunk consists of the data in databuf.  After calling
evhttp_send_reply_chunk() databuf will be empty, but the buffer is
still owned by the caller and needs to be deallocated by the caller
if necessary.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_send_reply_chunk_with_cb(arg1 := input_arg1; arg2 := input_arg2; cb := input_cb; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L456) · [http.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L470)


<a id="method-capi_cc453a7502d3306f"></a>
## `evhttp_send_reply_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | a request object |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply_end ( struct evhttp_request * req )
```

Complete a chunked reply, freeing the request as appropriate.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_send_reply_end(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L473) · [http.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L479)


<a id="method-capi_0b514b3eebfc27a8"></a>
## `evhttp_send_reply_start`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evhttp_request *` | a request object |
| `code` | `int` | the HTTP response code to send |
| `reason` | `const char *` | a brief message to send with the response code |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply_start ( struct evhttp_request * req , int code , const char * reason )
```

Initiate a reply that uses Transfer-Encoding chunked.

This allows the caller to stream the reply back to the client and is
useful when either not all of the reply data is immediately available
or when sending very large replies.

The caller needs to supply data chunks with evhttp_send_reply_chunk()
and complete the reply by calling evhttp_send_reply_end().

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_send_reply_start(req := input_req; code := input_code; reason := input_reason)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L423) · [http.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L438)


<a id="method-capi_e82a6e52f1b029bd"></a>
## `evhttp_set_allowed_methods`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | the http server on which to set the methods |
| `methods` | `ev_uint16_t` | bit mask constructed from evhttp_cmd_type values |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_allowed_methods ( struct evhttp * http , ev_uint16_t methods )
```

Sets the what HTTP methods are supported in requests accepted by this server, and passed to user callbacks.

If not supported they will generate a "405 Method not allowed" response.

By default this includes the following methods: GET, POST, HEAD, PUT, DELETE

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_set_allowed_methods(http := input_http; methods := input_methods)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L237) · [http.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L249)


<a id="method-capi_a859ef4368d5f671"></a>
## `evhttp_set_bevcb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | the evhttp server object for which to set the callback |
| `cb` | `struct bufferevent * ( * ) ( struct event_base * , void * )` | the callback to invoke for incoming connections |
| `arg` | `void *` | an context argument for the callback |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_bevcb ( struct evhttp * http , struct bufferevent * ( * cb ) ( struct event_base * , void * ) , void * arg )
```

Set a callback used to create new bufferevents for connections to a given evhttp object.

You can use this to override the default bufferevent type -- for example,
to make this evhttp object use SSL bufferevents rather than unencrypted
ones.

New bufferevents must be allocated with no fd set on them.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_set_bevcb(http := input_http; cb := input_cb; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L283) · [http.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L298)


<a id="method-capi_97eb7b36643214ec"></a>
## `evhttp_set_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | the http sever on which to set the callback |
| `path` | `const char *` | the path for which to invoke the callback |
| `cb` | `void ( * ) ( struct evhttp_request * , void * )` | the callback function that gets invoked on requesting path |
| `cb_arg` | `void *` | an additional context argument for the callback |

```c
EVENT2_EXPORT_SYMBOL int evhttp_set_cb ( struct evhttp * http , const char * path , void ( * cb ) ( struct evhttp_request * , void * ) , void * cb_arg )
```

Set a callback for a specified URI

**Result:** 0 on success, -1 if the callback existed already, -2 on failure

**Call shape:**

```lm2
net\event\libevent\evhttp_set_cb(http := input_http; path := input_path; cb := input_cb; cb_arg := input_cb_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L251) · [http.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L261)


<a id="method-capi_2d1f2062c011cdc9"></a>
## `evhttp_set_default_content_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | the http server on which to set the default content type |
| `content_type` | `const char *` | the value for the Content-Type header |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_default_content_type ( struct evhttp * http , const char * content_type )
```

Set the value to use for the Content-Type header when none was provided. If the content type string is NULL, the Content-Type header will not be automatically added.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_set_default_content_type(http := input_http; content_type := input_content_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L225) · [http.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L234)


<a id="method-capi_5bee38a79ea80d33"></a>
## `evhttp_set_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_set_flags ( struct evhttp * http , int flags )
```

Set connection flags for HTTP server.

**Result:** 0 on success, otherwise non zero (for example if flag doesn't
supported).

see: EVHTTP_SERVER_*

**Call shape:**

```lm2
net\event\libevent\evhttp_set_flags(http := input_http; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L380) · [http.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L388)


<a id="method-capi_e09ff1a1d859d314"></a>
## `evhttp_set_gencb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | the evhttp server object for which to set the callback |
| `cb` | `void ( * ) ( struct evhttp_request * , void * )` | the callback to invoke for any unmatched requests |
| `arg` | `void *` | an context argument for the callback |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_gencb ( struct evhttp * http , void ( * cb ) ( struct evhttp_request * , void * ) , void * arg )
```

Set a callback for all requests that are not caught by specific callbacks

Invokes the specified callback for all requests that do not match any of
the previously specified request paths.  This is catchall for requests not
specifically configured with evhttp_set_cb().

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_set_gencb(http := input_http; cb := input_cb; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L268) · [http.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L280)


<a id="method-capi_e0a60e7e1a88893c"></a>
## `evhttp_set_max_body_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | Parameter of the source C declaration. |
| `max_body_size` | `ev_ssize_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_max_body_size ( struct evhttp * http , ev_ssize_t max_body_size )
```

XXX Document.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_set_max_body_size(http := input_http; max_body_size := input_max_body_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L221) · [http.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L223)


<a id="method-capi_0bd1651f57b30cb7"></a>
## `evhttp_set_max_headers_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | Parameter of the source C declaration. |
| `max_headers_size` | `ev_ssize_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_max_headers_size ( struct evhttp * http , ev_ssize_t max_headers_size )
```

XXX Document.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_set_max_headers_size(http := input_http; max_headers_size := input_max_headers_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L218) · [http.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L220)


<a id="method-capi_65418e68c6f93782"></a>
## `evhttp_set_timeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | an evhttp object |
| `timeout_in_secs` | `int` | the timeout, in seconds |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_timeout ( struct evhttp * http , int timeout_in_secs )
```

Set the timeout for an HTTP request.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_set_timeout(http := input_http; timeout_in_secs := input_timeout_in_secs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L359) · [http.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L366)


<a id="method-capi_41f9e215b852c997"></a>
## `evhttp_set_timeout_tv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `http` | `struct evhttp *` | an evhttp object |
| `tv` | `const struct timeval *` | the timeout, or NULL |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_timeout_tv ( struct evhttp * http , const struct timeval * tv )
```

Set the timeout for an HTTP request.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_set_timeout_tv(http := input_http; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L368) · [http.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L375)


<a id="method-capi_a77bb545a0e13832"></a>
## `evhttp_start`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `address` | `const char *` | the address to which the HTTP server should be bound |
| `port` | `ev_uint16_t` | the port number on which the HTTP server should listen |

```c
EVENT2_EXPORT_SYMBOL struct evhttp * evhttp_start ( const char * address , ev_uint16_t port )
```

Start an HTTP server on the specified address and port

Start a web server on the specified address and port.

**Result:** a pointer to a newly initialized evhttp server structure
or NULL on error

deprecated: It does not allow an event base to be specified

**Call shape:**

```lm2
net\event\libevent\evhttp_start(address := input_address; port := input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:3872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L3872) · [http_compat.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L52) · [http_compat.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L63)


<a id="method-capi_d5b4aa672cefdbaa"></a>
## `evhttp_uri_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `struct evhttp_uri *` | container with parsed data |

```c
EVENT2_EXPORT_SYMBOL void evhttp_uri_free ( struct evhttp_uri * uri )
```

Free all memory allocated for a parsed uri. Only use this for URIs generated by evhttp_uri_parse.

**Native result:** `void`.

see: evhttp_uri_parse()

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_free(uri := input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1162) · [http.h:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1170)


<a id="method-capi_2945dc244802ed8d"></a>
## `evhttp_uri_get_fragment`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `const struct evhttp_uri *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_fragment ( const struct evhttp_uri * uri )
```

Return the fragment part of an evhttp_uri (excluding the leading "#"), or NULL if it has no fragment set

**Native result:** `const char *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_get_fragment(uri := input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1070) · [http.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1073)


<a id="method-capi_6dbd4c370c500b40"></a>
## `evhttp_uri_get_host`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `const struct evhttp_uri *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_host ( const struct evhttp_uri * uri )
```

Return the host part of an evhttp_uri, or NULL if it has no host set. The host may either be a regular hostname (conforming to the RFC 3986 "regname" production), or an IPv4 address, or the empty string, or a bracketed IPv6 address, or a bracketed 'IP-Future' address.

Note that having a NULL host means that the URI has no authority
section, but having an empty-string host means that the URI has an
authority section with no host part.  For example,
"mailto:user@example.com" has a host of NULL, but "file:///etc/motd"
has a host of "".

**Native result:** `const char *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_get_host(uri := input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1046) · [http.h:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1059)


<a id="method-capi_8c22f772b9cd6324"></a>
## `evhttp_uri_get_path`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `const struct evhttp_uri *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_path ( const struct evhttp_uri * uri )
```

Return the path part of an evhttp_uri, or NULL if it has no path set

**Native result:** `const char *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_get_path(uri := input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1063) · [http.h:1065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1065)


<a id="method-capi_584bc9543b27f114"></a>
## `evhttp_uri_get_port`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `const struct evhttp_uri *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_get_port ( const struct evhttp_uri * uri )
```

Return the port part of an evhttp_uri, or -1 if there is no port set.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_get_port(uri := input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1060) · [http.h:1062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1062)


<a id="method-capi_b9de77590c65db88"></a>
## `evhttp_uri_get_query`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `const struct evhttp_uri *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_query ( const struct evhttp_uri * uri )
```

Return the query part of an evhttp_uri (excluding the leading "?"), or NULL if it has no query set

**Native result:** `const char *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_get_query(uri := input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1066) · [http.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1069)


<a id="method-capi_275ad9585942f592"></a>
## `evhttp_uri_get_scheme`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `const struct evhttp_uri *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_scheme ( const struct evhttp_uri * uri )
```

Return the scheme of an evhttp_uri, or NULL if there is no scheme has been set and the evhttp_uri contains a Relative-Ref.

**Native result:** `const char *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_get_scheme(uri := input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1036) · [http.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1039)


<a id="method-capi_6b7d430b789b8bb9"></a>
## `evhttp_uri_get_userinfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `const struct evhttp_uri *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_userinfo ( const struct evhttp_uri * uri )
```

Return the userinfo part of an evhttp_uri, or NULL if it has no userinfo set.

**Native result:** `const char *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_get_userinfo(uri := input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1040) · [http.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1045)


<a id="method-capi_11e6c46eaa259ebc"></a>
## `evhttp_uri_join`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `struct evhttp_uri *` | container with parsed data |
| `buf` | `char *` | destination buffer |
| `limit` | `size_t` | destination buffer size |

```c
EVENT2_EXPORT_SYMBOL char * evhttp_uri_join ( struct evhttp_uri * uri , char * buf , size_t limit )
```

Join together the uri parts from parsed data to form a URI-Reference.

Note that no escaping of reserved characters is done on the members
of the evhttp_uri, so the generated string might not be a valid URI
unless the members of evhttp_uri are themselves valid.

**Result:** an joined uri as string or NULL on error

see: evhttp_uri_parse()

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_join(uri := input_uri; buf := input_buf; limit := input_limit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1172) · [http.h:1186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1186)


<a id="method-capi_c3055195b88196ac"></a>
## `evhttp_uri_new`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_uri * evhttp_uri_new ( void )
```

Return a new empty evhttp_uri with no fields set.

**Native result:** `struct evhttp_uri *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_new()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [http.h:1023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1023) · [http.h:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1027)


<a id="method-capi_9194d51498631c40"></a>
## `evhttp_uri_parse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `source_uri` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evhttp_uri * evhttp_uri_parse ( const char * source_uri )
```

Alias for evhttp_uri_parse_with_flags(source_uri, 0)

**Native result:** `struct evhttp_uri *`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_parse(source_uri := input_source_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1158) · [http.h:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1160)


<a id="method-capi_3e8b8c34c2a5ef50"></a>
## `evhttp_uri_parse_with_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `source_uri` | `const char *` | the request URI |
| `flags` | `unsigned` | Zero or more EVHTTP_URI_* flags to affect the behavior of the parser. |

```c
EVENT2_EXPORT_SYMBOL struct evhttp_uri * evhttp_uri_parse_with_flags ( const char * source_uri , unsigned flags )
```

Helper function to parse a URI-Reference as specified by RFC3986.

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

**Result:** uri container to hold parsed data, or NULL if there is error

see: evhttp_uri_free()

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_parse_with_flags(source_uri := input_source_uri; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1106) · [http.h:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1141)


<a id="method-capi_95e8edce9deafbc9"></a>
## `evhttp_uri_set_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `struct evhttp_uri *` | Parameter of the source C declaration. |
| `flags` | `unsigned` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_uri_set_flags ( struct evhttp_uri * uri , unsigned flags )
```

Changes the flags set on a given URI. See EVHTTP_URI_* for a list of flags.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_set_flags(uri := input_uri; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1029) · [http.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1034)


<a id="method-capi_c8592880e75d0027"></a>
## `evhttp_uri_set_fragment`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `struct evhttp_uri *` | Parameter of the source C declaration. |
| `fragment` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_fragment ( struct evhttp_uri * uri , const char * fragment )
```

Set the fragment of an evhttp_uri, or clear the fragment if fragment==NULL. The fragment should not include a leading "#". Returns 0 on success, -1 if fragment is not well-formed.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_set_fragment(uri := input_uri; fragment := input_fragment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1100) · [http.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1104)


<a id="method-capi_32a14deeb59b959d"></a>
## `evhttp_uri_set_host`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `struct evhttp_uri *` | Parameter of the source C declaration. |
| `host` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_host ( struct evhttp_uri * uri , const char * host )
```

Set the host of an evhttp_uri, or clear the host if host==NULL. Returns 0 on success, -1 if host is not well-formed.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_set_host(uri := input_uri; host := input_host)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1083) · [http.h:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1086)


<a id="method-capi_63284acaba0f8d5d"></a>
## `evhttp_uri_set_path`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `struct evhttp_uri *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_path ( struct evhttp_uri * uri , const char * path )
```

Set the path of an evhttp_uri, or clear the path if path==NULL. Returns 0 on success, -1 if path is not well-formed.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_set_path(uri := input_uri; path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1091) · [http.h:1094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1094)


<a id="method-capi_0db2fd4182333b1e"></a>
## `evhttp_uri_set_port`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `struct evhttp_uri *` | Parameter of the source C declaration. |
| `port` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_port ( struct evhttp_uri * uri , int port )
```

Set the port of an evhttp_uri, or clear the port if port==-1. Returns 0 on success, -1 if port is not well-formed.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_set_port(uri := input_uri; port := input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1087) · [http.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1090)


<a id="method-capi_fe2099d9698240ab"></a>
## `evhttp_uri_set_query`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `struct evhttp_uri *` | Parameter of the source C declaration. |
| `query` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_query ( struct evhttp_uri * uri , const char * query )
```

Set the query of an evhttp_uri, or clear the query if query==NULL. The query should not include a leading "?". Returns 0 on success, -1 if query is not well-formed.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_set_query(uri := input_uri; query := input_query)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1095) · [http.h:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1099)


<a id="method-capi_913eed7aff7d782a"></a>
## `evhttp_uri_set_scheme`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `struct evhttp_uri *` | Parameter of the source C declaration. |
| `scheme` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_scheme ( struct evhttp_uri * uri , const char * scheme )
```

Set the scheme of an evhttp_uri, or clear the scheme if scheme==NULL. Returns 0 on success, -1 if scheme is not well-formed.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_set_scheme(uri := input_uri; scheme := input_scheme)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1075) · [http.h:1078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1078)


<a id="method-capi_55ef37ee5d4da2b6"></a>
## `evhttp_uri_set_userinfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `struct evhttp_uri *` | Parameter of the source C declaration. |
| `userinfo` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_userinfo ( struct evhttp_uri * uri , const char * userinfo )
```

Set the userinfo of an evhttp_uri, or clear the userinfo if userinfo==NULL. Returns 0 on success, -1 if userinfo is not well-formed.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evhttp_uri_set_userinfo(uri := input_uri; userinfo := input_userinfo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1079) · [http.h:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1082)


<a id="method-capi_d3fad805c50bd30e"></a>
## `evhttp_uridecode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uri` | `const char *` | a URI-encode encoded URI |
| `decode_plus` | `int` | determines whether we convert '+' to space. |
| `size_out` | `size_t *` | if size_out is not NULL, *size_out is set to the size of the returned string |

```c
EVENT2_EXPORT_SYMBOL char * evhttp_uridecode ( const char * uri , int decode_plus , size_t * size_out )
```

Helper function to decode a URI-escaped string or HTTP parameter.

If 'decode_plus' is 1, then we decode the string as an HTTP parameter
value, and convert all plus ('+') characters to spaces.  If
'decode_plus' is 0, we leave all plus characters unchanged.

The returned string must be freed by the caller.

**Result:** a newly allocated unencoded URI or NULL on failure

**Call shape:**

```lm2
net\event\libevent\evhttp_uridecode(uri := input_uri; decode_plus := input_decode_plus; size_out := input_size_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L948) · [http.h:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L964)


<a id="method-capi_552fcee1a0970684"></a>
## `evhttp_uriencode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const char *` | an unencoded string |
| `size` | `ev_ssize_t` | the length of the string to encode, or -1 if the string is NUL-terminated |
| `space_to_plus` | `int` | if true, space characters in 'str' are encoded as +, not %20. |

```c
EVENT2_EXPORT_SYMBOL char * evhttp_uriencode ( const char * str , ev_ssize_t size , int space_to_plus )
```

As evhttp_encode_uri, but if 'size' is nonnegative, treat the string as being 'size' bytes long. This allows you to encode strings that may contain 0-valued bytes.

The returned string must be freed by the caller.

Helper functions to encode/decode a string for inclusion in a URI.
The returned string must be freed by the caller.

**Result:** a newly allocate URI-encoded string, or NULL on failure.

**Call shape:**

```lm2
net\event\libevent\evhttp_uriencode(str := input_str; size := input_size; space_to_plus := input_space_to_plus)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [http.c:3271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L3271) · [http.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L914) · [http.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L929)


<a id="method-capi_9d054cbf265d8a77"></a>
## `evrpc_add_hook`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vbase` | `void *` | a pointer to either struct evrpc_base or struct evrpc_pool |
| `hook_type` | `enum EVRPC_HOOK_TYPE` | either INPUT or OUTPUT |
| `cb` | `int ( * ) ( void * , struct evhttp_request * , struct evbuffer * , void * )` | the callback to call when the hook is activated |
| `cb_arg` | `void *` | an additional argument for the callback |

```c
EVENT2_EXPORT_SYMBOL void * evrpc_add_hook ( void * vbase , enum EVRPC_HOOK_TYPE hook_type , int ( * cb ) ( void * , struct evhttp_request * , struct evbuffer * , void * ) , void * cb_arg )
```

adds a processing hook to either an rpc base or rpc pool

If a hook returns TERMINATE, the processing is aborted. On CONTINUE,
the request is immediately processed after the hook returns.  If the
hook returns PAUSE, request processing stops until evrpc_resume_request()
has been called.

The add functions return handles that can be used for removing hooks.

**Result:** a handle to the hook so it can be removed later

see: evrpc_remove_hook()

**Call shape:**

```lm2
net\event\libevent\evrpc_add_hook(vbase := input_vbase; hook_type := input_hook_type; cb := input_cb; cb_arg := input_cb_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L496) · [rpc.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L513)


<a id="method-capi_585cd8a103801b75"></a>
## `evrpc_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evrpc_base *` | the evrpc_base object to be freed |

```c
EVENT2_EXPORT_SYMBOL void evrpc_free ( struct evrpc_base * base )
```

Frees the evrpc base

For now, you are responsible for making sure that no rpcs are ongoing.

**Native result:** `void`.

see: evrpc_init

**Call shape:**

```lm2
net\event\libevent\evrpc_free(base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L303) · [rpc.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L312)


<a id="method-capi_24d17f6a1e1a7a52"></a>
## `evrpc_get_reply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evrpc_req_generic *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void * evrpc_get_reply ( struct evrpc_req_generic * req )
```

**Native result:** `void *`.

**Call shape:**

```lm2
net\event\libevent\evrpc_get_reply(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L273)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9fdb7246cbb76adb"></a>
## `evrpc_get_request`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evrpc_req_generic *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void * evrpc_get_request ( struct evrpc_req_generic * req )
```

accessors for request and reply

**Native result:** `void *`.

**Call shape:**

```lm2
net\event\libevent\evrpc_get_request(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L269) · [rpc.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L271)


<a id="method-capi_10bb1a18e32c800a"></a>
## `evrpc_hook_add_meta`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `void *` | the context provided to the hook call |
| `key` | `const char *` | a NUL-terminated c-string |
| `data` | `const void *` | the data to be associated with the key |
| `data_size` | `size_t` | the size of the data |

```c
EVENT2_EXPORT_SYMBOL void evrpc_hook_add_meta ( void * ctx , const char * key , const void * data , size_t data_size )
```

adds meta data to request

evrpc_hook_add_meta() allows hooks to add meta data to a request. for
a client request, the meta data can be inserted by an outgoing request hook
and retrieved by the incoming request hook.

Adds meta data

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evrpc_hook_add_meta(ctx := input_ctx; key := input_key; data := input_data; data_size := input_data_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evrpc.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evrpc.c#L1027) · [rpc.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L539) · [rpc.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L551)


<a id="method-capi_1f31252cafc16a73"></a>
## `evrpc_hook_find_meta`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `void *` | the context provided to the hook call |
| `key` | `const char *` | a NUL-terminated c-string |
| `data` | `void * *` | pointer to a data pointer that will contain the retrieved data |
| `data_size` | `size_t *` | pointer to the size of the data |

```c
EVENT2_EXPORT_SYMBOL int evrpc_hook_find_meta ( void * ctx , const char * key , void * * data , size_t * data_size )
```

retrieves meta data previously associated

evrpc_hook_find_meta() can be used to retrieve meta data associated to a
request by a previous hook.

**Result:** 0 on success or -1 on failure

**Call shape:**

```lm2
net\event\libevent\evrpc_hook_find_meta(ctx := input_ctx; key := input_key; data := input_data; data_size := input_data_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L554) · [rpc.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L565)


<a id="method-capi_a984b15c8d7cbf8d"></a>
## `evrpc_hook_get_connection`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `void *` | the context provided to the hook call |

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evrpc_hook_get_connection ( void * ctx )
```

returns the connection object associated with the request

**Result:** a pointer to the evhttp_connection object or NULL if an error
occurred

**Call shape:**

```lm2
net\event\libevent\evrpc_hook_get_connection(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L568) · [rpc.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L576)


<a id="method-capi_6b81032c41204fcf"></a>
## `evrpc_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `struct evhttp *` | a pointer to an existing HTTP server |

```c
EVENT2_EXPORT_SYMBOL struct evrpc_base * evrpc_init ( struct evhttp * server )
```

Creates a new rpc base from which RPC requests can be received

**Result:** a newly allocated evrpc_base struct or NULL if an error occurred

see: evrpc_free()

**Call shape:**

```lm2
net\event\libevent\evrpc_init(server := input_server)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L294) · [rpc.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L301)


<a id="method-capi_966dce0f7cbcc8fa"></a>
## `evrpc_make_request`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct evrpc_request_wrapper *` | a context from EVRPC_MAKE_CTX() |

```c
EVENT2_EXPORT_SYMBOL int evrpc_make_request ( struct evrpc_request_wrapper * ctx )
```

Makes an RPC request based on the provided context.

This is a low-level function and should not be used directly
unless a custom context object is provided.  Use EVRPC_MAKE_REQUEST()
instead.

**Result:** 0 on success, -1 otherwise.

see: EVRPC_MAKE_REQUEST(), EVRPC_MAKE_CTX()

**Call shape:**

```lm2
net\event\libevent\evrpc_make_request(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L390) · [rpc.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L402)


<a id="method-capi_74bfa353d112b583"></a>
## `evrpc_make_request_ctx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pool` | `struct evrpc_pool *` | Parameter of the source C declaration. |
| `request` | `void *` | Parameter of the source C declaration. |
| `reply` | `void *` | Parameter of the source C declaration. |
| `rpcname` | `const char *` | Parameter of the source C declaration. |
| `req_marshal` | `void ( * ) ( struct evbuffer * , void * )` | Parameter of the source C declaration. |
| `rpl_clear` | `void ( * ) ( void * )` | Parameter of the source C declaration. |
| `rpl_unmarshal` | `int ( * ) ( void * , struct evbuffer * )` | Parameter of the source C declaration. |
| `cb` | `void ( * ) ( struct evrpc_status * , void * , void * , void * )` | Parameter of the source C declaration. |
| `cbarg` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evrpc_request_wrapper * evrpc_make_request_ctx ( struct evrpc_pool * pool , void * request , void * reply , const char * rpcname , void ( * req_marshal ) ( struct evbuffer * , void * ) , void ( * rpl_clear ) ( void * ) , int ( * rpl_unmarshal ) ( void * , struct evbuffer * ) , void ( * cb ) ( struct evrpc_status * , void * , void * , void * ) , void * cbarg )
```

use EVRPC_GENERATE instead

**Native result:** `struct evrpc_request_wrapper *`.

**Call shape:**

```lm2
net\event\libevent\evrpc_make_request_ctx(pool := input_pool; request := input_request; reply := input_reply; rpcname := input_rpcname; req_marshal := input_req_marshal; rpl_clear := input_rpl_clear; rpl_unmarshal := input_rpl_unmarshal; cb := input_cb; cbarg := input_cbarg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L194) · [rpc.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L196)


<a id="method-capi_7e3d8ed5f2a1b849"></a>
## `evrpc_pool_add_connection`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pool` | `struct evrpc_pool *` | the pool to which to add the connection |
| `evcon` | `struct evhttp_connection *` | the connection to add to the pool. |

```c
EVENT2_EXPORT_SYMBOL void evrpc_pool_add_connection ( struct evrpc_pool * pool , struct evhttp_connection * evcon )
```

Adds a connection over which rpc can be dispatched to the pool.

The connection object must have been newly created.

Add a connection to the RPC pool.   A request scheduled on the pool
may use any available connection.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evrpc_pool_add_connection(pool := input_pool; evcon := input_evcon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evrpc.c:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evrpc.c#L574) · [rpc.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L425) · [rpc.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L434)


<a id="method-capi_bbbedc411983d592"></a>
## `evrpc_pool_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pool` | `struct evrpc_pool *` | a pointer to an evrpc_pool allocated via evrpc_pool_new() |

```c
EVENT2_EXPORT_SYMBOL void evrpc_pool_free ( struct evrpc_pool * pool )
```

frees an rpc connection pool

**Native result:** `void`.

see: evrpc_pool_new()

**Call shape:**

```lm2
net\event\libevent\evrpc_pool_free(pool := input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L417) · [rpc.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L423)


<a id="method-capi_4ff2a7debf22c301"></a>
## `evrpc_pool_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | a pointer to an struct event_based object; can be left NULL in singled-threaded applications |

```c
EVENT2_EXPORT_SYMBOL struct evrpc_pool * evrpc_pool_new ( struct event_base * base )
```

creates an rpc connection pool

a pool has a number of connections associated with it.
rpc requests are always made via a pool.

**Result:** a newly allocated struct evrpc_pool object or NULL if an error
occurred

see: evrpc_pool_free()

**Call shape:**

```lm2
net\event\libevent\evrpc_pool_new(base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L404) · [rpc.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L416)


<a id="method-capi_b49e1c150cf6c452"></a>
## `evrpc_pool_remove_connection`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pool` | `struct evrpc_pool *` | the pool from which to remove the connection |
| `evcon` | `struct evhttp_connection *` | the connection to remove from the pool. |

```c
EVENT2_EXPORT_SYMBOL void evrpc_pool_remove_connection ( struct evrpc_pool * pool , struct evhttp_connection * evcon )
```

Removes a connection from the pool.

The connection object must have been newly created.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evrpc_pool_remove_connection(pool := input_pool; evcon := input_evcon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L437) · [rpc.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L446)


<a id="method-capi_e49265ae8f42a141"></a>
## `evrpc_pool_set_timeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pool` | `struct evrpc_pool *` | a pointer to a struct evrpc_pool object |
| `timeout_in_secs` | `int` | the number of seconds after which a request should timeout and a failure be returned to the callback. |

```c
EVENT2_EXPORT_SYMBOL void evrpc_pool_set_timeout ( struct evrpc_pool * pool , int timeout_in_secs )
```

Sets the timeout in secs after which a request has to complete. The RPC is completely aborted if it does not complete by then. Setting the timeout to 0 means that it never timeouts and can be used to implement callback type RPCs.

Any connection already in the pool will be updated with the new
timeout.  Connections added to the pool after set_timeout has be
called receive the pool timeout only if no timeout has been set
for the connection itself.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evrpc_pool_set_timeout(pool := input_pool; timeout_in_secs := input_timeout_in_secs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L449) · [rpc.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L465)


<a id="method-capi_0a99ff060da2fda4"></a>
## `evrpc_register_generic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evrpc_base *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `callback` | `void ( * ) ( struct evrpc_req_generic * , void * )` | Parameter of the source C declaration. |
| `cbarg` | `void *` | Parameter of the source C declaration. |
| `req_new` | `void * ( * ) ( void * )` | Parameter of the source C declaration. |
| `req_new_arg` | `void *` | Parameter of the source C declaration. |
| `req_free` | `void ( * ) ( void * )` | Parameter of the source C declaration. |
| `req_unmarshal` | `int ( * ) ( void * , struct evbuffer * )` | Parameter of the source C declaration. |
| `rpl_new` | `void * ( * ) ( void * )` | Parameter of the source C declaration. |
| `rpl_new_arg` | `void *` | Parameter of the source C declaration. |
| `rpl_free` | `void ( * ) ( void * )` | Parameter of the source C declaration. |
| `rpl_complete` | `int ( * ) ( void * )` | Parameter of the source C declaration. |
| `rpl_marshal` | `void ( * ) ( struct evbuffer * , void * )` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evrpc_register_generic ( struct evrpc_base * base , const char * name , void ( * callback ) ( struct evrpc_req_generic * , void * ) , void * cbarg , void * ( * req_new ) ( void * ) , void * req_new_arg , void ( * req_free ) ( void * ) , int ( * req_unmarshal ) ( void * , struct evbuffer * ) , void * ( * rpl_new ) ( void * ) , void * rpl_new_arg , void ( * rpl_free ) ( void * ) , int ( * rpl_complete ) ( void * ) , void ( * rpl_marshal ) ( struct evbuffer * , void * ) )
```

Function for registering a generic RPC with the RPC base.

Do not call this function directly, use EVRPC_REGISTER() instead.

**Native result:** `int`.

see: EVRPC_REGISTER()

**Call shape:**

```lm2
net\event\libevent\evrpc_register_generic(base := input_base; name := input_name; callback := input_callback; cbarg := input_cbarg; req_new := input_req_new; req_new_arg := input_req_new_arg; req_free := input_req_free; req_unmarshal := input_req_unmarshal; rpl_new := input_rpl_new; rpl_new_arg := input_rpl_new_arg; rpl_free := input_rpl_free; rpl_complete := input_rpl_complete; rpl_marshal := input_rpl_marshal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L595) · [rpc.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L603)


<a id="method-capi_0d9a3d9aa3b672e9"></a>
## `evrpc_register_rpc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `struct evrpc_base *` | Parameter of the source C declaration. |
| `arg2` | `struct evrpc *` | Parameter of the source C declaration. |
| `arg3` | `void ( * ) ( struct evrpc_req_generic * , void * )` | Parameter of the source C declaration. |
| `arg4` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evrpc_register_rpc ( struct evrpc_base * , struct evrpc * , void ( * ) ( struct evrpc_req_generic * , void * ) , void * )
```

Low level function for registering an RPC with a server.

Use EVRPC_REGISTER() instead.

**Native result:** `int`.

see: EVRPC_REGISTER()

**Call shape:**

```lm2
net\event\libevent\evrpc_register_rpc(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L341) · [rpc.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L349)


<a id="method-capi_f0424a84af0bb09d"></a>
## `evrpc_remove_hook`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vbase` | `void *` | a pointer to either struct evrpc_base or struct evrpc_pool |
| `hook_type` | `enum EVRPC_HOOK_TYPE` | either INPUT or OUTPUT |
| `handle` | `void *` | a handle returned by evrpc_add_hook() |

```c
EVENT2_EXPORT_SYMBOL int evrpc_remove_hook ( void * vbase , enum EVRPC_HOOK_TYPE hook_type , void * handle )
```

removes a previously added hook

remove the hook specified by the handle

**Result:** 1 on success or 0 on failure

see: evrpc_add_hook()

**Call shape:**

```lm2
net\event\libevent\evrpc_remove_hook(vbase := input_vbase; hook_type := input_hook_type; handle := input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evrpc.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evrpc.c#L164) · [rpc.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L518) · [rpc.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L527)


<a id="method-capi_2b4cd00482f56b6d"></a>
## `evrpc_request_done`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req` | `struct evrpc_req_generic *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evrpc_request_done ( struct evrpc_req_generic * req )
```

completes the server response to an rpc request

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evrpc_request_done(req := input_req)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L265) · [rpc.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L267)


<a id="method-capi_dae3e0961d4f59c2"></a>
## `evrpc_request_get_pool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct evrpc_request_wrapper *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL struct evrpc_pool * evrpc_request_get_pool ( struct evrpc_request_wrapper * ctx )
```

accessors for obscure and undocumented functionality

**Native result:** `struct evrpc_pool *`.

**Call shape:**

```lm2
net\event\libevent\evrpc_request_get_pool(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evrpc.c:1150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evrpc.c#L1150) · [rpc.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L611) · [rpc.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L613)


<a id="method-capi_0ce11ee461b67cb5"></a>
## `evrpc_request_set_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct evrpc_request_wrapper *` | Parameter of the source C declaration. |
| `cb` | `void ( * ) ( struct evrpc_status * , void * request , void * reply , void * arg )` | Parameter of the source C declaration. |
| `cb_arg` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evrpc_request_set_cb ( struct evrpc_request_wrapper * ctx , void ( * cb ) ( struct evrpc_status * , void * request , void * reply , void * arg ) , void * cb_arg )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evrpc_request_set_cb(ctx := input_ctx; cb := input_cb; cb_arg := input_cb_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L618)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b4d6e230c82bc12f"></a>
## `evrpc_request_set_pool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `struct evrpc_request_wrapper *` | Parameter of the source C declaration. |
| `pool` | `struct evrpc_pool *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evrpc_request_set_pool ( struct evrpc_request_wrapper * ctx , struct evrpc_pool * pool )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evrpc_request_set_pool(ctx := input_ctx; pool := input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L615)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_abc0d62a34f3ec1f"></a>
## `evrpc_resume_request`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vbase` | `void *` | a pointer to either struct evrpc_base or struct evrpc_pool |
| `ctx` | `void *` | the context pointer provided to the original hook call |
| `res` | `enum EVRPC_HOOK_RESULT` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evrpc_resume_request ( void * vbase , void * ctx , enum EVRPC_HOOK_RESULT res )
```

resume a paused request

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evrpc_resume_request(vbase := input_vbase; ctx := input_ctx; res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L531) · [rpc.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L537)


<a id="method-capi_9acf5d0c583da2a9"></a>
## `evrpc_send_request_generic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pool` | `struct evrpc_pool *` | Parameter of the source C declaration. |
| `request` | `void *` | Parameter of the source C declaration. |
| `reply` | `void *` | Parameter of the source C declaration. |
| `cb` | `void ( * ) ( struct evrpc_status * , void * , void * , void * )` | Parameter of the source C declaration. |
| `cb_arg` | `void *` | Parameter of the source C declaration. |
| `rpcname` | `const char *` | Parameter of the source C declaration. |
| `req_marshal` | `void ( * ) ( struct evbuffer * , void * )` | Parameter of the source C declaration. |
| `rpl_clear` | `void ( * ) ( void * )` | Parameter of the source C declaration. |
| `rpl_unmarshal` | `int ( * ) ( void * , struct evbuffer * )` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evrpc_send_request_generic ( struct evrpc_pool * pool , void * request , void * reply , void ( * cb ) ( struct evrpc_status * , void * , void * , void * ) , void * cb_arg , const char * rpcname , void ( * req_marshal ) ( struct evbuffer * , void * ) , void ( * rpl_clear ) ( void * ) , int ( * rpl_unmarshal ) ( void * , struct evbuffer * ) )
```

Function for sending a generic RPC request.

Do not call this function directly, use EVRPC_MAKE_REQUEST() instead.

**Native result:** `int`.

see: EVRPC_MAKE_REQUEST()

**Call shape:**

```lm2
net\event\libevent\evrpc_send_request_generic(pool := input_pool; request := input_request; reply := input_reply; cb := input_cb; cb_arg := input_cb_arg; rpcname := input_rpcname; req_marshal := input_req_marshal; rpl_clear := input_rpl_clear; rpl_unmarshal := input_rpl_unmarshal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L578) · [rpc.h:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L586)


<a id="method-capi_f7ace042b9701c90"></a>
## `evrpc_unregister_rpc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct evrpc_base *` | the evrpc_base object from which to unregister an RPC |
| `name` | `const char *` | the name of the rpc to unregister |

```c
EVENT2_EXPORT_SYMBOL int evrpc_unregister_rpc ( struct evrpc_base * base , const char * name )
```

Unregisters an already registered RPC

**Result:** -1 on error or 0 when successful.

see: EVRPC_REGISTER()

**Call shape:**

```lm2
net\event\libevent\evrpc_unregister_rpc(base := input_base; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rpc.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L352) · [rpc.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L363)


<a id="method-capi_a2cba449e9673969"></a>
## `evtag_consume`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evtag_consume ( struct evbuffer * evbuf )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evtag_consume(evbuf := input_evbuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tag.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b7cd4437c24492f5"></a>
## `evtag_encode_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | evbuffer to store the encoded number |
| `number` | `ev_uint32_t` | a 32-bit integer |

```c
EVENT2_EXPORT_SYMBOL void evtag_encode_int ( struct evbuffer * evbuf , ev_uint32_t number )
```

Encode an integer and store it in an evbuffer.

We encode integers by nybbles; the first nibble contains the number
of significant nibbles - 1;  this allows us to encode up to 64-bit
integers.  This function is byte-order independent.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evtag_encode_int(evbuf := input_evbuf; number := input_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tag.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L83) · [tag.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L94)


<a id="method-capi_1b1a87f01fbe8f37"></a>
## `evtag_encode_int64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `number` | `ev_uint64_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evtag_encode_int64 ( struct evbuffer * evbuf , ev_uint64_t number )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evtag_encode_int64(evbuf := input_evbuf; number := input_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tag.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L96)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a73f5289c9bd4bbe"></a>
## `evtag_init`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL void evtag_init ( void )
```

Marshaling tagged data - We assume that all tags are inserted in their numeric order - so that unknown tags will always be higher than the known ones - and we can just ignore the end of an event buffer.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evtag_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [tag.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L55) · [tag.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L62)


<a id="method-capi_9ffa2d161d62a649"></a>
## `evtag_marshal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `tag` | `ev_uint32_t` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `len` | `ev_uint32_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal ( struct evbuffer * evbuf , ev_uint32_t tag , const void * data , ev_uint32_t len )
```

Marshal a data type, the general format is as follows:

tag number: one byte; length: var bytes; payload: var bytes

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evtag_marshal(evbuf := input_evbuf; tag := input_tag; data := input_data; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_tagging.c:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event_tagging.c#L255) · [tag.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L77)


<a id="method-capi_405e2b7e9a581187"></a>
## `evtag_marshal_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `tag` | `ev_uint32_t` | Parameter of the source C declaration. |
| `data` | `struct evbuffer *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_buffer ( struct evbuffer * evbuf , ev_uint32_t tag , struct evbuffer * data )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evtag_marshal_buffer(evbuf := input_evbuf; tag := input_tag; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tag.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L80)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_205b92e1bfef11a5"></a>
## `evtag_marshal_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `tag` | `ev_uint32_t` | Parameter of the source C declaration. |
| `integer` | `ev_uint32_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_int ( struct evbuffer * evbuf , ev_uint32_t tag , ev_uint32_t integer )
```

Marshaling for integers

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evtag_marshal_int(evbuf := input_evbuf; tag := input_tag; integer := input_integer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_tagging.c:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event_tagging.c#L280) · [tag.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L99)


<a id="method-capi_583aff84de5e9be8"></a>
## `evtag_marshal_int64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `tag` | `ev_uint32_t` | Parameter of the source C declaration. |
| `integer` | `ev_uint64_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_int64 ( struct evbuffer * evbuf , ev_uint32_t tag , ev_uint64_t integer )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evtag_marshal_int64(evbuf := input_evbuf; tag := input_tag; integer := input_integer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tag.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c1736aaab7c3899"></a>
## `evtag_marshal_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `tag` | `ev_uint32_t` | Parameter of the source C declaration. |
| `string` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_string ( struct evbuffer * buf , ev_uint32_t tag , const char * string )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evtag_marshal_string(buf := input_buf; tag := input_tag; string := input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tag.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f43af7f4265b792"></a>
## `evtag_marshal_timeval`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `tag` | `ev_uint32_t` | Parameter of the source C declaration. |
| `tv` | `struct timeval *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_timeval ( struct evbuffer * evbuf , ev_uint32_t tag , struct timeval * tv )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evtag_marshal_timeval(evbuf := input_evbuf; tag := input_tag; tv := input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tag.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_396d7e2fcea19f09"></a>
## `evtag_payload_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `plength` | `ev_uint32_t *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evtag_payload_length ( struct evbuffer * evbuf , ev_uint32_t * plength )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evtag_payload_length(evbuf := input_evbuf; plength := input_plength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tag.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L121)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e67709c695dad17d"></a>
## `evtag_peek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `ptag` | `ev_uint32_t *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evtag_peek ( struct evbuffer * evbuf , ev_uint32_t * ptag )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evtag_peek(evbuf := input_evbuf; ptag := input_ptag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tag.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L117)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac889936f575ba73"></a>
## `evtag_peek_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `plength` | `ev_uint32_t *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evtag_peek_length ( struct evbuffer * evbuf , ev_uint32_t * plength )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evtag_peek_length(evbuf := input_evbuf; plength := input_plength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tag.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L119)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7ed65270cfd88c85"></a>
## `evtag_unmarshal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `struct evbuffer *` | Parameter of the source C declaration. |
| `ptag` | `ev_uint32_t *` | Parameter of the source C declaration. |
| `dst` | `struct evbuffer *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal ( struct evbuffer * src , ev_uint32_t * ptag , struct evbuffer * dst )
```

Reads the data type from an event buffer

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evtag_unmarshal(src := input_src; ptag := input_ptag; dst := input_dst)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_tagging.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event_tagging.c#L469) · [tag.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L114)


<a id="method-capi_aaa3fafd20049ab4"></a>
## `evtag_unmarshal_fixed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `struct evbuffer *` | Parameter of the source C declaration. |
| `need_tag` | `ev_uint32_t` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_fixed ( struct evbuffer * src , ev_uint32_t need_tag , void * data , size_t len )
```

Unmarshal a fixed length tag

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evtag_unmarshal_fixed(src := input_src; need_tag := input_need_tag; data := input_data; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_tagging.c:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event_tagging.c#L541) · [tag.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L133)


<a id="method-capi_6362a3562a053ec0"></a>
## `evtag_unmarshal_header`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | the buffer from which to unmarshal data |
| `ptag` | `ev_uint32_t *` | a pointer in which the tag id is being stored |

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_header ( struct evbuffer * evbuf , ev_uint32_t * ptag )
```

Unmarshals the header and returns the length of the payload

Returns an error if the payload length is above INT_MAX.

just unmarshals the header and returns the length of the remaining data

**Result:** -1 on failure or the number of bytes in the remaining payload.

**Call shape:**

```lm2
net\event\libevent\evtag_unmarshal_header(evbuf := input_evbuf; ptag := input_ptag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_tagging.c:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event_tagging.c#L440) · [tag.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L64) · [tag.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L74)


<a id="method-capi_a2d7f8083964ed9e"></a>
## `evtag_unmarshal_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `need_tag` | `ev_uint32_t` | Parameter of the source C declaration. |
| `pinteger` | `ev_uint32_t *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_int ( struct evbuffer * evbuf , ev_uint32_t need_tag , ev_uint32_t * pinteger )
```

Marshaling for integers

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evtag_unmarshal_int(evbuf := input_evbuf; need_tag := input_need_tag; pinteger := input_pinteger)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_tagging.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event_tagging.c#L487) · [tag.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L126)


<a id="method-capi_a43c772f8437fa95"></a>
## `evtag_unmarshal_int64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `need_tag` | `ev_uint32_t` | Parameter of the source C declaration. |
| `pinteger` | `ev_uint64_t *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_int64 ( struct evbuffer * evbuf , ev_uint32_t need_tag , ev_uint64_t * pinteger )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evtag_unmarshal_int64(evbuf := input_evbuf; need_tag := input_need_tag; pinteger := input_pinteger)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tag.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L129)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2abf4d6ab3cef78f"></a>
## `evtag_unmarshal_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `need_tag` | `ev_uint32_t` | Parameter of the source C declaration. |
| `pstring` | `char * *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_string ( struct evbuffer * evbuf , ev_uint32_t need_tag , char * * pstring )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evtag_unmarshal_string(evbuf := input_evbuf; need_tag := input_need_tag; pstring := input_pstring)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tag.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L137)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3cc3bd78dc3dd428"></a>
## `evtag_unmarshal_timeval`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `evbuf` | `struct evbuffer *` | Parameter of the source C declaration. |
| `need_tag` | `ev_uint32_t` | Parameter of the source C declaration. |
| `ptv` | `struct timeval *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_timeval ( struct evbuffer * evbuf , ev_uint32_t need_tag , struct timeval * ptv )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evtag_unmarshal_timeval(evbuf := input_evbuf; need_tag := input_need_tag; ptv := input_ptv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tag.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L141)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8b61b0d604a29379"></a>
## `evthread_enable_lock_debugging`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL void evthread_enable_lock_debugging ( void )
```

Enable debugging wrappers around the current lock callbacks. If Libevent makes one of several common locking errors, exit with an assertion failure.

If you're going to call this function, you must do so before any locks are
allocated.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evthread_enable_lock_debugging()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [thread.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L221) · [thread.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L228)


<a id="method-capi_47e9edb4d787db76"></a>
## `evthread_enable_lock_debuging`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL void evthread_enable_lock_debuging ( void )
```

Old (misspelled) version: This is deprecated; use evthread_enable_log_debugging instead.

misspelled version for backward compatibility

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evthread_enable_lock_debuging()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [evthread.c:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evthread.c#L310) · [thread.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L230) · [thread.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L233)


<a id="method-capi_8fbd39dd6cbf1134"></a>
## `evthread_make_base_notifiable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `struct event_base *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evthread_make_base_notifiable ( struct event_base * base )
```

Make sure it's safe to tell an event base to wake up from another thread or a signal handler.

You shouldn't need to call this by hand; configuring the base with thread
support should be necessary and sufficient.

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\evthread_make_base_notifiable(base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [thread.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L238) · [thread.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L247)


<a id="method-capi_a556fca136a85654"></a>
## `evthread_set_condition_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct evthread_condition_callbacks *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evthread_set_condition_callbacks ( const struct evthread_condition_callbacks * )
```

Sets a group of functions that Libevent should use for condition variables. For full information on the required callback API, see the documentation for the individual members of evthread_condition_callbacks.

Note that if you're using Windows or the Pthreads threading library, you
probably shouldn't call this function; instead, use
evthread_use_windows_threads() or evthread_use_pthreads() if you can.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evthread_set_condition_callbacks(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [thread.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L172) · [thread.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L181)


<a id="method-capi_709ef3674d9f9dea"></a>
## `evthread_set_id_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `id_fn` | `unsigned long ( * ) ( void )` | the identify function Libevent should invoke to determine the identity of a thread. |

```c
EVENT2_EXPORT_SYMBOL void evthread_set_id_callback ( unsigned long ( * id_fn ) ( void ) )
```

Sets the function for determining the thread id.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evthread_set_id_callback(id_fn := input_id_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [thread.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L184) · [thread.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L192)


<a id="method-capi_2d81d102dbff6eb1"></a>
## `evthread_set_lock_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const struct evthread_lock_callbacks *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evthread_set_lock_callbacks ( const struct evthread_lock_callbacks * )
```

Sets a group of functions that Libevent should use for locking. For full information on the required callback API, see the documentation for the individual members of evthread_lock_callbacks.

Note that if you're using Windows or the Pthreads threading library, you
probably shouldn't call this function; instead, use
evthread_use_windows_threads() or evthread_use_posix_threads() if you can.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evthread_set_lock_callbacks(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [thread.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L121) · [thread.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L130)


<a id="method-capi_092cf97bd2a20bdf"></a>
## `evthread_use_pthreads`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL int evthread_use_pthreads ( void )
```

Sets up Libevent for use with Pthreads locking and thread ID functions. Unavailable if Libevent is not build for use with pthreads. Requires libraries to link against Libevent_pthreads as well as Libevent.

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\evthread_use_pthreads()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [thread.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L209) · [thread.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L215)


<a id="method-capi_4dbe4e7338806cf5"></a>
## `evthread_use_windows_threads`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL int evthread_use_windows_threads ( void )
```

Sets up Libevent for use with Windows builtin locking and thread ID functions. Unavailable if Libevent is not built for Windows.

**Result:** 0 on success, -1 on failure.

**Call shape:**

```lm2
net\event\libevent\evthread_use_windows_threads()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [thread.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L196) · [thread.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L201)


<a id="method-capi_7a38afe9be0d1fcf"></a>
## `evutil_ascii_strcasecmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str1` | `const char *` | Parameter of the source C declaration. |
| `str2` | `const char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evutil_ascii_strcasecmp ( const char * str1 , const char * str2 )
```

As strcasecmp, but always compares the characters in locale-independent ASCII. That's useful if you're handling data in ASCII-based protocols.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_ascii_strcasecmp(str1 := input_str1; str2 := input_str2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L658) · [util.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L662)


<a id="method-capi_83d0fce86cd0ec42"></a>
## `evutil_ascii_strncasecmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str1` | `const char *` | Parameter of the source C declaration. |
| `str2` | `const char *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evutil_ascii_strncasecmp ( const char * str1 , const char * str2 , size_t n )
```

As strncasecmp, but always compares the characters in locale-independent ASCII. That's useful if you're handling data in ASCII-based protocols.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_ascii_strncasecmp(str1 := input_str1; str2 := input_str2; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L663) · [util.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L667)


<a id="method-capi_685c0cf74515b762"></a>
## `evutil_closesocket`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | The socket to be closed |

```c
EVENT2_EXPORT_SYMBOL int evutil_closesocket ( evutil_socket_t sock )
```

Do the platform-specific call needed to close a socket returned from socket() or accept().

**Result:** 0 on success (whether the operation is supported or not),
-1 on failure

**Call shape:**

```lm2
net\event\libevent\evutil_closesocket(sock := input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L447) · [util.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L455)


<a id="method-capi_bce747e11186a060"></a>
## `evutil_configure_monotonic_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `timer` | `struct evutil_monotonic_timer *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evutil_configure_monotonic_time ( struct evutil_monotonic_timer * timer , int flags )
```

Set up a struct evutil_monotonic_timer; flags can include EV_MONOT_PRECISE and EV_MONOT_FALLBACK.

Set up a struct evutil_monotonic_timer for initial use

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_configure_monotonic_time(timer := input_timer; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evutil_time.c:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil_time.c#L275) · [util.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L357) · [util.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L361)


<a id="method-capi_91ea42019e662938"></a>
## `evutil_date_rfc1123`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `date` | `char *` | Parameter of the source C declaration. |
| `datelen` | `const size_t` | Parameter of the source C declaration. |
| `tm` | `const struct tm *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evutil_date_rfc1123 ( char * date , const size_t datelen , const struct tm * tm )
```

Format a date string using RFC 1123 format (used in HTTP). If `tm` is NULL, current system's time will be used. The number of characters written will be returned. One should check if the return value is smaller than `datelen` to check if the result is truncated or not.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_date_rfc1123(date := input_date; datelen := input_datelen; tm := input_tm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L334) · [util.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L341)


<a id="method-capi_ce9665dc2743099c"></a>
## `evutil_freeaddrinfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ai` | `struct evutil_addrinfo *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evutil_freeaddrinfo ( struct evutil_addrinfo * ai )
```

Release storage allocated by evutil_getaddrinfo or evdns_getaddrinfo.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evutil_freeaddrinfo(ai := input_ai)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L811) · [util.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L813)


<a id="method-capi_6270ba290809579f"></a>
## `evutil_gai_strerror`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `err` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const char * evutil_gai_strerror ( int err )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
net\event\libevent\evutil_gai_strerror(err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L816)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3dea7e5af079b4e8"></a>
## `evutil_getaddrinfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nodename` | `const char *` | Parameter of the source C declaration. |
| `servname` | `const char *` | Parameter of the source C declaration. |
| `hints_in` | `const struct evutil_addrinfo *` | Parameter of the source C declaration. |
| `res` | `struct evutil_addrinfo * *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evutil_getaddrinfo ( const char * nodename , const char * servname , const struct evutil_addrinfo * hints_in , struct evutil_addrinfo * * res )
```

This function clones getaddrinfo for systems that don't have it. For full details, see RFC 3493, section 6.1.

Limitations:
- When the system has no getaddrinfo, we fall back to gethostbyname_r or
gethostbyname, with their attendant issues.
- The AI_V4MAPPED and AI_ALL flags are not currently implemented.

For a nonblocking variant, see evdns_getaddrinfo.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_getaddrinfo(nodename := input_nodename; servname := input_servname; hints_in := input_hints_in; res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L796) · [util.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L808)


<a id="method-capi_c8096affd41de0e9"></a>
## `evutil_gettime_monotonic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `timer` | `struct evutil_monotonic_timer *` | Parameter of the source C declaration. |
| `tp` | `struct timeval *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evutil_gettime_monotonic ( struct evutil_monotonic_timer * timer , struct timeval * tp )
```

Query the current monotonic time from a struct evutil_monotonic_timer previously configured with evutil_configure_monotonic_time(). Monotonic time is guaranteed never to run in reverse, but is not necessarily epoch- based, or relative to any other definite point. Use it to make reliable measurements of elapsed time between events even when the system time may be changed.

It is not safe to use this funtion on the same timer from multiple
threads.

Query the current monotonic time

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_gettime_monotonic(timer := input_timer; tp := input_tp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evutil_time.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil_time.c#L285) · [util.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L364) · [util.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L375)


<a id="method-capi_c6c93794ab16fb9c"></a>
## `evutil_gettimeofday`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tv` | `struct timeval *` | Parameter of the source C declaration. |
| `tz` | `struct timezone *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evutil_gettimeofday ( struct timeval * tv , struct timezone * tz )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_gettimeofday(tv := input_tv; tz := input_tz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L590)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_83122e5f5e694a8f"></a>
## `evutil_inet_ntop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `af` | `int` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const char * evutil_inet_ntop ( int af , const void * src , char * dst , size_t len )
```

Replacement for inet_ntop for platforms which lack it.

**Native result:** `const char *`.

**Call shape:**

```lm2
net\event\libevent\evutil_inet_ntop(af := input_af; src := input_src; dst := input_dst; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L612) · [util.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L614)


<a id="method-capi_0f48d0187b6062ec"></a>
## `evutil_inet_pton`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `af` | `int` | Parameter of the source C declaration. |
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evutil_inet_pton ( int af , const char * src , void * dst )
```

Replacement for inet_pton for platforms which lack it.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_inet_pton(af := input_af; src := input_src; dst := input_dst)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L621) · [util.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L623)


<a id="method-capi_8b3421b0ba1e7d23"></a>
## `evutil_inet_pton_scope`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `af` | `int` | Parameter of the source C declaration. |
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `indexp` | `unsigned *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evutil_inet_pton_scope ( int af , const char * src , void * dst , unsigned * indexp )
```

Variation of inet_pton that also parses IPv6 scopes. Public for unit tests. No reason to call this directly.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_inet_pton_scope(af := input_af; src := input_src; dst := input_dst; indexp := input_indexp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L615) · [util.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L619)


<a id="method-capi_f8e9b44e47313b35"></a>
## `evutil_make_listen_socket_ipv6only`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | The socket to make in ipv6only working mode |

```c
EVENT2_EXPORT_SYMBOL int evutil_make_listen_socket_ipv6only ( evutil_socket_t sock )
```

Set ipv6 only bind socket option to make listener work only in ipv6 sockets.

According to RFC3493 and most Linux distributions, default value for the
sockets is to work in IPv4-mapped mode. In IPv4-mapped mode, it is not possible
to bind same port from different IPv4 and IPv6 handlers.

**Result:** 0 on success, -1 on failure

**Call shape:**

```lm2
net\event\libevent\evutil_make_listen_socket_ipv6only(sock := input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L426) · [util.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L436)


<a id="method-capi_9a64732187328f5b"></a>
## `evutil_make_listen_socket_reuseable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | The socket to make reusable |

```c
EVENT2_EXPORT_SYMBOL int evutil_make_listen_socket_reuseable ( evutil_socket_t sock )
```

Do platform-specific operations to make a listener socket reusable.

Specifically, we want to make sure that another program will be able
to bind this address right after we've closed the listener.

This differs from Windows's interpretation of "reusable", which
allows multiple listeners to bind the same address at the same time.

**Result:** 0 on success, -1 on failure

**Call shape:**

```lm2
net\event\libevent\evutil_make_listen_socket_reuseable(sock := input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L399) · [util.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L411)


<a id="method-capi_a5bc77ff4ae69835"></a>
## `evutil_make_listen_socket_reuseable_port`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | The socket to make reusable |

```c
EVENT2_EXPORT_SYMBOL int evutil_make_listen_socket_reuseable_port ( evutil_socket_t sock )
```

Do platform-specific operations to make a listener port reusable.

Specifically, we want to make sure that multiple programs which also
set the same socket option will be able to bind, listen at the same time.

This is a feature available only to Linux 3.9+

**Result:** 0 on success, -1 on failure

**Call shape:**

```lm2
net\event\libevent\evutil_make_listen_socket_reuseable_port(sock := input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L413) · [util.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L424)


<a id="method-capi_8fb5e6ab3f842be2"></a>
## `evutil_make_socket_closeonexec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | The socket to be closed |

```c
EVENT2_EXPORT_SYMBOL int evutil_make_socket_closeonexec ( evutil_socket_t sock )
```

Do platform-specific operations as needed to close a socket upon a successful execution of one of the exec*() functions.

**Result:** 0 on success, -1 on failure

**Call shape:**

```lm2
net\event\libevent\evutil_make_socket_closeonexec(sock := input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L438) · [util.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L445)


<a id="method-capi_43587dccae11997f"></a>
## `evutil_make_socket_nonblocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | The socket to make nonblocking |

```c
EVENT2_EXPORT_SYMBOL int evutil_make_socket_nonblocking ( evutil_socket_t sock )
```

Do platform-specific operations as needed to make a socket nonblocking.

**Result:** 0 on success, -1 on failure

**Call shape:**

```lm2
net\event\libevent\evutil_make_socket_nonblocking(sock := input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L391) · [util.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L397)


<a id="method-capi_3cad4869ac051a72"></a>
## `evutil_make_tcp_listen_socket_deferred`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | The listening socket to to make deferred |

```c
EVENT2_EXPORT_SYMBOL int evutil_make_tcp_listen_socket_deferred ( evutil_socket_t sock )
```

Do platform-specific operations, if possible, to make a tcp listener socket defer accept()s until there is data to read.

Not all platforms support this.  You don't want to do this for every
listener socket: only the ones that implement a protocol where the
client transmits before the server needs to respond.

**Result:** 0 on success (whether the operation is supported or not),
-1 on failure

**Call shape:**

```lm2
net\event\libevent\evutil_make_tcp_listen_socket_deferred(sock := input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L458) · [util.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L470)


<a id="method-capi_6a2a7b1ac1a381df"></a>
## `evutil_monotonic_timer_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `timer` | `struct evutil_monotonic_timer *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evutil_monotonic_timer_free ( struct evutil_monotonic_timer * timer )
```

Free a struct evutil_monotonic_timer that was allocated using evutil_monotonic_timer_new().

Free a struct evutil_monotonic_timer

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evutil_monotonic_timer_free(timer := input_timer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evutil_time.c:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil_time.c#L264) · [util.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L351) · [util.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L355)


<a id="method-capi_398bde009c88750d"></a>
## `evutil_monotonic_timer_new`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL struct evutil_monotonic_timer * evutil_monotonic_timer_new ( void )
```

Allocate a new struct evutil_monotonic_timer for use with the evutil_configure_monotonic_time() and evutil_gettime_monotonic() functions. You must configure the timer with evutil_configure_monotonic_time() before using it.

Allocate a new struct evutil_monotonic_timer

**Native result:** `struct evutil_monotonic_timer *`.

**Call shape:**

```lm2
net\event\libevent\evutil_monotonic_timer_new()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [evutil_time.c:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil_time.c#L247) · [util.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L343) · [util.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L349)


<a id="method-capi_581fac0b0e0521b3"></a>
## `evutil_parse_sockaddr_port`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const char *` | The string to parse. |
| `out` | `struct sockaddr *` | A struct sockaddr to hold the result.  This should probably be a struct sockaddr_storage. |
| `outlen` | `int *` | A pointer to the number of bytes that that 'out' can safely hold.  Set to the number of bytes used in 'out' on success. |

```c
EVENT2_EXPORT_SYMBOL int evutil_parse_sockaddr_port ( const char * str , struct sockaddr * out , int * outlen )
```

Parse an IPv4 or IPv6 address, with optional port, from a string.

Recognized formats are:
- [IPv6Address]:port
- [IPv6Address]
- IPv6Address
- IPv4Address:port
- IPv4Address

If no port is specified, the port in the output is set to 0.

**Result:** -1 if the address is not well-formed, if the port is out of range,
or if out is not large enough to hold the result.  Otherwise returns
0 on success.

**Call shape:**

```lm2
net\event\libevent\evutil_parse_sockaddr_port(str := input_str; out := input_out; outlen := input_outlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L626) · [util.h:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L647)


<a id="method-capi_2d53deee1c94b84f"></a>
## `evutil_secure_rng_add_bytes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dat` | `const char *` | a buffer full of a strong source of random numbers |
| `datlen` | `size_t` | the number of bytes to read from datlen |

```c
EVENT2_EXPORT_SYMBOL void evutil_secure_rng_add_bytes ( const char * dat , size_t datlen )
```

Seed the random number generator with extra random bytes.

You should almost never need to call this function; it should be
sufficient to invoke evutil_secure_rng_init(), or let Libevent take
care of calling evutil_secure_rng_init() on its own.

If you call this function as a _replacement_ for the regular
entropy sources, then you need to be sure that your input
contains a fairly large amount of strong entropy.  Doing so is
notoriously hard: most people who try get it wrong.  Watch out!

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evutil_secure_rng_add_bytes(dat := input_dat; datlen := input_datlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L866) · [util.h:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L881)


<a id="method-capi_7ea7fc027bff4e9c"></a>
## `evutil_secure_rng_get_bytes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `void *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL void evutil_secure_rng_get_bytes ( void * buf , size_t n )
```

Generate n bytes of secure pseudorandom data, and store them in buf.

Current versions of Libevent use an ARC4-based random number generator,
seeded using the platform's entropy source (/dev/urandom on Unix-like
systems; CryptGenRandom on Windows).  This is not actually as secure as it
should be: ARC4 is a pretty lousy cipher, and the current implementation
provides only rudimentary prediction- and backtracking-resistance.  Don't
use this for serious cryptographic applications.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\evutil_secure_rng_get_bytes(buf := input_buf; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L818) · [util.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L828)


<a id="method-capi_6ce38afd1989eccb"></a>
## `evutil_secure_rng_init`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL int evutil_secure_rng_init ( void )
```

Seed the secure random number generator if needed, and return 0 on success or -1 on failure.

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

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_secure_rng_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [util.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L830) · [util.h:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L847)


<a id="method-capi_57a86b6e7f97c3ea"></a>
## `evutil_secure_rng_set_urandom_device_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fname` | `char *` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evutil_secure_rng_set_urandom_device_file ( char * fname )
```

Set a filename to use in place of /dev/urandom for seeding the secure PRNG. Return 0 on success, -1 on failure.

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

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_secure_rng_set_urandom_device_file(fname := input_fname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evutil_rand.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil_rand.c#L27) · [util.h:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L849) · [util.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L863)


<a id="method-capi_ea967dcaf7a05d6e"></a>
## `evutil_snprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `char *` | Parameter of the source C declaration. |
| `buflen` | `size_t` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
EVENT2_EXPORT_SYMBOL int evutil_snprintf ( char * buf , size_t buflen , const char * format , ... ) __attribute__ ( ( format ( printf , 3 , 4 ) ) )
```

Replacement for snprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.

**Native result:** `int`.

**Call form:** variadic arguments require a finite typed specialization

Source: [util.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L593) · [util.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L597)


<a id="method-capi_24c991a7dcfeb968"></a>
## `evutil_sockaddr_cmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sa1` | `const struct sockaddr *` | Parameter of the source C declaration. |
| `sa2` | `const struct sockaddr *` | Parameter of the source C declaration. |
| `include_port` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evutil_sockaddr_cmp ( const struct sockaddr * sa1 , const struct sockaddr * sa2 , int include_port )
```

Compare two sockaddrs; return 0 if they are equal, or less than 0 if sa1 preceeds sa2, or greater than 0 if sa1 follows sa2. If include_port is true, consider the port as well as the address. Only implemented for AF_INET and AF_INET6 addresses. The ordering is not guaranteed to remain the same between Libevent versions.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_sockaddr_cmp(sa1 := input_sa1; sa2 := input_sa2; include_port := input_include_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L649) · [util.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L655)


<a id="method-capi_104a259a0f8c50d3"></a>
## `evutil_socket_error_to_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `errcode` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL const char * evutil_socket_error_to_string ( int errcode )
```

Convert a socket error to a string.

Equivalent to strerror, but for windows socket errors.

**Native result:** `const char *`.

**Call shape:**

```lm2
net\event\libevent\evutil_socket_error_to_string(errcode := input_errcode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [evutil.c:1756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil.c#L1756) · [util.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L481) · [util.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L483)


<a id="method-capi_6777fe67208c8787"></a>
## `evutil_socket_geterror`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `evutil_socket_t` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evutil_socket_geterror ( evutil_socket_t sock )
```

Return the most recent socket error to occur on sock.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_socket_geterror(sock := input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L478) · [util.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L480)


<a id="method-capi_0bf5b85169b3abda"></a>
## `evutil_socketpair`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `int` | Parameter of the source C declaration. |
| `type` | `int` | Parameter of the source C declaration. |
| `protocol` | `int` | Parameter of the source C declaration. |
| `sv` | `evutil_socket_t [ 2 ]` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evutil_socketpair ( int d , int type , int protocol , evutil_socket_t sv [ 2 ] )
```

Create two new sockets that are connected to each other.

On Unix, this simply calls socketpair().  On Windows, it uses the
loopback network interface on 127.0.0.1, and only
AF_INET,SOCK_STREAM are supported.

(This may fail on some Windows hosts where firewall software has cleverly
decided to keep 127.0.0.1 from talking to itself.)

Parameters and return values are as for socketpair()

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_socketpair(d := input_d; type := input_type; protocol := input_protocol; sv := input_sv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L378) · [util.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L390)


<a id="method-capi_b0a116c36fc022a4"></a>
## `evutil_strtoll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `endptr` | `char * *` | Parameter of the source C declaration. |
| `base` | `int` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL ev_int64_t evutil_strtoll ( const char * s , char * * endptr , int base )
```

Parse a 64-bit value from a string. Arguments are as for strtol.

**Native result:** `ev_int64_t`.

**Call shape:**

```lm2
net\event\libevent\evutil_strtoll(s := input_s; endptr := input_endptr; base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L580) · [util.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L582)


<a id="method-capi_b363b678e23e8c46"></a>
## `evutil_vsnprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `char *` | Parameter of the source C declaration. |
| `buflen` | `size_t` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `ap` | `va_list` | Parameter of the source C declaration. |

```c
EVENT2_EXPORT_SYMBOL int evutil_vsnprintf ( char * buf , size_t buflen , const char * format , va_list ap ) __attribute__ ( ( format ( printf , 3 , 0 ) ) )
```

Replacement for vsnprintf to get consistent behavior on platforms for which the return value of snprintf does not conform to C99.

**Native result:** `int`.

**Call shape:**

```lm2
net\event\libevent\evutil_vsnprintf(buf := input_buf; buflen := input_buflen; format := input_format; ap := input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [util.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L602) · [util.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L606)


<a id="method-capi_713545821f884f86"></a>
## `libevent_global_shutdown`

### Arguments

No arguments.

```c
EVENT2_EXPORT_SYMBOL void libevent_global_shutdown ( void )
```

Release up all globally-allocated resources allocated by Libevent.

This function does not free developer-controlled resources like
event_bases, events, bufferevents, listeners, and so on.  It only releases
resources like global locks that there is no other way to free.

It is not actually necessary to call this function before exit: every
resource that it frees would be released anyway on exit.  It mainly exists
so that resource-leak debugging tools don't see Libevent as holding
resources at exit.

You should only call this function when no other Libevent functions will
be invoked -- e.g., when cleanly exiting a program.

**Native result:** `void`.

**Call shape:**

```lm2
net\event\libevent\libevent_global_shutdown()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [event.h:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1651) · [event.h:1666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1666)
