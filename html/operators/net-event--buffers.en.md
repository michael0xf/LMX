# Buffers and stream I/O

Buffers and stream I/O — the Libevent library.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\event`.

An evbuffer stores a byte sequence, while a bufferevent connects input and output buffers to communication events. Consume input from its buffer and queue output in its buffer; watermarks and rate limits control pending work.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Portable event dispatch and buffered I/O. |

<a id="purpose-buffers"></a>
## Buffers and stream I/O

### Watermarks and rate limits

A watermark controls when notification occurs; a rate limit controls transfer volume over time.

| Arguments | Purpose and use |
| --- | --- |
| `bev`, `bufev`, `g`, `grp`, `base`, `cfg` | Bev/bufev is the connection; g/grp is a shared rate-limit group. Base services the group; cfg configures its token bucket; set_cfg/set_rate_limit reads that configuration. |
| `events`, `lowmark`, `highmark` | Events selects reading/writing. Setwatermark reads byte thresholds; getwatermark returns them through lowmark/highmark. |
| `read_rate`, `write_rate`, `read_burst`, `write_burst`, `tick_len`, `share`, `decr` | Rate gives bytes per tick_len; burst gives bucket capacity in bytes. Share is the group’s minimum byte share. Decr subtracts bytes from the available limit; a negative value increases it. |
| `total_read_out`, `total_written_out` | Output totals of bytes read and written by the group. |

- [`net\event\bufferevent_add_to_rate_limit_group`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4103)
- [`net\event\bufferevent_decrement_read_limit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4141)
- [`net\event\bufferevent_decrement_write_limit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4154)
- [`net\event\bufferevent_get_read_limit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4356) — Return the current read or write bucket size for a bufferevent.
- [`net\event\bufferevent_get_token_bucket_cfg`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4368)
- [`net\event\bufferevent_get_write_limit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4392)
- [`net\event\bufferevent_getwatermark`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4432) — Retrieves the watermarks for read or write events.
- [`net\event\bufferevent_rate_limit_group_decrement_read`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4595)
- [`net\event\bufferevent_rate_limit_group_decrement_write`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4608)
- [`net\event\bufferevent_rate_limit_group_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4621) — Free a rate-limiting group.
- [`net\event\bufferevent_rate_limit_group_get_read_limit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4633) — Return the read or write bucket size for a bufferevent rate limit group.
- [`net\event\bufferevent_rate_limit_group_get_totals`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4645) — Inspect the total bytes read/written on a group.
- [`net\event\bufferevent_rate_limit_group_get_write_limit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4659)
- [`net\event\bufferevent_rate_limit_group_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4671) — Create a new rate-limit group for bufferevents.
- [`net\event\bufferevent_rate_limit_group_reset_totals`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4684) — Reset the total bytes read/written on a group.
- [`net\event\bufferevent_rate_limit_group_set_cfg`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4696) — Change the rate-limiting settings for a given rate-limiting group.
- [`net\event\bufferevent_rate_limit_group_set_min_share`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4709) — Change the smallest quantum we're willing to allocate to any single bufferevent in a group for reading or writing at a time.
- [`net\event\bufferevent_remove_from_rate_limit_group`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4749) — Remove 'bev' from its current rate-limit group (if any).
- [`net\event\bufferevent_set_rate_limit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4787) — Set the rate-limit of a the bufferevent 'bev' to the one specified in 'cfg'.
- [`net\event\bufferevent_setwatermark`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4857) — Sets the watermarks for read and write events.
- [`net\event\ev_token_bucket_cfg_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5007) — Free all storage held in 'cfg'.
- [`net\event\ev_token_bucket_cfg_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5019) — Initialize and return a new object to configure the rate-limiting behavior of bufferevents.

### Buffered communication

Input and output buffers are serviced through readiness events and callbacks.

