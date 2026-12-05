# HTTP servers and requests

HTTP servers and requests — the Libevent library.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Group: `net\event`.

An HTTP server connects a listening address with path handlers. A client creates a connection and a request; headers and body are populated separately. URI operations split a request address into its components.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Portable event dispatch and buffered I/O. |

<a id="purpose-http"></a>
## HTTP servers and requests

### Server request handling

Bind a server to an address and install handlers; a response contains a status, headers and a body.

- `net\event\evhttp_accept_socket` — Makes an HTTP server accept connections on the specified socket.
- `net\event\evhttp_accept_socket_with_handle` — Like evhttp_accept_socket(), but returns a handle for referencing the socket.
- `net\event\evhttp_add_server_alias` — Add a server alias to an http object.
- `net\event\evhttp_add_virtual_host` — Adds a virtual host to the http server.
- `net\event\evhttp_bind_listener` — The most low-level evhttp_bind/accept method: takes an evconnlistener, and returns an evhttp_bound_socket.
- `net\event\evhttp_bind_socket` — Binds an HTTP server on the specified address and port.
- `net\event\evhttp_bind_socket_with_handle` — Like evhttp_bind_socket(), but returns a handle for referencing the socket.
- `net\event\evhttp_bound_socket_get_fd` — Get the raw file descriptor referenced by an evhttp_bound_socket.
- `net\event\evhttp_bound_socket_get_listener`
- `net\event\evhttp_del_accept_socket` — Makes an HTTP server stop accepting connections on the specified socket
- `net\event\evhttp_del_cb` — Removes the callback for a specified URI
- `net\event\evhttp_foreach_bound_socket` — Applies the function specified in the first argument to all evhttp_bound_sockets associated with "http".
- `net\event\evhttp_free` — Free the previously created HTTP server.
- `net\event\evhttp_new` — Create a new HTTP server.
- `net\event\evhttp_parse_query`
- `net\event\evhttp_parse_query_str` — Helper function to parse out arguments from the query portion of an HTTP URI.
- `net\event\evhttp_remove_server_alias` — Remove a server alias from an http object.
- `net\event\evhttp_remove_virtual_host` — Removes a virtual host from the http server.
- `net\event\evhttp_send_error` — Send an HTML error message to the client.
- `net\event\evhttp_send_reply` — Send an HTML reply to the client.
- `net\event\evhttp_send_reply_chunk` — Send another data chunk as part of an ongoing chunked reply.
- `net\event\evhttp_send_reply_chunk_with_cb` — Send another data chunk as part of an ongoing chunked reply.
- `net\event\evhttp_send_reply_end` — Complete a chunked reply, freeing the request as appropriate.
- `net\event\evhttp_send_reply_start` — Initiate a reply that uses Transfer-Encoding chunked.
- `net\event\evhttp_set_allowed_methods` — Sets the what HTTP methods are supported in requests accepted by this server, and passed to user callbacks.
- `net\event\evhttp_set_bevcb` — Set a callback used to create new bufferevents for connections to a given evhttp object.
- `net\event\evhttp_set_cb` — Set a callback for a specified URI
- `net\event\evhttp_set_default_content_type` — Set the value to use for the Content-Type header when none was provided.
- `net\event\evhttp_set_flags` — Set connection flags for HTTP server.
- `net\event\evhttp_set_gencb` — Set a callback for all requests that are not caught by specific callbacks
- `net\event\evhttp_set_max_body_size`
- `net\event\evhttp_set_timeout` — Set the timeout for an HTTP request.
- `net\event\evhttp_set_timeout_tv` — Set the timeout for an HTTP request.
- `net\event\evhttp_start`

### URLs and headers

URL parsing and encoding are separate from constructing and reading request headers.

