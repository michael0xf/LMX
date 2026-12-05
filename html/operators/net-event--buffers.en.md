# Buffers and stream I/O

Buffers and stream I/O — the Libevent library.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Group: `net\event`.

An evbuffer stores a byte sequence, while a bufferevent connects input and output buffers to communication events. Consume input from its buffer and queue output in its buffer; watermarks and rate limits control pending work.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Portable event dispatch and buffered I/O. |

<a id="purpose-buffers"></a>
## Buffers and stream I/O

### Watermarks and rate limits

A watermark controls when notification occurs; a rate limit controls transfer volume over time.

- `net\event\bufferevent_add_to_rate_limit_group`
- `net\event\bufferevent_decrement_read_limit`
- `net\event\bufferevent_decrement_write_limit`
- `net\event\bufferevent_get_read_limit` — Return the current read or write bucket size for a bufferevent.
- `net\event\bufferevent_get_token_bucket_cfg`
- `net\event\bufferevent_get_write_limit`
- `net\event\bufferevent_getwatermark` — Retrieves the watermarks for read or write events.
- `net\event\bufferevent_rate_limit_group_decrement_read`
- `net\event\bufferevent_rate_limit_group_decrement_write`
- `net\event\bufferevent_rate_limit_group_free` — Free a rate-limiting group.
- `net\event\bufferevent_rate_limit_group_get_read_limit` — Return the read or write bucket size for a bufferevent rate limit group.
- `net\event\bufferevent_rate_limit_group_get_totals` — Inspect the total bytes read/written on a group.
- `net\event\bufferevent_rate_limit_group_get_write_limit`
- `net\event\bufferevent_rate_limit_group_new` — Create a new rate-limit group for bufferevents.
- `net\event\bufferevent_rate_limit_group_reset_totals` — Reset the total bytes read/written on a group.
- `net\event\bufferevent_rate_limit_group_set_cfg` — Change the rate-limiting settings for a given rate-limiting group.
- `net\event\bufferevent_rate_limit_group_set_min_share` — Change the smallest quantum we're willing to allocate to any single bufferevent in a group for reading or writing at a time.
- `net\event\bufferevent_remove_from_rate_limit_group` — Remove 'bev' from its current rate-limit group (if any).
- `net\event\bufferevent_set_rate_limit` — Set the rate-limit of a the bufferevent 'bev' to the one specified in 'cfg'.
- `net\event\bufferevent_setwatermark` — Sets the watermarks for read and write events.
- `net\event\ev_token_bucket_cfg_free` — Free all storage held in 'cfg'.
- `net\event\ev_token_bucket_cfg_new` — Initialize and return a new object to configure the rate-limiting behavior of bufferevents.

### Buffered communication

Input and output buffers are serviced through readiness events and callbacks.