| Arguments | Purpose and use |
| --- | --- |
| `bufev`, `bev`, `base`, `fd`, `underlying`, `options`, `pair` | Bufev/bev is the buffered connection; base/fd is its loop/socket. Underlying is a filter’s underlying connection; options selects behavior. Pair receives two connected bufferevents. |
| `readcb`, `writecb`, `eventcb`, `errorcb`, `cbarg`, `readcb_ptr`, `writecb_ptr`, `eventcb_ptr`, `cbarg_ptr` | Setcb/new installs read, write, and event callbacks with cbarg. Getcb returns callbacks and their argument through the corresponding *_ptr outputs. |
| `input_filter`, `output_filter`, `free_context`, `ctx` | Filters transform incoming and outgoing streams; ctx is passed to them, and free_context releases it. |
| `data`, `size`, `buf` | Write reads size bytes from data; read writes at most size bytes into data. Write_buffer moves buf data into the output queue; read_buffer moves received data into buf. Set_max_single_* limits one operation to size bytes. |
| `event`, `iotype`, `mode`, `what`, `pri`, `timeout_read`, `timeout_write` | Event/iotype selects EV_READ/EV_WRITE; mode controls flush, what selects trigger_event, and pri is the priority. Set_timeouts takes timeval; settimeout takes integer seconds. |
| `sa`, `socklen`, `evdns_base`, `family`, `hostname`, `port` | Connect reads address sa of socklen bytes. Connect_hostname uses resolver evdns_base and family for hostname/port. |
| `ssl`, `state`, `allow_dirty_shutdown` | Ssl is the TLS object; state selects connecting/accepting/open. Allow_dirty_shutdown determines whether EOF without TLS close_notify counts as normal shutdown. |

