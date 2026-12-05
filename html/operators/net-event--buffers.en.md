# Buffers and stream I/O

Buffers and stream I/O — the Libevent library.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Group: `net\event`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | [Catalog](../../docs/core_catalog/catalog/network_extra_libevent.lmx) |

<a id="purpose-buffers"></a>
## Buffers and stream I/O

- [`net\event\bufferevent_add_to_rate_limit_group`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L125)
- [`net\event\bufferevent_base_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L126) — Assign a bufferevent to a specific event_base.
- [`net\event\bufferevent_decref`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L128) — Public interface to manually decrement the reference count of a bufferevent
- [`net\event\bufferevent_decrement_read_limit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L129)
- [`net\event\bufferevent_decrement_write_limit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L130)
- [`net\event\bufferevent_disable`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L131)
- [`net\event\bufferevent_enable`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L132)
- [`net\event\bufferevent_filter_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L135) — Allocate a new filtering bufferevent on top of an existing bufferevent.
- [`net\event\bufferevent_flush`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L136) — Triggers the bufferevent to produce more data if possible.
- [`net\event\bufferevent_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L137) — Deallocate the storage associated with a bufferevent structure.
- [`net\event\bufferevent_get_base`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L138)
- [`net\event\bufferevent_get_enabled`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L139)
- [`net\event\bufferevent_get_input`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L140)
- [`net\event\bufferevent_get_max_single_read`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L141) — Get the current size limit for single read operation.
- [`net\event\bufferevent_get_max_single_write`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L142) — Get the current size limit for single write operation.
- [`net\event\bufferevent_get_max_to_read`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L143)
- [`net\event\bufferevent_get_max_to_write`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L144)
- [`net\event\bufferevent_get_openssl_error`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L145)
- [`net\event\bufferevent_get_output`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L146)
- [`net\event\bufferevent_get_priority`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L147)
- [`net\event\bufferevent_get_read_limit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L148) — Return the current read or write bucket size for a bufferevent.
- [`net\event\bufferevent_get_token_bucket_cfg`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L149)
- [`net\event\bufferevent_get_underlying`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L150)
- [`net\event\bufferevent_get_write_limit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L151)
- [`net\event\bufferevent_getcb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L152) — Retrieves the callbacks for a bufferevent.
- [`net\event\bufferevent_getfd`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L153)
- [`net\event\bufferevent_getwatermark`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L154) — Retrieves the watermarks for read or write events.
- [`net\event\bufferevent_incref`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L155) — Public interface to manually increase the reference count of a bufferevent this is useful in situations where a user may reference the bufferevent somewhere else (unknown to libevent)
- [`net\event\bufferevent_lock`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L156) — Acquire the lock on a bufferevent.
- [`net\event\bufferevent_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L157)
- [`net\event\bufferevent_openssl_filter_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L158) — Create a new SSL bufferevent to send its data over another bufferevent.
- [`net\event\bufferevent_openssl_get_allow_dirty_shutdown`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L159) — Control how to report dirty SSL shutdowns.
- [`net\event\bufferevent_openssl_get_ssl`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L160)
- [`net\event\bufferevent_openssl_set_allow_dirty_shutdown`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L161)
- [`net\event\bufferevent_openssl_socket_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L162) — Create a new SSL bufferevent to send its data over an SSL * on a socket.
- [`net\event\bufferevent_pair_get_partner`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L163) — Given one bufferevent returned by bufferevent_pair_new(), returns the other one if it still exists.
- [`net\event\bufferevent_pair_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L164) — Allocate a pair of linked bufferevents.
- [`net\event\bufferevent_priority_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L165) — Assign a priority to a bufferevent.
- [`net\event\bufferevent_rate_limit_group_decrement_read`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L166)
- [`net\event\bufferevent_rate_limit_group_decrement_write`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L167)
- [`net\event\bufferevent_rate_limit_group_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L168) — Free a rate-limiting group.
- [`net\event\bufferevent_rate_limit_group_get_read_limit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L169) — Return the read or write bucket size for a bufferevent rate limit group.
- [`net\event\bufferevent_rate_limit_group_get_totals`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L170) — Inspect the total bytes read/written on a group.
- [`net\event\bufferevent_rate_limit_group_get_write_limit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L171)
- [`net\event\bufferevent_rate_limit_group_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L172) — Create a new rate-limit group for bufferevents.
- [`net\event\bufferevent_rate_limit_group_reset_totals`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L173) — Reset the total bytes read/written on a group.
- [`net\event\bufferevent_rate_limit_group_set_cfg`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L174) — Change the rate-limiting settings for a given rate-limiting group.
- [`net\event\bufferevent_rate_limit_group_set_min_share`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L175) — Change the smallest quantum we're willing to allocate to any single bufferevent in a group for reading or writing at a time.
- [`net\event\bufferevent_read`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L176) — Read data from a bufferevent buffer.
- [`net\event\bufferevent_read_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L177) — Read data from a bufferevent buffer into an evbuffer.
- [`net\event\bufferevent_remove_from_rate_limit_group`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L178) — Remove 'bev' from its current rate-limit group (if any).
- [`net\event\bufferevent_set_max_single_read`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L179) — Set the size limit for single read operation.
- [`net\event\bufferevent_set_max_single_write`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L180) — Set the size limit for single write operation.
- [`net\event\bufferevent_set_rate_limit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L181) — Set the rate-limit of a the bufferevent 'bev' to the one specified in 'cfg'.
- [`net\event\bufferevent_set_timeouts`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L182) — Set the read and write timeout for a bufferevent.
- [`net\event\bufferevent_setcb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L183) — Changes the callbacks for a bufferevent.
- [`net\event\bufferevent_setfd`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L184) — Changes the file descriptor on which the bufferevent operates.
- [`net\event\bufferevent_settimeout`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L185) — Set the read and write timeout for a buffered event.
- [`net\event\bufferevent_setwatermark`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L186) — Sets the watermarks for read and write events.
- [`net\event\bufferevent_socket_connect`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L187) — Launch a connect() attempt with a socket-based bufferevent.
- [`net\event\bufferevent_socket_connect_hostname`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L188) — Resolve the hostname 'hostname' and connect to it as with bufferevent_socket_connect().
- [`net\event\bufferevent_socket_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L190)
- [`net\event\bufferevent_ssl_renegotiate`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L191) — Tells a bufferevent to begin SSL renegotiation.
- [`net\event\bufferevent_trigger`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L192) — Triggers bufferevent data callbacks.
- [`net\event\bufferevent_trigger_event`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L193) — Triggers the bufferevent event callback.
- [`net\event\bufferevent_unlock`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L194) — Release the lock on a bufferevent.
- [`net\event\bufferevent_write`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L195) — Write data to a bufferevent buffer.
- [`net\event\bufferevent_write_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L196) — Write data from an evbuffer to a bufferevent buffer.
- [`net\event\ev_token_bucket_cfg_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L203) — Free all storage held in 'cfg'.
- [`net\event\ev_token_bucket_cfg_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L204) — Initialize and return a new object to configure the rate-limiting behavior of bufferevents.
- [`net\event\evbuffer_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L205) — Append data to the end of an evbuffer.
- [`net\event\evbuffer_add_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L206) — Move all data from one evbuffer into another evbuffer.
- [`net\event\evbuffer_add_buffer_reference`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L207) — Copy data from one evbuffer into another evbuffer.
- [`net\event\evbuffer_add_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L208) — Add a new callback to an evbuffer.
- [`net\event\evbuffer_add_file`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L209) — Copy data from a file into the evbuffer for writing to a socket.
- [`net\event\evbuffer_add_file_segment`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L210) — Insert some or all of an evbuffer_file_segment at the end of an evbuffer
- [`net\event\evbuffer_add_iovec`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L211) — Append data from 1 or more iovec's to an evbuffer
- [`net\event\evbuffer_add_printf`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L212) — Append a formatted string to the end of an evbuffer.
- [`net\event\evbuffer_add_reference`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L213) — Reference memory into an evbuffer without copying.
- [`net\event\evbuffer_add_vprintf`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L214) — Append a va_list formatted string to the end of an evbuffer.
- [`net\event\evbuffer_cb_clear_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L216) — Change the flags that are set for a callback on a buffer by removing some
- [`net\event\evbuffer_cb_set_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L218) — Change the flags that are set for a callback on a buffer by adding more.
- [`net\event\evbuffer_clear_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L221) — Change the flags that are set for an evbuffer by removing some.
- [`net\event\evbuffer_commit_space`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L222) — Commits previously reserved space.
- [`net\event\evbuffer_copyout`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L223) — Read data from an evbuffer, and leave the buffer unchanged.
- [`net\event\evbuffer_copyout_from`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L224) — Read data from the middle of an evbuffer, and leave the buffer unchanged.
- [`net\event\evbuffer_defer_callbacks`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L225) — Force all the callbacks on an evbuffer to be run, not immediately after the evbuffer is altered, but instead from inside the event loop.
- [`net\event\evbuffer_drain`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L226) — Remove a specified number of bytes data from the beginning of an evbuffer.
- [`net\event\evbuffer_enable_locking`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L227) — Enable locking on an evbuffer so that it can safely be used by multiple threads at the same time.
- [`net\event\evbuffer_expand`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L228) — Expands the available space in an evbuffer.
- [`net\event\evbuffer_file_segment_add_cleanup_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L229) — Add cleanup callback and argument for the callback to an evbuffer_file_segment.
- [`net\event\evbuffer_file_segment_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L231)
- [`net\event\evbuffer_file_segment_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L232) — Create and return a new evbuffer_file_segment for reading data from a file and sending it out via an evbuffer.
- [`net\event\evbuffer_find`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L233) — Find a string within an evbuffer.
- [`net\event\evbuffer_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L234) — Deallocate storage for an evbuffer.
- [`net\event\evbuffer_freeze`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L235) — Prevent calls that modify an evbuffer from succeeding.
- [`net\event\evbuffer_get_contiguous_space`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L236)
- [`net\event\evbuffer_get_length`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L237)
- [`net\event\evbuffer_lock`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L238) — Acquire the lock on an evbuffer.
- [`net\event\evbuffer_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L239) — Allocate storage for a new evbuffer.
- [`net\event\evbuffer_peek`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L240) — Function to peek at data inside an evbuffer without removing it or copying it out.
- [`net\event\evbuffer_prepend`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L241) — Prepends data to the beginning of the evbuffer
- [`net\event\evbuffer_prepend_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L242) — Prepends all data from the src evbuffer to the beginning of the dst evbuffer.
- [`net\event\evbuffer_ptr_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L243) — Sets the search pointer in the buffer to position.
- [`net\event\evbuffer_pullup`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L244) — Makes the data at the beginning of an evbuffer contiguous.
- [`net\event\evbuffer_read`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L245) — Read from a file descriptor and store the result in an evbuffer.
- [`net\event\evbuffer_readline`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L246)
- [`net\event\evbuffer_readln`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L247) — Read a single line from an evbuffer.
- [`net\event\evbuffer_remove`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L249) — Read data from an evbuffer and drain the bytes read.
- [`net\event\evbuffer_remove_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L250) — Read data from an evbuffer into another evbuffer, draining the bytes from the source buffer.
- [`net\event\evbuffer_remove_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L251) — Remove a callback from an evbuffer, given the function and argument used to add it.
- [`net\event\evbuffer_remove_cb_entry`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L252) — Remove a callback from an evbuffer, given a handle returned from evbuffer_add_cb.
- [`net\event\evbuffer_reserve_space`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L253) — Reserves space in the last chain or chains of an evbuffer.
- [`net\event\evbuffer_search`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L254) — Search for a string within an evbuffer.
- [`net\event\evbuffer_search_eol`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L255) — Search for an end-of-line string within an evbuffer.
- [`net\event\evbuffer_search_range`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L256) — Search for a string within part of an evbuffer.
- [`net\event\evbuffer_set_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L257) — Change the flags that are set for an evbuffer by adding more.
- [`net\event\evbuffer_setcb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L258)
- [`net\event\evbuffer_unfreeze`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L259) — Re-enable calls that modify an evbuffer.
- [`net\event\evbuffer_unlock`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L260) — Release the lock on an evbuffer.
- [`net\event\evbuffer_write`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L261) — Write the contents of an evbuffer to a file descriptor.
- [`net\event\evbuffer_write_atmost`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L262) — Write some of the contents of an evbuffer to a file descriptor.
- [`net\event\evtag_marshal_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L566)

<a id="example-capi_72cf4e02aeee7df6"></a>
### Example: `net\event\evbuffer_get_length`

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

[Example and result check](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx)

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