- `net\event\bufferevent_base_set` — Assign a bufferevent to a specific event_base.
- `net\event\bufferevent_decref` — Public interface to manually decrement the reference count of a bufferevent
- `net\event\bufferevent_disable`
- `net\event\bufferevent_enable`
- `net\event\bufferevent_filter_new` — Allocate a new filtering bufferevent on top of an existing bufferevent.
- `net\event\bufferevent_flush` — Triggers the bufferevent to produce more data if possible.
- `net\event\bufferevent_free` — Deallocate the storage associated with a bufferevent structure.
- `net\event\bufferevent_get_base`
- `net\event\bufferevent_get_enabled`
- `net\event\bufferevent_get_input`
- `net\event\bufferevent_get_max_single_read` — Get the current size limit for single read operation.
- `net\event\bufferevent_get_max_single_write` — Get the current size limit for single write operation.
- `net\event\bufferevent_get_max_to_read`
- `net\event\bufferevent_get_max_to_write`
- `net\event\bufferevent_get_openssl_error`
- `net\event\bufferevent_get_output`
- `net\event\bufferevent_get_priority`
- `net\event\bufferevent_get_underlying`
- `net\event\bufferevent_getcb` — Retrieves the callbacks for a bufferevent.
- `net\event\bufferevent_getfd`
- `net\event\bufferevent_incref` — Public interface to manually increase the reference count of a bufferevent this is useful in situations where a user may reference the bufferevent somewhere else (unknown to libevent)
- `net\event\bufferevent_lock` — Acquire the lock on a bufferevent.
- `net\event\bufferevent_new`
- `net\event\bufferevent_openssl_filter_new` — Create a new SSL bufferevent to send its data over another bufferevent.
- `net\event\bufferevent_openssl_get_allow_dirty_shutdown` — Control how to report dirty SSL shutdowns.
- `net\event\bufferevent_openssl_get_ssl`
- `net\event\bufferevent_openssl_set_allow_dirty_shutdown`
- `net\event\bufferevent_openssl_socket_new` — Create a new SSL bufferevent to send its data over an SSL * on a socket.
- `net\event\bufferevent_pair_get_partner` — Given one bufferevent returned by bufferevent_pair_new(), returns the other one if it still exists.
- `net\event\bufferevent_pair_new` — Allocate a pair of linked bufferevents.
- `net\event\bufferevent_priority_set` — Assign a priority to a bufferevent.
- `net\event\bufferevent_read` — Read data from a bufferevent buffer.
- `net\event\bufferevent_read_buffer` — Read data from a bufferevent buffer into an evbuffer.
- `net\event\bufferevent_set_max_single_read` — Set the size limit for single read operation.
- `net\event\bufferevent_set_max_single_write` — Set the size limit for single write operation.
- `net\event\bufferevent_set_timeouts` — Set the read and write timeout for a bufferevent.
- `net\event\bufferevent_setcb` — Changes the callbacks for a bufferevent.
- `net\event\bufferevent_setfd` — Changes the file descriptor on which the bufferevent operates.
- `net\event\bufferevent_settimeout` — Set the read and write timeout for a buffered event.
- `net\event\bufferevent_socket_connect` — Launch a connect() attempt with a socket-based bufferevent.
- `net\event\bufferevent_socket_connect_hostname` — Resolve the hostname 'hostname' and connect to it as with bufferevent_socket_connect().
- `net\event\bufferevent_socket_new`
- `net\event\bufferevent_ssl_renegotiate` — Tells a bufferevent to begin SSL renegotiation.
- `net\event\bufferevent_trigger` — Triggers bufferevent data callbacks.
- `net\event\bufferevent_trigger_event` — Triggers the bufferevent event callback.
- `net\event\bufferevent_unlock` — Release the lock on a bufferevent.
- `net\event\bufferevent_write` — Write data to a bufferevent buffer.
- `net\event\bufferevent_write_buffer` — Write data from an evbuffer to a bufferevent buffer.

### Byte buffers

Data is appended and consumed from the front; some operations use accessible regions without an intermediate copy.

