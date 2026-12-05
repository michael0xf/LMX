# Data transfers and requests

Data transfers and requests — the Apache APR-util, libcurl and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Group: `net`.

A transfer begins with a URL, data callbacks and request options. The easy interface performs one transfer; multi services several transfers. On completion, read the result code and connection information, then release the transfer objects.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libcurl | [Help](../../docs/core_catalog/bindings/base_curl.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_curl.lm3) | URL transfers, protocol helpers and easy/multi handles. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |

<a id="purpose-http-transfer"></a>
## Data transfers and requests

### Reading typed results

A getinfo form specifies the exact result type of a transfer-information query.

- `net\Wcurl_easy_getinfo_err_curl_certinfo`
- `net\Wcurl_easy_getinfo_err_curl_off_t`
- `net\Wcurl_easy_getinfo_err_curl_slist`
- `net\Wcurl_easy_getinfo_err_curl_socket`
- `net\Wcurl_easy_getinfo_err_curl_tlssessioninfo`
- `net\Wcurl_easy_getinfo_err_double`
- `net\Wcurl_easy_getinfo_err_long`
- `net\Wcurl_easy_getinfo_err_string`

### Setting typed options

A setopt form specifies the type of the supplied value or callback.

- `net\Wcurl_easy_setopt_err_CURLSH`
- `net\Wcurl_easy_setopt_err_FILE`
- `net\Wcurl_easy_setopt_err_cb_data`
- `net\Wcurl_easy_setopt_err_chunk_bgn_cb`
- `net\Wcurl_easy_setopt_err_chunk_end_cb`
- `net\Wcurl_easy_setopt_err_close_socket_cb`
- `net\Wcurl_easy_setopt_err_conv_cb`
- `net\Wcurl_easy_setopt_err_curl`
- `net\Wcurl_easy_setopt_err_curl_httpost`
- `net\Wcurl_easy_setopt_err_curl_mimepost`
- `net\Wcurl_easy_setopt_err_curl_off_t`
- `net\Wcurl_easy_setopt_err_curl_slist`
- `net\Wcurl_easy_setopt_err_curlu`
- `net\Wcurl_easy_setopt_err_debug_cb`
- `net\Wcurl_easy_setopt_err_error_buffer`
- `net\Wcurl_easy_setopt_err_fnmatch_cb`
- `net\Wcurl_easy_setopt_err_hstsread_cb`
- `net\Wcurl_easy_setopt_err_hstswrite_cb`
- `net\Wcurl_easy_setopt_err_interleave_cb`
- `net\Wcurl_easy_setopt_err_ioctl_cb`
- `net\Wcurl_easy_setopt_err_long`
- `net\Wcurl_easy_setopt_err_opensocket_cb`
- `net\Wcurl_easy_setopt_err_postfields`
- `net\Wcurl_easy_setopt_err_prereq_cb`
- `net\Wcurl_easy_setopt_err_progress_cb`
- `net\Wcurl_easy_setopt_err_read_cb`
- `net\Wcurl_easy_setopt_err_resolver_start_callback`
- `net\Wcurl_easy_setopt_err_seek_cb`
- `net\Wcurl_easy_setopt_err_sockopt_cb`
- `net\Wcurl_easy_setopt_err_ssh_hostkey_cb`
- `net\Wcurl_easy_setopt_err_ssh_key_cb`
- `net\Wcurl_easy_setopt_err_ssl_ctx_cb`
- `net\Wcurl_easy_setopt_err_string`
- `net\Wcurl_easy_setopt_err_trailer_cb`
- `net\Wcurl_easy_setopt_err_write_callback`
- `net\Wcurl_easy_setopt_err_xferinfo_cb`
- `net\Wcurl_multi_setopt_err_cb_data`
- `net\Wcurl_multi_setopt_err_charpp`
- `net\Wcurl_multi_setopt_err_curl_off_t`
- `net\Wcurl_multi_setopt_err_long`
- `net\Wcurl_multi_setopt_err_notifycb`
- `net\Wcurl_multi_setopt_err_pushcb`
- `net\Wcurl_multi_setopt_err_socketcb`
- `net\Wcurl_multi_setopt_err_timercb`

### Characters, strings and conversions

Supporting functions compare and convert textual values.

- `net\apr_uri_parse` — Parse a given URI, fill in all supplied fields of a apr_uri_t structure.
- `net\apr_uri_parse_hostinfo` — Special case for CONNECT parsing: it comes with the hostinfo part only
- `net\apr_uri_port_of_scheme`
- `net\apr_uri_unparse` — Unparse a apr_uri_t structure to an URI string.
- `net\curl_getdate`
- `net\curl_getenv`
- `net\curl_maprintf`
- `net\curl_mfprintf`
- `net\curl_mprintf`
- `net\curl_msnprintf`
- `net\curl_msprintf`
- `net\curl_mvaprintf`
- `net\curl_mvfprintf`
- `net\curl_mvprintf`
- `net\curl_mvsnprintf`
- `net\curl_mvsprintf`
- `net\curl_strequal`
- `net\curl_strnequal`
- `net\fread`
- `net\fwrite`
- `net\strcasecmp`
- `net\strncasecmp`