- [`net\event\bufferevent_base_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4116) — Assign a bufferevent to a specific event_base.
- [`net\event\bufferevent_decref`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4129) — Public interface to manually decrement the reference count of a bufferevent
- [`net\event\bufferevent_disable`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4167)
- [`net\event\bufferevent_enable`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4180)
- [`net\event\bufferevent_filter_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4193) — Allocate a new filtering bufferevent on top of an existing bufferevent.
- [`net\event\bufferevent_flush`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4210) — Triggers the bufferevent to produce more data if possible.
- [`net\event\bufferevent_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4224) — Deallocate the storage associated with a bufferevent structure.
- [`net\event\bufferevent_get_base`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4236)
- [`net\event\bufferevent_get_enabled`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4248)
- [`net\event\bufferevent_get_input`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4260)
- [`net\event\bufferevent_get_max_single_read`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4272) — Get the current size limit for single read operation.
- [`net\event\bufferevent_get_max_single_write`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4284) — Get the current size limit for single write operation.
- [`net\event\bufferevent_get_max_to_read`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4296)
- [`net\event\bufferevent_get_max_to_write`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4308)
- [`net\event\bufferevent_get_openssl_error`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4320)
- [`net\event\bufferevent_get_output`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4332)
- [`net\event\bufferevent_get_priority`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4344)
- [`net\event\bufferevent_get_underlying`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4380)
- [`net\event\bufferevent_getcb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4404) — Retrieves the callbacks for a bufferevent.
- [`net\event\bufferevent_getfd`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4420)
- [`net\event\bufferevent_incref`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4447) — Public interface to manually increase the reference count of a bufferevent this is useful in situations where a user may reference the bufferevent somewhere else (unknown to libevent)
- [`net\event\bufferevent_lock`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4459) — Acquire the lock on a bufferevent.
- [`net\event\bufferevent_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4471)
- [`net\event\bufferevent_openssl_filter_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4487) — Create a new SSL bufferevent to send its data over another bufferevent.
- [`net\event\bufferevent_openssl_get_allow_dirty_shutdown`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4503) — Control how to report dirty SSL shutdowns.
- [`net\event\bufferevent_openssl_get_ssl`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4515)
- [`net\event\bufferevent_openssl_set_allow_dirty_shutdown`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4527)
- [`net\event\bufferevent_openssl_socket_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4540) — Create a new SSL bufferevent to send its data over an SSL * on a socket.
- [`net\event\bufferevent_pair_get_partner`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4556) — Given one bufferevent returned by bufferevent_pair_new(), returns the other one if it still exists.
- [`net\event\bufferevent_pair_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4568) — Allocate a pair of linked bufferevents.
- [`net\event\bufferevent_priority_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4582) — Assign a priority to a bufferevent.
- [`net\event\bufferevent_read`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4722) — Read data from a bufferevent buffer.
- [`net\event\bufferevent_read_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4736) — Read data from a bufferevent buffer into an evbuffer.
- [`net\event\bufferevent_set_max_single_read`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4761) — Set the size limit for single read operation.
- [`net\event\bufferevent_set_max_single_write`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4774) — Set the size limit for single write operation.
- [`net\event\bufferevent_set_timeouts`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4800) — Set the read and write timeout for a bufferevent.
- [`net\event\bufferevent_setcb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4814) — Changes the callbacks for a bufferevent.
- [`net\event\bufferevent_setfd`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4830) — Changes the file descriptor on which the bufferevent operates.
- [`net\event\bufferevent_settimeout`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4843) — Set the read and write timeout for a buffered event.
- [`net\event\bufferevent_socket_connect`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4872) — Launch a connect() attempt with a socket-based bufferevent.
- [`net\event\bufferevent_socket_connect_hostname`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4886) — Resolve the hostname 'hostname' and connect to it as with bufferevent_socket_connect().
- [`net\event\bufferevent_socket_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4914)
- [`net\event\bufferevent_ssl_renegotiate`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4928) — Tells a bufferevent to begin SSL renegotiation.
- [`net\event\bufferevent_trigger`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4940) — Triggers bufferevent data callbacks.
- [`net\event\bufferevent_trigger_event`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4954) — Triggers the bufferevent event callback.
- [`net\event\bufferevent_unlock`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4968) — Release the lock on a bufferevent.
- [`net\event\bufferevent_write`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4980) — Write data to a bufferevent buffer.
- [`net\event\bufferevent_write_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4994) — Write data from an evbuffer to a bufferevent buffer.

### Byte buffers

Data is appended and consumed from the front; some operations use accessible regions without an intermediate copy.

| Arguments | Purpose and use |
| --- | --- |
| `buf`, `buffer`, `outbuf`, `inbuf`, `dst`, `src`, `evbuf` | The destination buffer receives added bytes. Add_buffer/prepend_buffer/remove_buffer moves source data; add_buffer_reference retains a reference to inbuf data. |
| `data`, `data_out`, `datlen`, `len`, `size`, `what` | Add/prepend reads data; remove writes data and consumes it, while copyout writes data_out without consuming. What is a search pattern. Lengths/sizes are byte counts; pullup makes the first size bytes contiguous. |
| `vec`, `vec_out`, `n_vec`, `n_vecs`, `start_at` | Reserve_space returns writable spans in vec with n_vec-entry capacity. After filling them, commit_space reads n_vecs entries with actual iov_len values. Peek returns readable spans in vec_out; add_iovec reads its input vec. |
| `fd`, `seg`, `offset`, `length`, `howmuch` | Read appends data from fd; write sends to fd; howmuch bounds the byte count. File/segment adds span offset/length; add_file takes ownership of fd and closes it after use. |
| `cb`, `cbarg`, `cleanupfn`, `cleanupfn_arg`, `ent`, `arg`, `base`, `flags`, `lock` | Cb with cbarg tracks buffer changes; ent selects a registered callback. Reference retains external data until cleanupfn with cleanupfn_arg. Segment cleanup receives arg. Base defers callbacks; flags/lock selects behavior and synchronization. |
| `pos`, `ptr`, `position`, `how`, `start`, `end`, `at_front` | Pos/start/end bounds search or copying. Ptr_set adjusts ptr by position bytes according to how. At_front selects the front or back for freeze/unfreeze. |
| `n_read_out`, `eol_len_out`, `eol_style`, `fmt`, `varargs`, `ap`, `tag` | Readln returns line length through n_read_out; search_eol returns terminator length through eol_len_out. Eol_style selects line endings. Fmt and its arguments specify text; tag labels the serialized data buffer. |

- [`net\event\evbuffer_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5035) — Append data to the end of an evbuffer.
- [`net\event\evbuffer_add_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5049) — Move all data from one evbuffer into another evbuffer.
- [`net\event\evbuffer_add_buffer_reference`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5062) — Copy data from one evbuffer into another evbuffer.
- [`net\event\evbuffer_add_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5075) — Add a new callback to an evbuffer.
- [`net\event\evbuffer_add_file`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5089) — Copy data from a file into the evbuffer for writing to a socket.
- [`net\event\evbuffer_add_file_segment`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5104) — Insert some or all of an evbuffer_file_segment at the end of an evbuffer
- [`net\event\evbuffer_add_iovec`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5119) — Append data from 1 or more iovec's to an evbuffer
- [`net\event\evbuffer_add_printf`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5133) — Append a formatted string to the end of an evbuffer.
- [`net\event\evbuffer_add_reference`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5147) — Reference memory into an evbuffer without copying.
- [`net\event\evbuffer_add_vprintf`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5163) — Append a va_list formatted string to the end of an evbuffer.
- [`net\event\evbuffer_cb_clear_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5177) — Change the flags that are set for a callback on a buffer by removing some
- [`net\event\evbuffer_cb_set_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5191) — Change the flags that are set for a callback on a buffer by adding more.
- [`net\event\evbuffer_clear_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5205) — Change the flags that are set for an evbuffer by removing some.
- [`net\event\evbuffer_commit_space`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5218) — Commits previously reserved space.
- [`net\event\evbuffer_copyout`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5232) — Read data from an evbuffer, and leave the buffer unchanged.
- [`net\event\evbuffer_copyout_from`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5246) — Read data from the middle of an evbuffer, and leave the buffer unchanged.
- [`net\event\evbuffer_defer_callbacks`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5261) — Force all the callbacks on an evbuffer to be run, not immediately after the evbuffer is altered, but instead from inside the event loop.
- [`net\event\evbuffer_drain`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5274) — Remove a specified number of bytes data from the beginning of an evbuffer.
- [`net\event\evbuffer_enable_locking`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5287) — Enable locking on an evbuffer so that it can safely be used by multiple threads at the same time.
- [`net\event\evbuffer_expand`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5300) — Expands the available space in an evbuffer.
- [`net\event\evbuffer_file_segment_add_cleanup_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5313) — Add cleanup callback and argument for the callback to an evbuffer_file_segment.
- [`net\event\evbuffer_file_segment_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5327)
- [`net\event\evbuffer_file_segment_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5339) — Create and return a new evbuffer_file_segment for reading data from a file and sending it out via an evbuffer.
- [`net\event\evbuffer_find`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5354) — Find a string within an evbuffer.
- [`net\event\evbuffer_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5368) — Deallocate storage for an evbuffer.
- [`net\event\evbuffer_freeze`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5380) — Prevent calls that modify an evbuffer from succeeding.
- [`net\event\evbuffer_get_contiguous_space`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5393)
- [`net\event\evbuffer_get_length`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5405)
- [`net\event\evbuffer_lock`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5417) — Acquire the lock on an evbuffer.
- [`net\event\evbuffer_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5429) — Allocate storage for a new evbuffer.
- [`net\event\evbuffer_peek`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5440) — Function to peek at data inside an evbuffer without removing it or copying it out.
- [`net\event\evbuffer_prepend`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5456) — Prepends data to the beginning of the evbuffer
- [`net\event\evbuffer_prepend_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5470) — Prepends all data from the src evbuffer to the beginning of the dst evbuffer.
- [`net\event\evbuffer_ptr_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5483) — Sets the search pointer in the buffer to position.
- [`net\event\evbuffer_pullup`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5498) — Makes the data at the beginning of an evbuffer contiguous.
- [`net\event\evbuffer_read`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5511) — Read from a file descriptor and store the result in an evbuffer.
- [`net\event\evbuffer_readline`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5525)
- [`net\event\evbuffer_readln`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5537) — Read a single line from an evbuffer.
- [`net\event\evbuffer_remove`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5551) — Read data from an evbuffer and drain the bytes read.
- [`net\event\evbuffer_remove_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5565) — Read data from an evbuffer into another evbuffer, draining the bytes from the source buffer.
- [`net\event\evbuffer_remove_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5579) — Remove a callback from an evbuffer, given the function and argument used to add it.
- [`net\event\evbuffer_remove_cb_entry`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5593) — Remove a callback from an evbuffer, given a handle returned from evbuffer_add_cb.
- [`net\event\evbuffer_reserve_space`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5606) — Reserves space in the last chain or chains of an evbuffer.
- [`net\event\evbuffer_search`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5621) — Search for a string within an evbuffer.
- [`net\event\evbuffer_search_eol`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5636) — Search for an end-of-line string within an evbuffer.
- [`net\event\evbuffer_search_range`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5651) — Search for a string within part of an evbuffer.
- [`net\event\evbuffer_set_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5667) — Change the flags that are set for an evbuffer by adding more.
- [`net\event\evbuffer_setcb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5680)
- [`net\event\evbuffer_unfreeze`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5694) — Re-enable calls that modify an evbuffer.
- [`net\event\evbuffer_unlock`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5707) — Release the lock on an evbuffer.
- [`net\event\evbuffer_write`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5719) — Write the contents of an evbuffer to a file descriptor.
- [`net\event\evbuffer_write_atmost`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5732) — Write some of the contents of an evbuffer to a file descriptor.
- [`net\event\evtag_marshal_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9243)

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
