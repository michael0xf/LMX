# HTTP servers and requests

HTTP servers and requests — the Libevent library.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\event`.

An HTTP server connects a listening address with path handlers. A client creates a connection and a request; headers and body are populated separately. URI operations split a request address into its components.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Portable event dispatch and buffered I/O. |

<a id="purpose-http"></a>
## HTTP servers and requests

### Server request handling

Bind a server to an address and install handlers; a response contains a status, headers and a body.

| Arguments | Purpose and use |
| --- | --- |
| `http`, `base`, `fd`, `listener`, `bound_socket`, `bound`, `address`, `port` | Http is the server and base its loop. Accept/bind takes an existing fd/listener or local address/port. Bound_socket/bound selects a registered listener. |
| `alias`, `pattern`, `vhost`, `uri`, `path`, `headers` | Alias/pattern selects a hostname; vhost serves matching names. Path/uri selects a route. Parse_query writes parsed pairs into headers. |
| `req`, `error`, `code`, `reason`, `databuf` | Req is the request being answered. Error/code and reason set the HTTP status. Databuf supplies the body/chunk; sending drains its data. |
| `cb`, `arg`, `cb_arg`, `function`, `argument` | Set_cb/gencb installs request handlers; bevcb creates a bufferevent. The chunk callback reports completion of a reply chunk. Foreach invokes function with argument for listeners. |
| `methods`, `content_type`, `flags`, `max_body_size`, `timeout_in_secs`, `tv` | Methods is the allowed HTTP-method mask; content_type is the default MIME type. Max_body_size limits body bytes; flags selects server behavior. Timeout uses seconds or timeval. |

- [`net\event\evhttp_accept_socket`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7461) — Makes an HTTP server accept connections on the specified socket.
- [`net\event\evhttp_accept_socket_with_handle`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7474) — Like evhttp_accept_socket(), but returns a handle for referencing the socket.
- [`net\event\evhttp_add_server_alias`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7501) — Add a server alias to an http object.
- [`net\event\evhttp_add_virtual_host`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7514) — Adds a virtual host to the http server.
- [`net\event\evhttp_bind_listener`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7528) — The most low-level evhttp_bind/accept method: takes an evconnlistener, and returns an evhttp_bound_socket.
- [`net\event\evhttp_bind_socket`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7541) — Binds an HTTP server on the specified address and port.
- [`net\event\evhttp_bind_socket_with_handle`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7555) — Like evhttp_bind_socket(), but returns a handle for referencing the socket.
- [`net\event\evhttp_bound_socket_get_fd`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7569) — Get the raw file descriptor referenced by an evhttp_bound_socket.
- [`net\event\evhttp_bound_socket_get_listener`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7581)
- [`net\event\evhttp_del_accept_socket`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7916) — Makes an HTTP server stop accepting connections on the specified socket
- [`net\event\evhttp_del_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7929) — Removes the callback for a specified URI
- [`net\event\evhttp_foreach_bound_socket`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7967) — Applies the function specified in the first argument to all evhttp_bound_sockets associated with "http".
- [`net\event\evhttp_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7981) — Free the previously created HTTP server.
- [`net\event\evhttp_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8020) — Create a new HTTP server.
- [`net\event\evhttp_parse_query`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8032)
- [`net\event\evhttp_parse_query_str`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8045) — Helper function to parse out arguments from the query portion of an HTTP URI.
- [`net\event\evhttp_remove_server_alias`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8071) — Remove a server alias from an http object.
- [`net\event\evhttp_remove_virtual_host`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8084) — Removes a virtual host from the http server.
- [`net\event\evhttp_send_error`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8331) — Send an HTML error message to the client.
- [`net\event\evhttp_send_reply`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8345) — Send an HTML reply to the client.
- [`net\event\evhttp_send_reply_chunk`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8360) — Send another data chunk as part of an ongoing chunked reply.
- [`net\event\evhttp_send_reply_chunk_with_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8373) — Send another data chunk as part of an ongoing chunked reply.
- [`net\event\evhttp_send_reply_end`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8388) — Complete a chunked reply, freeing the request as appropriate.
- [`net\event\evhttp_send_reply_start`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8400) — Initiate a reply that uses Transfer-Encoding chunked.
- [`net\event\evhttp_set_allowed_methods`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8414) — Sets the what HTTP methods are supported in requests accepted by this server, and passed to user callbacks.
- [`net\event\evhttp_set_bevcb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8427) — Set a callback used to create new bufferevents for connections to a given evhttp object.
- [`net\event\evhttp_set_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8441) — Set a callback for a specified URI
- [`net\event\evhttp_set_default_content_type`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8456) — Set the value to use for the Content-Type header when none was provided.
- [`net\event\evhttp_set_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8469) — Set connection flags for HTTP server.
- [`net\event\evhttp_set_gencb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8482) — Set a callback for all requests that are not caught by specific callbacks
- [`net\event\evhttp_set_max_body_size`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8496)
- [`net\event\evhttp_set_timeout`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8522) — Set the timeout for an HTTP request.
- [`net\event\evhttp_set_timeout_tv`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8535) — Set the timeout for an HTTP request.
- [`net\event\evhttp_start`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8548)

### URLs and headers

URL parsing and encoding are separate from constructing and reading request headers.

| Arguments | Purpose and use |
| --- | --- |
| `headers`, `key`, `value`, `http`, `evcon`, `req`, `cb`, `max_headers_size`, `new_max_headers_size` | Headers holds key/value pairs; add reads a value, and find returns it. Http/evcon selects the object whose header-byte limit is set. Req selects a request; cb runs after header parsing. |
| `uri`, `source_uri`, `str`, `html`, `flags`, `fragment`, `host`, `path`, `port`, `query`, `scheme`, `userinfo` | Parse reads source_uri and creates a URI object; setters assign its corresponding components. Encode/decode reads uri/str text; htmlescape reads html. Flags controls URI handling. |
| `buf`, `limit`, `decode_plus`, `size_out`, `size`, `space_to_plus` | Join writes a URI into buf with limit-byte capacity. Decode_plus permits converting “+” to a space; size_out receives the result length. Encode reads size bytes and encodes a space as “+” when space_to_plus is set. |

- [`net\event\evhttp_add_header`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7487) — Adds a header to a list of existing headers.
- [`net\event\evhttp_clear_headers`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7605) — Removes all headers from the header list.
- [`net\event\evhttp_connection_set_max_headers_size`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7852)
- [`net\event\evhttp_decode_uri`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7904)
- [`net\event\evhttp_encode_uri`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7942) — Helper function to encode a string for inclusion in a URI.
- [`net\event\evhttp_find_header`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7954) — Finds the value belonging to a header.
- [`net\event\evhttp_htmlescape`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7993) — Escape HTML character entities in a string.
- [`net\event\evhttp_remove_header`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8058) — Removes a header from a list of existing headers.
- [`net\event\evhttp_request_get_evhttp_uri`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8133)
- [`net\event\evhttp_request_get_input_headers`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8169)
- [`net\event\evhttp_request_get_output_headers`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8193)
- [`net\event\evhttp_request_get_uri`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8229)
- [`net\event\evhttp_request_set_header_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8304) — Register callback for additional parsing of request headers.
- [`net\event\evhttp_set_max_headers_size`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8509)
- [`net\event\evhttp_uri_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8561) — Free all memory allocated for a parsed uri.
- [`net\event\evhttp_uri_get_fragment`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8573)
- [`net\event\evhttp_uri_get_host`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8585)
- [`net\event\evhttp_uri_get_path`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8597)
- [`net\event\evhttp_uri_get_port`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8609)
- [`net\event\evhttp_uri_get_query`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8621)
- [`net\event\evhttp_uri_get_scheme`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8633)
- [`net\event\evhttp_uri_get_userinfo`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8645)
- [`net\event\evhttp_uri_join`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8657) — Join together the uri parts from parsed data to form a URI-Reference.
- [`net\event\evhttp_uri_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8671)
- [`net\event\evhttp_uri_parse`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8682) — Alias for evhttp_uri_parse_with_flags(source_uri, 0)
- [`net\event\evhttp_uri_parse_with_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8694) — Helper function to parse a URI-Reference as specified by RFC3986.
- [`net\event\evhttp_uri_set_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8707) — Changes the flags set on a given URI.
- [`net\event\evhttp_uri_set_fragment`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8720) — Set the fragment of an evhttp_uri, or clear the fragment if fragment==NULL.
- [`net\event\evhttp_uri_set_host`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8733) — Set the host of an evhttp_uri, or clear the host if host==NULL.
- [`net\event\evhttp_uri_set_path`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8746) — Set the path of an evhttp_uri, or clear the path if path==NULL.
- [`net\event\evhttp_uri_set_port`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8759) — Set the port of an evhttp_uri, or clear the port if port==-1.
- [`net\event\evhttp_uri_set_query`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8772) — Set the query of an evhttp_uri, or clear the query if query==NULL.
- [`net\event\evhttp_uri_set_scheme`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8785) — Set the scheme of an evhttp_uri, or clear the scheme if scheme==NULL.
- [`net\event\evhttp_uri_set_userinfo`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8798) — Set the userinfo of an evhttp_uri, or clear the userinfo if userinfo==NULL.
- [`net\event\evhttp_uridecode`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8811) — Helper function to decode a URI-escaped string or HTTP parameter.
- [`net\event\evhttp_uriencode`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8825) — As evhttp_encode_uri, but if 'size' is nonnegative, treat the string as being 'size' bytes long.