- `net\event\evhttp_add_header` — Adds a header to a list of existing headers.
- `net\event\evhttp_clear_headers` — Removes all headers from the header list.
- `net\event\evhttp_connection_set_max_headers_size`
- `net\event\evhttp_decode_uri`
- `net\event\evhttp_encode_uri` — Helper function to encode a string for inclusion in a URI.
- `net\event\evhttp_find_header` — Finds the value belonging to a header.
- `net\event\evhttp_htmlescape` — Escape HTML character entities in a string.
- `net\event\evhttp_remove_header` — Removes a header from a list of existing headers.
- `net\event\evhttp_request_get_evhttp_uri`
- `net\event\evhttp_request_get_input_headers`
- `net\event\evhttp_request_get_output_headers`
- `net\event\evhttp_request_get_uri`
- `net\event\evhttp_request_set_header_cb` — Register callback for additional parsing of request headers.
- `net\event\evhttp_set_max_headers_size`
- `net\event\evhttp_uri_free` — Free all memory allocated for a parsed uri.
- `net\event\evhttp_uri_get_fragment`
- `net\event\evhttp_uri_get_host`
- `net\event\evhttp_uri_get_path`
- `net\event\evhttp_uri_get_port`
- `net\event\evhttp_uri_get_query`
- `net\event\evhttp_uri_get_scheme`
- `net\event\evhttp_uri_get_userinfo`
- `net\event\evhttp_uri_join` — Join together the uri parts from parsed data to form a URI-Reference.
- `net\event\evhttp_uri_new`
- `net\event\evhttp_uri_parse` — Alias for evhttp_uri_parse_with_flags(source_uri, 0)
- `net\event\evhttp_uri_parse_with_flags` — Helper function to parse a URI-Reference as specified by RFC3986.
- `net\event\evhttp_uri_set_flags` — Changes the flags set on a given URI.
- `net\event\evhttp_uri_set_fragment` — Set the fragment of an evhttp_uri, or clear the fragment if fragment==NULL.
- `net\event\evhttp_uri_set_host` — Set the host of an evhttp_uri, or clear the host if host==NULL.
- `net\event\evhttp_uri_set_path` — Set the path of an evhttp_uri, or clear the path if path==NULL.
- `net\event\evhttp_uri_set_port` — Set the port of an evhttp_uri, or clear the port if port==-1.
- `net\event\evhttp_uri_set_query` — Set the query of an evhttp_uri, or clear the query if query==NULL.
- `net\event\evhttp_uri_set_scheme` — Set the scheme of an evhttp_uri, or clear the scheme if scheme==NULL.
- `net\event\evhttp_uri_set_userinfo` — Set the userinfo of an evhttp_uri, or clear the userinfo if userinfo==NULL.
- `net\event\evhttp_uridecode` — Helper function to decode a URI-escaped string or HTTP parameter.
- `net\event\evhttp_uriencode` — As evhttp_encode_uri, but if 'size' is nonnegative, treat the string as being 'size' bytes long.

### Connection and request objects

A request retains HTTP message parameters and is associated with a connection; a callback handles its outcome.

- `net\event\evhttp_cancel_request` — Cancels a pending HTTP request.
- `net\event\evhttp_connection_base_bufferevent_new` — Create and return a connection object that can be used to for making HTTP requests.
- `net\event\evhttp_connection_base_new` — Create and return a connection object that can be used to for making HTTP requests.
- `net\event\evhttp_connection_free` — Frees an http connection
- `net\event\evhttp_connection_free_on_completion` — Disowns a given connection object
- `net\event\evhttp_connection_get_addr` — Get the remote address associated with this connection. extracted from getpeername() OR from nameserver.
- `net\event\evhttp_connection_get_base`
- `net\event\evhttp_connection_get_bufferevent`
- `net\event\evhttp_connection_get_peer` — Get the remote address and port associated with this connection.
- `net\event\evhttp_connection_get_server`
- `net\event\evhttp_connection_new`
- `net\event\evhttp_connection_set_base`
- `net\event\evhttp_connection_set_closecb` — Set a callback for connection close.
- `net\event\evhttp_connection_set_family` — Set family hint for DNS requests.
- `net\event\evhttp_connection_set_flags`
- `net\event\evhttp_connection_set_initial_retry_tv` — Sets the delay before retrying requests on this connection.
- `net\event\evhttp_connection_set_local_address` — sets the ip address from which http connections are made
- `net\event\evhttp_connection_set_local_port` — sets the local port from which http connections are made
- `net\event\evhttp_connection_set_max_body_size`
- `net\event\evhttp_connection_set_retries` — Sets the retry limit for this connection - -1 repeats indefinitely
- `net\event\evhttp_connection_set_timeout` — Sets the timeout in seconds for events related to this connection
- `net\event\evhttp_connection_set_timeout_tv` — Sets the timeout for events related to this connection.
- `net\event\evhttp_make_request` — Make an HTTP request over the specified connection.
- `net\event\evhttp_request_free` — Frees the request object and removes associated events.
- `net\event\evhttp_request_get_command`
- `net\event\evhttp_request_get_connection`
- `net\event\evhttp_request_get_host`
- `net\event\evhttp_request_get_input_buffer`
- `net\event\evhttp_request_get_output_buffer`
- `net\event\evhttp_request_get_response_code`
- `net\event\evhttp_request_get_response_code_line`
- `net\event\evhttp_request_is_owned`
- `net\event\evhttp_request_new` — Creates a new request object that needs to be filled in with the request parameters.
- `net\event\evhttp_request_own` — Takes ownership of the request object
- `net\event\evhttp_request_set_chunked_cb` — Enable delivery of chunks to requestor.
- `net\event\evhttp_request_set_error_cb` — Set a callback for errors
- `net\event\evhttp_request_set_on_complete_cb` — Set a callback to be called on request completion of evhttp_send_* function.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