- `net\event\evbuffer_add` — Append data to the end of an evbuffer.
- `net\event\evbuffer_add_buffer` — Move all data from one evbuffer into another evbuffer.
- `net\event\evbuffer_add_buffer_reference` — Copy data from one evbuffer into another evbuffer.
- `net\event\evbuffer_add_cb` — Add a new callback to an evbuffer.
- `net\event\evbuffer_add_file` — Copy data from a file into the evbuffer for writing to a socket.
- `net\event\evbuffer_add_file_segment` — Insert some or all of an evbuffer_file_segment at the end of an evbuffer
- `net\event\evbuffer_add_iovec` — Append data from 1 or more iovec's to an evbuffer
- `net\event\evbuffer_add_printf` — Append a formatted string to the end of an evbuffer.
- `net\event\evbuffer_add_reference` — Reference memory into an evbuffer without copying.
- `net\event\evbuffer_add_vprintf` — Append a va_list formatted string to the end of an evbuffer.
- `net\event\evbuffer_cb_clear_flags` — Change the flags that are set for a callback on a buffer by removing some
- `net\event\evbuffer_cb_set_flags` — Change the flags that are set for a callback on a buffer by adding more.
- `net\event\evbuffer_clear_flags` — Change the flags that are set for an evbuffer by removing some.
- `net\event\evbuffer_commit_space` — Commits previously reserved space.
- `net\event\evbuffer_copyout` — Read data from an evbuffer, and leave the buffer unchanged.
- `net\event\evbuffer_copyout_from` — Read data from the middle of an evbuffer, and leave the buffer unchanged.
- `net\event\evbuffer_defer_callbacks` — Force all the callbacks on an evbuffer to be run, not immediately after the evbuffer is altered, but instead from inside the event loop.
- `net\event\evbuffer_drain` — Remove a specified number of bytes data from the beginning of an evbuffer.
- `net\event\evbuffer_enable_locking` — Enable locking on an evbuffer so that it can safely be used by multiple threads at the same time.
- `net\event\evbuffer_expand` — Expands the available space in an evbuffer.
- `net\event\evbuffer_file_segment_add_cleanup_cb` — Add cleanup callback and argument for the callback to an evbuffer_file_segment.
- `net\event\evbuffer_file_segment_free`
- `net\event\evbuffer_file_segment_new` — Create and return a new evbuffer_file_segment for reading data from a file and sending it out via an evbuffer.
- `net\event\evbuffer_find` — Find a string within an evbuffer.
- `net\event\evbuffer_free` — Deallocate storage for an evbuffer.
- `net\event\evbuffer_freeze` — Prevent calls that modify an evbuffer from succeeding.
- `net\event\evbuffer_get_contiguous_space`
- `net\event\evbuffer_get_length`
- `net\event\evbuffer_lock` — Acquire the lock on an evbuffer.
- `net\event\evbuffer_new` — Allocate storage for a new evbuffer.
- `net\event\evbuffer_peek` — Function to peek at data inside an evbuffer without removing it or copying it out.
- `net\event\evbuffer_prepend` — Prepends data to the beginning of the evbuffer
- `net\event\evbuffer_prepend_buffer` — Prepends all data from the src evbuffer to the beginning of the dst evbuffer.
- `net\event\evbuffer_ptr_set` — Sets the search pointer in the buffer to position.
- `net\event\evbuffer_pullup` — Makes the data at the beginning of an evbuffer contiguous.
- `net\event\evbuffer_read` — Read from a file descriptor and store the result in an evbuffer.
- `net\event\evbuffer_readline`
- `net\event\evbuffer_readln` — Read a single line from an evbuffer.
- `net\event\evbuffer_remove` — Read data from an evbuffer and drain the bytes read.
- `net\event\evbuffer_remove_buffer` — Read data from an evbuffer into another evbuffer, draining the bytes from the source buffer.
- `net\event\evbuffer_remove_cb` — Remove a callback from an evbuffer, given the function and argument used to add it.
- `net\event\evbuffer_remove_cb_entry` — Remove a callback from an evbuffer, given a handle returned from evbuffer_add_cb.
- `net\event\evbuffer_reserve_space` — Reserves space in the last chain or chains of an evbuffer.
- `net\event\evbuffer_search` — Search for a string within an evbuffer.
- `net\event\evbuffer_search_eol` — Search for an end-of-line string within an evbuffer.
- `net\event\evbuffer_search_range` — Search for a string within part of an evbuffer.
- `net\event\evbuffer_set_flags` — Change the flags that are set for an evbuffer by adding more.
- `net\event\evbuffer_setcb`
- `net\event\evbuffer_unfreeze` — Re-enable calls that modify an evbuffer.
- `net\event\evbuffer_unlock` — Release the lock on an evbuffer.
- `net\event\evbuffer_write` — Write the contents of an evbuffer to a file descriptor.
- `net\event\evbuffer_write_atmost` — Write some of the contents of an evbuffer to a file descriptor.
- `net\event\evtag_marshal_buffer`

<a id="example-capi_72cf4e02aeee7df6"></a>
#### Example: `net\event\evbuffer_get_length`

Count three bytes queued in an evbuffer without opening a network connection.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_network_extra_libevent\capi_72cf4e02aeee7df6(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_buf` | A live evbuffer created by evbuffer_new, then populated by a successful evbuffer_add with the three bytes LMX. |

Conditions of this example:

- The fixture checks allocation and evbuffer_add before admitting the request; no event loop is running on this buffer.
- The fixture owns the evbuffer and releases it with evbuffer_free after the accessor returns; the call borrows it.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx#L62)


[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
