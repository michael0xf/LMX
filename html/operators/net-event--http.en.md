# HTTP servers and requests

HTTP servers and requests — the Libevent library.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)

Group: `net\event`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Libevent | [Help](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | [Catalog](../../docs/core_catalog/catalog/network_extra_libevent.lmx) |

<a id="purpose-http"></a>
## HTTP servers and requests

- [`net\event\evhttp_accept_socket`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L420) — Makes an HTTP server accept connections on the specified socket.
- [`net\event\evhttp_accept_socket_with_handle`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L421) — Like evhttp_accept_socket(), but returns a handle for referencing the socket.
- [`net\event\evhttp_add_header`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L422) — Adds a header to a list of existing headers.
- [`net\event\evhttp_add_server_alias`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L423) — Add a server alias to an http object.
- [`net\event\evhttp_add_virtual_host`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L424) — Adds a virtual host to the http server.
- [`net\event\evhttp_bind_listener`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L425) — The most low-level evhttp_bind/accept method: takes an evconnlistener, and returns an evhttp_bound_socket.
- [`net\event\evhttp_bind_socket`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L426) — Binds an HTTP server on the specified address and port.
- [`net\event\evhttp_bind_socket_with_handle`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L427) — Like evhttp_bind_socket(), but returns a handle for referencing the socket.
- [`net\event\evhttp_bound_socket_get_fd`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L429) — Get the raw file descriptor referenced by an evhttp_bound_socket.
- [`net\event\evhttp_bound_socket_get_listener`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L430)
- [`net\event\evhttp_cancel_request`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L431) — Cancels a pending HTTP request.
- [`net\event\evhttp_clear_headers`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L432) — Removes all headers from the header list.
- [`net\event\evhttp_connection_base_bufferevent_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L433) — Create and return a connection object that can be used to for making HTTP requests.
- [`net\event\evhttp_connection_base_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L434) — Create and return a connection object that can be used to for making HTTP requests.
- [`net\event\evhttp_connection_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L435) — Frees an http connection
- [`net\event\evhttp_connection_free_on_completion`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L436) — Disowns a given connection object
- [`net\event\evhttp_connection_get_addr`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L437) — Get the remote address associated with this connection. extracted from getpeername() OR from nameserver.
- [`net\event\evhttp_connection_get_base`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L438)
- [`net\event\evhttp_connection_get_bufferevent`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L439)
- [`net\event\evhttp_connection_get_peer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L440) — Get the remote address and port associated with this connection.
- [`net\event\evhttp_connection_get_server`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L441)
- [`net\event\evhttp_connection_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L442)
- [`net\event\evhttp_connection_set_base`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L443)
- [`net\event\evhttp_connection_set_closecb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L444) — Set a callback for connection close.
- [`net\event\evhttp_connection_set_family`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L445) — Set family hint for DNS requests.
- [`net\event\evhttp_connection_set_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L446)
- [`net\event\evhttp_connection_set_initial_retry_tv`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L447) — Sets the delay before retrying requests on this connection.
- [`net\event\evhttp_connection_set_local_address`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L448) — sets the ip address from which http connections are made
- [`net\event\evhttp_connection_set_local_port`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L449) — sets the local port from which http connections are made
- [`net\event\evhttp_connection_set_max_body_size`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L450)
- [`net\event\evhttp_connection_set_max_headers_size`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L451)
- [`net\event\evhttp_connection_set_retries`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L452) — Sets the retry limit for this connection - -1 repeats indefinitely
- [`net\event\evhttp_connection_set_timeout`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L453) — Sets the timeout in seconds for events related to this connection
- [`net\event\evhttp_connection_set_timeout_tv`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L454) — Sets the timeout for events related to this connection.
- [`net\event\evhttp_decode_uri`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L455)
- [`net\event\evhttp_del_accept_socket`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L456) — Makes an HTTP server stop accepting connections on the specified socket
- [`net\event\evhttp_del_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L457) — Removes the callback for a specified URI
- [`net\event\evhttp_encode_uri`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L458) — Helper function to encode a string for inclusion in a URI.
- [`net\event\evhttp_find_header`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L459) — Finds the value belonging to a header.
- [`net\event\evhttp_foreach_bound_socket`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L460) — Applies the function specified in the first argument to all evhttp_bound_sockets associated with "http".
- [`net\event\evhttp_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L461) — Free the previously created HTTP server.
- [`net\event\evhttp_htmlescape`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L462) — Escape HTML character entities in a string.
- [`net\event\evhttp_make_request`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L463) — Make an HTTP request over the specified connection.
- [`net\event\evhttp_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L464) — Create a new HTTP server.
- [`net\event\evhttp_parse_query`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L465)
- [`net\event\evhttp_parse_query_str`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L466) — Helper function to parse out arguments from the query portion of an HTTP URI.
- [`net\event\evhttp_remove_header`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L467) — Removes a header from a list of existing headers.
- [`net\event\evhttp_remove_server_alias`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L468) — Remove a server alias from an http object.
- [`net\event\evhttp_remove_virtual_host`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L469) — Removes a virtual host from the http server.
- [`net\event\evhttp_request_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L470) — Frees the request object and removes associated events.
- [`net\event\evhttp_request_get_command`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L471)
- [`net\event\evhttp_request_get_connection`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L472)
- [`net\event\evhttp_request_get_evhttp_uri`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L473)
- [`net\event\evhttp_request_get_host`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L474)
- [`net\event\evhttp_request_get_input_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L475)
- [`net\event\evhttp_request_get_input_headers`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L476)
- [`net\event\evhttp_request_get_output_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L477)
- [`net\event\evhttp_request_get_output_headers`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L478)
- [`net\event\evhttp_request_get_response_code`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L479)
- [`net\event\evhttp_request_get_response_code_line`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L480)
- [`net\event\evhttp_request_get_uri`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L481)
- [`net\event\evhttp_request_is_owned`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L482)
- [`net\event\evhttp_request_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L483) — Creates a new request object that needs to be filled in with the request parameters.
- [`net\event\evhttp_request_own`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L484) — Takes ownership of the request object
- [`net\event\evhttp_request_set_chunked_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L485) — Enable delivery of chunks to requestor.
- [`net\event\evhttp_request_set_error_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L486) — Set a callback for errors
- [`net\event\evhttp_request_set_header_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L487) — Register callback for additional parsing of request headers.
- [`net\event\evhttp_request_set_on_complete_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L488) — Set a callback to be called on request completion of evhttp_send_* function.
- [`net\event\evhttp_send_error`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L490) — Send an HTML error message to the client.
- [`net\event\evhttp_send_reply`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L491) — Send an HTML reply to the client.
- [`net\event\evhttp_send_reply_chunk`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L492) — Send another data chunk as part of an ongoing chunked reply.
- [`net\event\evhttp_send_reply_chunk_with_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L493) — Send another data chunk as part of an ongoing chunked reply.
- [`net\event\evhttp_send_reply_end`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L494) — Complete a chunked reply, freeing the request as appropriate.
- [`net\event\evhttp_send_reply_start`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L495) — Initiate a reply that uses Transfer-Encoding chunked.
- [`net\event\evhttp_set_allowed_methods`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L496) — Sets the what HTTP methods are supported in requests accepted by this server, and passed to user callbacks.
- [`net\event\evhttp_set_bevcb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L497) — Set a callback used to create new bufferevents for connections to a given evhttp object.
- [`net\event\evhttp_set_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L498) — Set a callback for a specified URI
- [`net\event\evhttp_set_default_content_type`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L499) — Set the value to use for the Content-Type header when none was provided.
- [`net\event\evhttp_set_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L500) — Set connection flags for HTTP server.
- [`net\event\evhttp_set_gencb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L501) — Set a callback for all requests that are not caught by specific callbacks
- [`net\event\evhttp_set_max_body_size`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L502)
- [`net\event\evhttp_set_max_headers_size`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L503)
- [`net\event\evhttp_set_timeout`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L504) — Set the timeout for an HTTP request.
- [`net\event\evhttp_set_timeout_tv`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L505) — Set the timeout for an HTTP request.
- [`net\event\evhttp_start`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L506)
- [`net\event\evhttp_uri_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L507) — Free all memory allocated for a parsed uri.
- [`net\event\evhttp_uri_get_fragment`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L508)
- [`net\event\evhttp_uri_get_host`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L509)
- [`net\event\evhttp_uri_get_path`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L510)
- [`net\event\evhttp_uri_get_port`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L511)
- [`net\event\evhttp_uri_get_query`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L512)
- [`net\event\evhttp_uri_get_scheme`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L513)
- [`net\event\evhttp_uri_get_userinfo`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L514)
- [`net\event\evhttp_uri_join`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L515) — Join together the uri parts from parsed data to form a URI-Reference.
- [`net\event\evhttp_uri_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L516)
- [`net\event\evhttp_uri_parse`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L517) — Alias for evhttp_uri_parse_with_flags(source_uri, 0)
- [`net\event\evhttp_uri_parse_with_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L518) — Helper function to parse a URI-Reference as specified by RFC3986.
- [`net\event\evhttp_uri_set_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L519) — Changes the flags set on a given URI.
- [`net\event\evhttp_uri_set_fragment`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L520) — Set the fragment of an evhttp_uri, or clear the fragment if fragment==NULL.
- [`net\event\evhttp_uri_set_host`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L521) — Set the host of an evhttp_uri, or clear the host if host==NULL.
- [`net\event\evhttp_uri_set_path`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L522) — Set the path of an evhttp_uri, or clear the path if path==NULL.
- [`net\event\evhttp_uri_set_port`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L523) — Set the port of an evhttp_uri, or clear the port if port==-1.
- [`net\event\evhttp_uri_set_query`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L524) — Set the query of an evhttp_uri, or clear the query if query==NULL.
- [`net\event\evhttp_uri_set_scheme`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L525) — Set the scheme of an evhttp_uri, or clear the scheme if scheme==NULL.
- [`net\event\evhttp_uri_set_userinfo`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L526) — Set the userinfo of an evhttp_uri, or clear the userinfo if userinfo==NULL.
- [`net\event\evhttp_uridecode`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L527) — Helper function to decode a URI-escaped string or HTTP parameter.
- [`net\event\evhttp_uriencode`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L528) — As evhttp_encode_uri, but if 'size' is nonnegative, treat the string as being 'size' bytes long.

[All operator groups](../operators.en.md) · [Network events](net-event.en.md)
