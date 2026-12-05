# Data transfers and requests

Data transfers and requests — the Apache APR-util, libcurl and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

A transfer begins with a URL, data callbacks and request options. The easy interface performs one transfer; multi services several transfers. On completion, read the result code and connection information, then release the transfer objects.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libcurl | [Help](../../docs/core_catalog/bindings/base_curl.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L1812) | URL transfers, protocol helpers and easy/multi handles. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L22088) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L1046) | Additional APR services: encoding, containers, XML and data access. |

<a id="purpose-http-transfer"></a>
## Data transfers and requests

### Reading typed results

A getinfo form specifies the exact result type of a transfer-information query.

These helper functions take no arguments. The libcurl header uses them to report an incompatible getinfo argument type; ordinary operations use curl_easy_getinfo.

- [`net\Wcurl_easy_getinfo_err_curl_certinfo`](../../docs/core_catalog/bindings/net.lm2#L41958)
- [`net\Wcurl_easy_getinfo_err_curl_off_t`](../../docs/core_catalog/bindings/net.lm2#L41959)
- [`net\Wcurl_easy_getinfo_err_curl_slist`](../../docs/core_catalog/bindings/net.lm2#L41960)
- [`net\Wcurl_easy_getinfo_err_curl_socket`](../../docs/core_catalog/bindings/net.lm2#L41961)
- [`net\Wcurl_easy_getinfo_err_curl_tlssessioninfo`](../../docs/core_catalog/bindings/net.lm2#L41962)
- [`net\Wcurl_easy_getinfo_err_double`](../../docs/core_catalog/bindings/net.lm2#L41963)
- [`net\Wcurl_easy_getinfo_err_long`](../../docs/core_catalog/bindings/net.lm2#L41964)
- [`net\Wcurl_easy_getinfo_err_string`](../../docs/core_catalog/bindings/net.lm2#L41965)

### Setting typed options

A setopt form specifies the type of the supplied value or callback.

These helper functions take no arguments. The libcurl header uses them to report an incompatible setopt argument type; ordinary operations use curl_easy_setopt or curl_multi_setopt.

- [`net\Wcurl_easy_setopt_err_CURLSH`](../../docs/core_catalog/bindings/net.lm2#L41966)
- [`net\Wcurl_easy_setopt_err_FILE`](../../docs/core_catalog/bindings/net.lm2#L41967)
- [`net\Wcurl_easy_setopt_err_cb_data`](../../docs/core_catalog/bindings/net.lm2#L41968)
- [`net\Wcurl_easy_setopt_err_chunk_bgn_cb`](../../docs/core_catalog/bindings/net.lm2#L41969)
- [`net\Wcurl_easy_setopt_err_chunk_end_cb`](../../docs/core_catalog/bindings/net.lm2#L41970)
- [`net\Wcurl_easy_setopt_err_close_socket_cb`](../../docs/core_catalog/bindings/net.lm2#L41971)
- [`net\Wcurl_easy_setopt_err_conv_cb`](../../docs/core_catalog/bindings/net.lm2#L41972)
- [`net\Wcurl_easy_setopt_err_curl`](../../docs/core_catalog/bindings/net.lm2#L41973)
- [`net\Wcurl_easy_setopt_err_curl_httpost`](../../docs/core_catalog/bindings/net.lm2#L41974)
- [`net\Wcurl_easy_setopt_err_curl_mimepost`](../../docs/core_catalog/bindings/net.lm2#L41975)
- [`net\Wcurl_easy_setopt_err_curl_off_t`](../../docs/core_catalog/bindings/net.lm2#L41976)
- [`net\Wcurl_easy_setopt_err_curl_slist`](../../docs/core_catalog/bindings/net.lm2#L41977)
- [`net\Wcurl_easy_setopt_err_curlu`](../../docs/core_catalog/bindings/net.lm2#L41978)
- [`net\Wcurl_easy_setopt_err_debug_cb`](../../docs/core_catalog/bindings/net.lm2#L41979)
- [`net\Wcurl_easy_setopt_err_error_buffer`](../../docs/core_catalog/bindings/net.lm2#L41980)
- [`net\Wcurl_easy_setopt_err_fnmatch_cb`](../../docs/core_catalog/bindings/net.lm2#L41981)
- [`net\Wcurl_easy_setopt_err_hstsread_cb`](../../docs/core_catalog/bindings/net.lm2#L41982)
- [`net\Wcurl_easy_setopt_err_hstswrite_cb`](../../docs/core_catalog/bindings/net.lm2#L41983)
- [`net\Wcurl_easy_setopt_err_interleave_cb`](../../docs/core_catalog/bindings/net.lm2#L41984)
- [`net\Wcurl_easy_setopt_err_ioctl_cb`](../../docs/core_catalog/bindings/net.lm2#L41985)
- [`net\Wcurl_easy_setopt_err_long`](../../docs/core_catalog/bindings/net.lm2#L41986)
- [`net\Wcurl_easy_setopt_err_opensocket_cb`](../../docs/core_catalog/bindings/net.lm2#L41987)
- [`net\Wcurl_easy_setopt_err_postfields`](../../docs/core_catalog/bindings/net.lm2#L41988)
- [`net\Wcurl_easy_setopt_err_prereq_cb`](../../docs/core_catalog/bindings/net.lm2#L41989)
- [`net\Wcurl_easy_setopt_err_progress_cb`](../../docs/core_catalog/bindings/net.lm2#L41990)
- [`net\Wcurl_easy_setopt_err_read_cb`](../../docs/core_catalog/bindings/net.lm2#L41991)
- [`net\Wcurl_easy_setopt_err_resolver_start_callback`](../../docs/core_catalog/bindings/net.lm2#L41992)
- [`net\Wcurl_easy_setopt_err_seek_cb`](../../docs/core_catalog/bindings/net.lm2#L41993)
- [`net\Wcurl_easy_setopt_err_sockopt_cb`](../../docs/core_catalog/bindings/net.lm2#L41994)
- [`net\Wcurl_easy_setopt_err_ssh_hostkey_cb`](../../docs/core_catalog/bindings/net.lm2#L41995)
- [`net\Wcurl_easy_setopt_err_ssh_key_cb`](../../docs/core_catalog/bindings/net.lm2#L41996)
- [`net\Wcurl_easy_setopt_err_ssl_ctx_cb`](../../docs/core_catalog/bindings/net.lm2#L41997)
- [`net\Wcurl_easy_setopt_err_string`](../../docs/core_catalog/bindings/net.lm2#L41998)
- [`net\Wcurl_easy_setopt_err_trailer_cb`](../../docs/core_catalog/bindings/net.lm2#L41999)
- [`net\Wcurl_easy_setopt_err_write_callback`](../../docs/core_catalog/bindings/net.lm2#L42000)
- [`net\Wcurl_easy_setopt_err_xferinfo_cb`](../../docs/core_catalog/bindings/net.lm2#L42001)
- [`net\Wcurl_multi_setopt_err_cb_data`](../../docs/core_catalog/bindings/net.lm2#L42002)
- [`net\Wcurl_multi_setopt_err_charpp`](../../docs/core_catalog/bindings/net.lm2#L42003)
- [`net\Wcurl_multi_setopt_err_curl_off_t`](../../docs/core_catalog/bindings/net.lm2#L42004)
- [`net\Wcurl_multi_setopt_err_long`](../../docs/core_catalog/bindings/net.lm2#L42005)
- [`net\Wcurl_multi_setopt_err_notifycb`](../../docs/core_catalog/bindings/net.lm2#L42006)
- [`net\Wcurl_multi_setopt_err_pushcb`](../../docs/core_catalog/bindings/net.lm2#L42007)
- [`net\Wcurl_multi_setopt_err_socketcb`](../../docs/core_catalog/bindings/net.lm2#L42008)
- [`net\Wcurl_multi_setopt_err_timercb`](../../docs/core_catalog/bindings/net.lm2#L42009)

### Characters, strings and conversions

Supporting functions compare and convert textual values.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `uri`, `hostinfo`, `uptr`, `scheme_str`, `flags` | APR parse reads uri/hostinfo and writes URI components into uptr using pool p; unparse reads uptr and uses flags to select components. Scheme_str selects the scheme whose default port is queried. For getdate, p is a date string. |
| `format`, `varargs`, `args`, `fd`, `buffer`, `maxlength` | Format and its arguments specify formatted text. Fd is the output stream; buffer is output storage. Maxlength bounds writing in bytes, including the terminating NUL. |
| `s1`, `s2`, `n`, `variable`, `unused` | S1/s2 are strings to compare; n limits comparison length. Variable names an environment variable. Getdate unused is reserved and passed as NULL. |
| `arg1`, `arg2`, `arg3`, `arg4` | For fread/fwrite, arg1 is the output/input buffer, arg2 the element size in bytes, arg3 the element count, and arg4 the stream. For strcasecmp/strncasecmp, arg1/arg2 are strings and arg3 is the comparison limit. |

- [`net\uri_parse`](../../docs/core_catalog/bindings/net.lm2#L42822) — Parse a given URI, fill in all supplied fields of a apr_uri_t structure.
- [`net\uri_parse_hostinfo`](../../docs/core_catalog/bindings/net.lm2#L42823) — Special case for CONNECT parsing: it comes with the hostinfo part only
- [`net\uri_port_of_scheme`](../../docs/core_catalog/bindings/net.lm2#L42824)
- [`net\uri_unparse`](../../docs/core_catalog/bindings/net.lm2#L42825) — Unparse a apr_uri_t structure to an URI string.
- [`net\curl_getdate`](../../docs/core_catalog/bindings/net.lm2#L42144)
- [`net\curl_getenv`](../../docs/core_catalog/bindings/net.lm2#L42145)
- [`net\curl_maprintf`](../../docs/core_catalog/bindings/net.lm2#L42151)
- [`net\curl_mfprintf`](../../docs/core_catalog/bindings/net.lm2#L42152)
- [`net\curl_mprintf`](../../docs/core_catalog/bindings/net.lm2#L42165)
- [`net\curl_msnprintf`](../../docs/core_catalog/bindings/net.lm2#L42166)
- [`net\curl_msprintf`](../../docs/core_catalog/bindings/net.lm2#L42167)
- [`net\curl_mvaprintf`](../../docs/core_catalog/bindings/net.lm2#L42190)
- [`net\curl_mvfprintf`](../../docs/core_catalog/bindings/net.lm2#L42191)
- [`net\curl_mvprintf`](../../docs/core_catalog/bindings/net.lm2#L42192)
- [`net\curl_mvsnprintf`](../../docs/core_catalog/bindings/net.lm2#L42193)
- [`net\curl_mvsprintf`](../../docs/core_catalog/bindings/net.lm2#L42194)
- [`net\curl_strequal`](../../docs/core_catalog/bindings/net.lm2#L42203)
- [`net\curl_strnequal`](../../docs/core_catalog/bindings/net.lm2#L42204)
- [`net\fread`](../../docs/core_catalog/bindings/net.lm2#L42368)
- [`net\fwrite`](../../docs/core_catalog/bindings/net.lm2#L42369)
- [`net\strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L42723)
- [`net\strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L42724)

<a id="example-capi_24a6fc47304e058f"></a>
#### Example: `net\curl_strequal`

Compare two ASCII protocol names without case sensitivity.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: net\curl\prepared\curl_strequal(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `s1` | `"HTTP"` — A zero-terminated ASCII string. |
| `s2` | `"http"` — The same letters with different case. |

Conditions of this example:

- Use the pinned compatibility symbol curl_strequal. No network transfer is performed.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/base_curl.help.lmx#L55) · [LMX test](../../docs/core_catalog/bindings/base_curl.help.lmx#L71)


### Single transfer: easy

Create an easy object, set options, perform the transfer and query its result.

| Arguments | Purpose and use |
| --- | --- |
| `curl`, `option`, `info`, `varargs` | Curl is the easy handle. Option determines the input argument type for setopt; info determines the output pointer type for getinfo. |
| `id`, `name`, `prev`, `action`, `error` | Id/name selects an option description; next continues after prev. Action is the pause/resume mask. Error selects a textual error description. |
| `buffer`, `buflen`, `n` | Send reads buffer; recv fills it; buflen is the available byte count. N receives the number of bytes actually transferred. |
| `export_fn`, `userptr`, `session_key`, `shmac`, `shmac_len`, `sdata`, `sdata_len` | Export_fn receives cached TLS sessions with userptr. Import takes previously exported session_key, shmac, and sdata; both lengths are byte counts. |

- [`net\curl_easy_cleanup`](../../docs/core_catalog/bindings/net.lm2#L42118)
- [`net\curl_easy_duphandle`](../../docs/core_catalog/bindings/net.lm2#L42119)
- [`net\curl_easy_getinfo`](../../docs/core_catalog/bindings/net.lm2#L42121)
- [`net\curl_easy_init`](../../docs/core_catalog/bindings/net.lm2#L42123)
- [`net\curl_easy_option_by_id`](../../docs/core_catalog/bindings/net.lm2#L42125)
- [`net\curl_easy_option_by_name`](../../docs/core_catalog/bindings/net.lm2#L42126)
- [`net\curl_easy_option_next`](../../docs/core_catalog/bindings/net.lm2#L42127)
- [`net\curl_easy_pause`](../../docs/core_catalog/bindings/net.lm2#L42128)
- [`net\curl_easy_recv`](../../docs/core_catalog/bindings/net.lm2#L42130)
- [`net\curl_easy_reset`](../../docs/core_catalog/bindings/net.lm2#L42131)
- [`net\curl_easy_send`](../../docs/core_catalog/bindings/net.lm2#L42132)
- [`net\curl_easy_setopt`](../../docs/core_catalog/bindings/net.lm2#L42133)
- [`net\curl_easy_ssls_export`](../../docs/core_catalog/bindings/net.lm2#L42134)
- [`net\curl_easy_ssls_import`](../../docs/core_catalog/bindings/net.lm2#L42135)
- [`net\curl_easy_strerror`](../../docs/core_catalog/bindings/net.lm2#L42136)
- [`net\curl_easy_upkeep`](../../docs/core_catalog/bindings/net.lm2#L42138)

### URLs and headers

URL parsing and encoding are separate from constructing and reading request headers.

| Arguments | Purpose and use |
| --- | --- |
| `curl`, `string`, `length`, `inlength`, `outlength` | Escape/unescape reads string of the supplied byte length; zero input length means a NUL-terminated string. Outlength receives the decoded byte length. Release the returned string with curl_free. |
| `name`, `nameindex`, `origin`, `request`, `hout`, `prev`, `h`, `num` | Header selects name and occurrence nameindex, origin, and request number, returning the entry through hout. Nextheader continues after prev. Pushheader searches h by name or index num. |
| `list`, `data`, `u`, `in`, `what`, `part`, `flags`, `error` | Slist_append adds string data to list. U/in is a URL object; what selects a URL part. Set reads part; get returns an allocated string through part; flags controls behavior. Error selects an error description. |
| `p`, `q`, `header_size_increment`, `header_size`, `size` | P/q is a pbuf. Add_header reserves header_size_increment bytes before the payload; remove/free_header removes the specified bytes. Positive pbuf_header header_size adds space; negative values remove it. |

- [`net\curl_easy_escape`](../../docs/core_catalog/bindings/net.lm2#L42120)
- [`net\curl_easy_header`](../../docs/core_catalog/bindings/net.lm2#L42122)
- [`net\curl_easy_nextheader`](../../docs/core_catalog/bindings/net.lm2#L42124)
- [`net\curl_easy_unescape`](../../docs/core_catalog/bindings/net.lm2#L42137)
- [`net\curl_escape`](../../docs/core_catalog/bindings/net.lm2#L42139)
- [`net\curl_pushheader_byname`](../../docs/core_catalog/bindings/net.lm2#L42195)
- [`net\curl_pushheader_bynum`](../../docs/core_catalog/bindings/net.lm2#L42196)
- [`net\curl_slist_append`](../../docs/core_catalog/bindings/net.lm2#L42201)
- [`net\curl_slist_free_all`](../../docs/core_catalog/bindings/net.lm2#L42202)
- [`net\curl_unescape`](../../docs/core_catalog/bindings/net.lm2#L42205)
- [`net\curl_url`](../../docs/core_catalog/bindings/net.lm2#L42206) — curl_url() creates a new CURLU handle and returns a pointer to it.
- [`net\curl_url_cleanup`](../../docs/core_catalog/bindings/net.lm2#L42207) — curl_url_cleanup() frees the CURLU handle and related resources used for the URL parsing.
- [`net\curl_url_dup`](../../docs/core_catalog/bindings/net.lm2#L42208) — curl_url_dup() duplicates a CURLU handle and returns a new copy.
- [`net\curl_url_get`](../../docs/core_catalog/bindings/net.lm2#L42209) — curl_url_get() extracts a specific part of the URL from a CURLU handle.
- [`net\curl_url_set`](../../docs/core_catalog/bindings/net.lm2#L42210) — curl_url_set() sets a specific part of the URL in a CURLU handle.
- [`net\curl_url_strerror`](../../docs/core_catalog/bindings/net.lm2#L42211) — curl_url_strerror() turns a CURLUcode value into the equivalent human readable error string.
- [`net\pbuf_add_header`](../../docs/core_catalog/bindings/net.lm2#L42630)
- [`net\pbuf_add_header_force`](../../docs/core_catalog/bindings/net.lm2#L42631)
- [`net\pbuf_free_header`](../../docs/core_catalog/bindings/net.lm2#L42647)
- [`net\pbuf_header`](../../docs/core_catalog/bindings/net.lm2#L42651)
- [`net\pbuf_header_force`](../../docs/core_catalog/bindings/net.lm2#L42652)
- [`net\pbuf_remove_header`](../../docs/core_catalog/bindings/net.lm2#L42658)

### Request bodies and multipart

Multipart parts specify data, field names and associated request-body headers.

| Arguments | Purpose and use |
| --- | --- |
| `curl`, `easy`, `mime`, `part`, `subparts`, `form`, `httppost`, `last_post` | Easy/curl selects the transfer; mime/form holds a multipart body, and part is one component. Formadd updates head httppost and tail last_post; subparts nests another MIME body. |
| `data`, `datasize`, `filename`, `name`, `mimetype`, `encoding` | Data is part content and datasize its byte length. Filedata reads filename; mime_filename sets the filename shown to the recipient. Name/mimetype/encoding sets the field name, MIME type, and encoding. |
| `readfunc`, `seekfunc`, `freefunc`, `append`, `arg`, `varargs` | Data_cb takes read, seek, and release callbacks with shared arg. Formget passes serialized chunks to append with arg. Formadd varargs supplies properties of the new part. |
| `headers`, `take_ownership` | Headers is the part-header list; take_ownership determines whether the MIME object frees it. |

- [`net\curl_easy_perform`](../../docs/core_catalog/bindings/net.lm2#L42129)
- [`net\curl_formadd`](../../docs/core_catalog/bindings/net.lm2#L42140)
- [`net\curl_formfree`](../../docs/core_catalog/bindings/net.lm2#L42141)
- [`net\curl_formget`](../../docs/core_catalog/bindings/net.lm2#L42142)
- [`net\curl_mime_addpart`](../../docs/core_catalog/bindings/net.lm2#L42153)
- [`net\curl_mime_data`](../../docs/core_catalog/bindings/net.lm2#L42154)
- [`net\curl_mime_data_cb`](../../docs/core_catalog/bindings/net.lm2#L42155)
- [`net\curl_mime_encoder`](../../docs/core_catalog/bindings/net.lm2#L42156)
- [`net\curl_mime_filedata`](../../docs/core_catalog/bindings/net.lm2#L42157)
- [`net\curl_mime_filename`](../../docs/core_catalog/bindings/net.lm2#L42158)
- [`net\curl_mime_free`](../../docs/core_catalog/bindings/net.lm2#L42159)
- [`net\curl_mime_headers`](../../docs/core_catalog/bindings/net.lm2#L42160)
- [`net\curl_mime_init`](../../docs/core_catalog/bindings/net.lm2#L42161)
- [`net\curl_mime_name`](../../docs/core_catalog/bindings/net.lm2#L42162)
- [`net\curl_mime_subparts`](../../docs/core_catalog/bindings/net.lm2#L42163)
- [`net\curl_mime_type`](../../docs/core_catalog/bindings/net.lm2#L42164)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`p` is memory returned by a libcurl allocation-producing function; curl_free releases that allocation.

- [`net\curl_free`](../../docs/core_catalog/bindings/net.lm2#L42143)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `flags`, `m`, `f`, `r`, `s`, `c` | Flags selects global subsystems. Init_mem takes malloc/free/realloc/strdup/calloc callbacks in m/f/r/s/c. |
| `id`, `name`, `avail` | Sslset selects a TLS backend by id or name; avail returns the available backends. |
| `config`, `stamp` | Config selects trace categories. Stamp identifies the version-information structure requested by version_info. |

- [`net\curl_global_cleanup`](../../docs/core_catalog/bindings/net.lm2#L42146)
- [`net\curl_global_init`](../../docs/core_catalog/bindings/net.lm2#L42147)
- [`net\curl_global_init_mem`](../../docs/core_catalog/bindings/net.lm2#L42148)
- [`net\curl_global_sslset`](../../docs/core_catalog/bindings/net.lm2#L42149)
- [`net\curl_global_trace`](../../docs/core_catalog/bindings/net.lm2#L42150)
- [`net\curl_version`](../../docs/core_catalog/bindings/net.lm2#L42212)
- [`net\curl_version_info`](../../docs/core_catalog/bindings/net.lm2#L42213)

### Multiple transfers: multi

Multi combines transfers and reports socket, timer and completion work.

| Arguments | Purpose and use |
| --- | --- |
| `m`, `curl`, `option`, `varargs`, `info`, `pvalue`, `notification`, `error` | M manages easy handles curl. Option selects a setopt input; info selects the metric written into pvalue. Notification selects notifications; error is an error code. |
| `sockfd`, `sockp`, `s`, `ev_bitmask` | Assign associates sockp with socket sockfd. Socket_action takes socket s and readiness mask ev_bitmask. |
| `read_fd_set`, `write_fd_set`, `exc_fd_set`, `max_fd`, `running_handles`, `msgs_in_queue` | Fdset fills waiting sets and max_fd. Running_handles receives the number of unfinished transfers; msgs_in_queue receives the messages remaining after info_read. |
| `extra_fds`, `extra_nfds`, `timeout_ms`, `ret` | Poll/wait includes extra_nfds extra descriptors in extra_fds, waits up to timeout_ms milliseconds, and returns the ready count through ret. Multi_timeout writes the recommended delay to timeout_ms. |
| `ufds`, `size`, `fd_count` | Waitfds fills ufds with capacity size entries; fd_count reports the required descriptor count. |

- [`net\curl_multi_add_handle`](../../docs/core_catalog/bindings/net.lm2#L42168)
- [`net\curl_multi_assign`](../../docs/core_catalog/bindings/net.lm2#L42169)
- [`net\curl_multi_cleanup`](../../docs/core_catalog/bindings/net.lm2#L42170)
- [`net\curl_multi_fdset`](../../docs/core_catalog/bindings/net.lm2#L42171)
- [`net\curl_multi_get_handles`](../../docs/core_catalog/bindings/net.lm2#L42172)
- [`net\curl_multi_get_offt`](../../docs/core_catalog/bindings/net.lm2#L42173)
- [`net\curl_multi_info_read`](../../docs/core_catalog/bindings/net.lm2#L42174)
- [`net\curl_multi_init`](../../docs/core_catalog/bindings/net.lm2#L42175)
- [`net\curl_multi_notify_disable`](../../docs/core_catalog/bindings/net.lm2#L42176)
- [`net\curl_multi_notify_enable`](../../docs/core_catalog/bindings/net.lm2#L42177)
- [`net\curl_multi_perform`](../../docs/core_catalog/bindings/net.lm2#L42178)
- [`net\curl_multi_poll`](../../docs/core_catalog/bindings/net.lm2#L42179)
- [`net\curl_multi_remove_handle`](../../docs/core_catalog/bindings/net.lm2#L42180)
- [`net\curl_multi_setopt`](../../docs/core_catalog/bindings/net.lm2#L42181)
- [`net\curl_multi_socket`](../../docs/core_catalog/bindings/net.lm2#L42182)
- [`net\curl_multi_socket_action`](../../docs/core_catalog/bindings/net.lm2#L42183)
- [`net\curl_multi_socket_all`](../../docs/core_catalog/bindings/net.lm2#L42184)
- [`net\curl_multi_strerror`](../../docs/core_catalog/bindings/net.lm2#L42185)
- [`net\curl_multi_timeout`](../../docs/core_catalog/bindings/net.lm2#L42186)
- [`net\curl_multi_wait`](../../docs/core_catalog/bindings/net.lm2#L42187)
- [`net\curl_multi_waitfds`](../../docs/core_catalog/bindings/net.lm2#L42188)
- [`net\curl_multi_wakeup`](../../docs/core_catalog/bindings/net.lm2#L42189)

### Shared transfer data

A share object shares selected data between transfers and specifies locking callbacks.

`sh`, `option`, `varargs`, `error` — Sh holds shared transfer data. Option selects shared data or a locking callback and determines its additional argument. Error selects an error description.

- [`net\curl_share_cleanup`](../../docs/core_catalog/bindings/net.lm2#L42197)
- [`net\curl_share_init`](../../docs/core_catalog/bindings/net.lm2#L42198)
- [`net\curl_share_setopt`](../../docs/core_catalog/bindings/net.lm2#L42199)
- [`net\curl_share_strerror`](../../docs/core_catalog/bindings/net.lm2#L42200)

### Sending and receiving data

Operations transfer the next chunk or report received data; interpret the result together with the transfer length.

| Arguments | Purpose and use |
| --- | --- |
| `curl`, `buffer`, `buffer_arg`, `buflen`, `recv`, `sent`, `metap` | Curl is the WebSocket connection. Recv fills buffer and returns the byte count through recv and frame metadata through metap. Send reads buflen bytes from buffer_arg and returns sent. |
| `flags`, `fragsize`, `frame_len` | Flags selects frame type and send behavior. With CURLWS_OFFSET, fragsize declares the full frame size when sending in parts; frame_len supplies the start_frame payload size. Sizes are byte counts. |

- [`net\curl_ws_meta`](../../docs/core_catalog/bindings/net.lm2#L42214)
- [`net\curl_ws_recv`](../../docs/core_catalog/bindings/net.lm2#L42215)
- [`net\curl_ws_send`](../../docs/core_catalog/bindings/net.lm2#L42216)
- [`net\curl_ws_start_frame`](../../docs/core_catalog/bindings/net.lm2#L42217)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