<a id="example-capi_24a6fc47304e058f"></a>
#### Example: `net\curl_strequal`

Compare two ASCII protocol names without case sensitivity.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_curl\capi_24a6fc47304e058f(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `s1` | `"HTTP"` — A zero-terminated ASCII string. |
| `s2` | `"http"` — The same letters with different case. |

Conditions of this example:

- Use the pinned compatibility symbol curl_strequal. No network transfer is performed.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/base_curl.help.lmx#L53) · [LMX test](../../docs/core_catalog/bindings/base_curl.help.lmx#L70)


### Single transfer: easy

Create an easy object, set options, perform the transfer and query its result.

- `net\curl_easy_cleanup`
- `net\curl_easy_duphandle`
- `net\curl_easy_getinfo`
- `net\curl_easy_init`
- `net\curl_easy_option_by_id`
- `net\curl_easy_option_by_name`
- `net\curl_easy_option_next`
- `net\curl_easy_pause`
- `net\curl_easy_recv`
- `net\curl_easy_reset`
- `net\curl_easy_send`
- `net\curl_easy_setopt`
- `net\curl_easy_ssls_export`
- `net\curl_easy_ssls_import`
- `net\curl_easy_strerror`
- `net\curl_easy_upkeep`

### URLs and headers

URL parsing and encoding are separate from constructing and reading request headers.

- `net\curl_easy_escape`
- `net\curl_easy_header`
- `net\curl_easy_nextheader`
- `net\curl_easy_unescape`
- `net\curl_escape`
- `net\curl_pushheader_byname`
- `net\curl_pushheader_bynum`
- `net\curl_slist_append`
- `net\curl_slist_free_all`
- `net\curl_unescape`
- `net\curl_url` — curl_url() creates a new CURLU handle and returns a pointer to it.
- `net\curl_url_cleanup` — curl_url_cleanup() frees the CURLU handle and related resources used for the URL parsing.
- `net\curl_url_dup` — curl_url_dup() duplicates a CURLU handle and returns a new copy.
- `net\curl_url_get` — curl_url_get() extracts a specific part of the URL from a CURLU handle.
- `net\curl_url_set` — curl_url_set() sets a specific part of the URL in a CURLU handle.
- `net\curl_url_strerror` — curl_url_strerror() turns a CURLUcode value into the equivalent human readable error string.
- `net\pbuf_add_header`
- `net\pbuf_add_header_force`
- `net\pbuf_free_header`
- `net\pbuf_header`
- `net\pbuf_header_force`
- `net\pbuf_remove_header`

### Request bodies and multipart

Multipart parts specify data, field names and associated request-body headers.

- `net\curl_easy_perform`
- `net\curl_formadd`
- `net\curl_formfree`
- `net\curl_formget`
- `net\curl_mime_addpart`
- `net\curl_mime_data`
- `net\curl_mime_data_cb`
- `net\curl_mime_encoder`
- `net\curl_mime_filedata`
- `net\curl_mime_filename`
- `net\curl_mime_free`
- `net\curl_mime_headers`
- `net\curl_mime_init`
- `net\curl_mime_name`
- `net\curl_mime_subparts`
- `net\curl_mime_type`

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `net\curl_free`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\curl_global_cleanup`
- `net\curl_global_init`
- `net\curl_global_init_mem`
- `net\curl_global_sslset`
- `net\curl_global_trace`
- `net\curl_version`
- `net\curl_version_info`

### Multiple transfers: multi

Multi combines transfers and reports socket, timer and completion work.

- `net\curl_multi_add_handle`
- `net\curl_multi_assign`
- `net\curl_multi_cleanup`
- `net\curl_multi_fdset`
- `net\curl_multi_get_handles`
- `net\curl_multi_get_offt`
- `net\curl_multi_info_read`
- `net\curl_multi_init`
- `net\curl_multi_notify_disable`
- `net\curl_multi_notify_enable`
- `net\curl_multi_perform`
- `net\curl_multi_poll`
- `net\curl_multi_remove_handle`
- `net\curl_multi_setopt`
- `net\curl_multi_socket`
- `net\curl_multi_socket_action`
- `net\curl_multi_socket_all`
- `net\curl_multi_strerror`
- `net\curl_multi_timeout`
- `net\curl_multi_wait`
- `net\curl_multi_waitfds`
- `net\curl_multi_wakeup`

### Shared transfer data

A share object shares selected data between transfers and specifies locking callbacks.

- `net\curl_share_cleanup`
- `net\curl_share_init`
- `net\curl_share_setopt`
- `net\curl_share_strerror`

### Sending and receiving data

Operations transfer the next chunk or report received data; interpret the result together with the transfer length.

- `net\curl_ws_meta`
- `net\curl_ws_recv`
- `net\curl_ws_send`
- `net\curl_ws_start_frame`

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