### Connection and request objects

A request retains HTTP message parameters and is associated with a connection; a callback handles its outcome.

| Arguments | Purpose and use |
| --- | --- |
| `evcon`, `base`, `dnsbase`, `bev`, `address`, `port`, `family`, `flags` | Evcon is the connection; base/dnsbase is its loop/resolver, and bev its transport. Create reads remote address/port; set_local_* assigns local values, and get_peer returns remote values. Family/flags selects connection behavior. |
| `req`, `type`, `uri`, `cb`, `arg`, `cbarg`, `cb_arg` | Req is the request; type/uri supplies its HTTP method and path. Cb with arg/cbarg/cb_arg handles request completion, a chunk, an error, or connection closure, according to the setter. |
| `tv`, `timeout_in_secs`, `retry_max`, `new_max_body_size` | Timeout uses timeval or integer seconds. Initial_retry_tv sets the initial retry delay; retry_max limits retries. New_max_body_size limits body bytes. |

- [`net\event\evhttp_cancel_request`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7593) — Cancels a pending HTTP request.
- [`net\event\evhttp_connection_base_bufferevent_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7617) — Create and return a connection object that can be used to for making HTTP requests.
- [`net\event\evhttp_connection_base_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7633) — Create and return a connection object that can be used to for making HTTP requests.
- [`net\event\evhttp_connection_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7648) — Frees an http connection
- [`net\event\evhttp_connection_free_on_completion`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7660) — Disowns a given connection object
- [`net\event\evhttp_connection_get_addr`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7672) — Get the remote address associated with this connection. extracted from getpeername() OR from nameserver.
- [`net\event\evhttp_connection_get_base`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7684)
- [`net\event\evhttp_connection_get_bufferevent`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7696)
- [`net\event\evhttp_connection_get_peer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7708) — Get the remote address and port associated with this connection.
- [`net\event\evhttp_connection_get_server`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7722)
- [`net\event\evhttp_connection_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7734)
- [`net\event\evhttp_connection_set_base`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7747)
- [`net\event\evhttp_connection_set_closecb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7760) — Set a callback for connection close.
- [`net\event\evhttp_connection_set_family`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7774) — Set family hint for DNS requests.
- [`net\event\evhttp_connection_set_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7787)
- [`net\event\evhttp_connection_set_initial_retry_tv`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7800) — Sets the delay before retrying requests on this connection.
- [`net\event\evhttp_connection_set_local_address`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7813) — sets the ip address from which http connections are made
- [`net\event\evhttp_connection_set_local_port`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7826) — sets the local port from which http connections are made
- [`net\event\evhttp_connection_set_max_body_size`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7839)
- [`net\event\evhttp_connection_set_retries`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7865) — Sets the retry limit for this connection - -1 repeats indefinitely
- [`net\event\evhttp_connection_set_timeout`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7878) — Sets the timeout in seconds for events related to this connection
- [`net\event\evhttp_connection_set_timeout_tv`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7891) — Sets the timeout for events related to this connection.
- [`net\event\evhttp_make_request`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8005) — Make an HTTP request over the specified connection.
- [`net\event\evhttp_request_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8097) — Frees the request object and removes associated events.
- [`net\event\evhttp_request_get_command`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8109)
- [`net\event\evhttp_request_get_connection`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8121)
- [`net\event\evhttp_request_get_host`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8145)
- [`net\event\evhttp_request_get_input_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8157)
- [`net\event\evhttp_request_get_output_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8181)
- [`net\event\evhttp_request_get_response_code`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8205)
- [`net\event\evhttp_request_get_response_code_line`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8217)
- [`net\event\evhttp_request_is_owned`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8241)
- [`net\event\evhttp_request_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8253) — Creates a new request object that needs to be filled in with the request parameters.
- [`net\event\evhttp_request_own`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8266) — Takes ownership of the request object
- [`net\event\evhttp_request_set_chunked_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8278) — Enable delivery of chunks to requestor.
- [`net\event\evhttp_request_set_error_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8291) — Set a callback for errors
- [`net\event\evhttp_request_set_on_complete_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8317) — Set a callback to be called on request completion of evhttp_send_* function.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
