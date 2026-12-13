# Data transfers and requests

Data transfers and requests — the Apache APR-util, libcurl and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

A transfer begins with a URL, data callbacks and request options. The easy interface performs one transfer; multi services several transfers. On completion, read the result code and connection information, then release the transfer objects.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libcurl | [Help](../../docs/core_catalog/bindings/base_curl.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_curl.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L1934) | URL transfers, protocol helpers and easy/multi handles. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_lwip.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L19306) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L1007) | Additional APR services: encoding, containers, XML and data access. |

<a id="purpose-http-transfer"></a>
## Data transfers and requests

### Reading transfer results

After a transfer you can ask for the server response code, byte count or elapsed time. Pass the transfer handle `easy` and the address of a variable for the answer. Use `long` for the response code and `double` for the duration in seconds.

The adapter selects the corresponding `curl_easy_getinfo` parameter. Check the method’s return code first. Zero means the query succeeded. The variable you supplied holds the HTTP code, which could be 404.

- [`net\curl\curl_easy_getinfo_certinfo`](../../docs/core_catalog/bindings/typed/curl.lm2#L440)

  Stores a pointer to the server certificate details. Enable CURLOPT_CERTINFO before the transfer to collect them.

  **Call shape [`curl_easy_getinfo_certinfo`](../../docs/core_catalog/bindings/typed/curl.lm2#L440):**

  ```lm2
  net\curl\curl_easy_getinfo_certinfo(input_easy input_certificates)
  ```

  <a id="worked-capi_71867c21a4060fd2"></a>
  **LMX example · `curl_easy_getinfo_certinfo`**

  Enable `CURLOPT_CERTINFO` before the HTTPS request and read the certificate chain details after the transfer.

  ```lm2
  @net\curl\struct_curl_certinfo: chain
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_certinfo(easy, @chain)
  int: readable := status = 0 && chain != 0
  ```

  When `readable` is 1, check `num_of_certs` for the certificate count. It can be zero. Libcurl owns the storage.

  **C implementation** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_71867c21a4060fd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_getinfo_size_download_t`](../../docs/core_catalog/bindings/typed/curl.lm2#L448)

  Stores the size of the downloaded data in bytes, excluding headers.

  **Call shape [`curl_easy_getinfo_size_download_t`](../../docs/core_catalog/bindings/typed/curl.lm2#L448):**

  ```lm2
  net\curl\curl_easy_getinfo_size_download_t(input_easy input_bytes)
  ```

  <a id="worked-capi_46f10466f2814998"></a>
  **LMX example · `curl_easy_getinfo_size_download_t`**

  Check the downloaded data against an expected length of 4,096 bytes using the easy handle after a transfer.

  ```lm2
  net\curl\curl_off_t: bytes := 0
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_size_download_t(easy, @bytes)
  int: completeLength := status = 0 && bytes = 4096
  ```

  The check succeeds only if we obtained the length and it equals 4,096. Headers are excluded.

  **C implementation** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_46f10466f2814998).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_getinfo_cookielist`](../../docs/core_catalog/bindings/typed/curl.lm2#L456)

  Writes the list of known cookies to cookies. The caller releases the list with curl_slist_free_all.

  **Call shape [`curl_easy_getinfo_cookielist`](../../docs/core_catalog/bindings/typed/curl.lm2#L456):**

  ```lm2
  net\curl\curl_easy_getinfo_cookielist(input_easy input_cookies)
  ```

  <a id="worked-capi_5bd8bd198bc578b7"></a>
  **LMX example · `curl_easy_getinfo_cookielist`**

  Ask for a copy of the cookie list to find out whether libcurl has stored any cookies.

  ```lm2
  @net\curl\struct_curl_slist: cookies
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_cookielist(easy, @cookies)
  int: hasCookies := status = 0 && cookies != 0
  if: hasCookies
      net\curl\curl_slist_free_all(cookies)
  ```

  An empty list leaves `hasCookies` at 0. Release a nonempty list once the test is complete.

  **C implementation** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_5bd8bd198bc578b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_getinfo_activesocket`](../../docs/core_catalog/bindings/typed/curl.lm2#L464)

  Stores the active connection socket or CURL_SOCKET_BAD if no socket is available.

  **Call shape [`curl_easy_getinfo_activesocket`](../../docs/core_catalog/bindings/typed/curl.lm2#L464):**

  ```lm2
  net\curl\curl_easy_getinfo_activesocket(input_easy input_socket)
  ```

  <a id="worked-capi_041bb469d3981de5"></a>
  **LMX example · `curl_easy_getinfo_activesocket`**

  After the transfer, check whether the connection has an active socket.

  ```lm2
  net\curl\curl_socket_t: socket
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_activesocket(easy, @socket)
  int: connected := status = 0 && socket != CurlNative\CURL_SOCKET_BAD()
  ```

  A successful query may still return `CURL_SOCKET_BAD`. In that case there is no socket for the event loop to monitor.

  **C implementation** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_041bb469d3981de5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_getinfo_tls_ssl_ptr`](../../docs/core_catalog/bindings/typed/curl.lm2#L472)

  Provides details of the current TLS session through a pointer owned by libcurl.

  **Call shape [`curl_easy_getinfo_tls_ssl_ptr`](../../docs/core_catalog/bindings/typed/curl.lm2#L472):**

  ```lm2
  net\curl\curl_easy_getinfo_tls_ssl_ptr(input_easy input_session)
  ```

  <a id="worked-capi_1c543750085015d0"></a>
  **LMX example · `curl_easy_getinfo_tls_ssl_ptr`**

  Query the TLS implementation during an HTTPS transfer.

  ```lm2
  @net\curl\struct_curl_tlssessioninfo: session
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_tls_ssl_ptr(easy, @session)
  int: hasInfo := status = 0 && session != 0
  ```

  When `hasInfo` is 1, inspect the `internals` field. It can be null. Use the information pointer immediately while libcurl owns the data.

  **C implementation** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1c543750085015d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_getinfo_total_time`](../../docs/core_catalog/bindings/typed/curl.lm2#L480)

  Stores the total duration of the last transfer in seconds, including connection setup.

  **Call shape [`curl_easy_getinfo_total_time`](../../docs/core_catalog/bindings/typed/curl.lm2#L480):**

  ```lm2
  net\curl\curl_easy_getinfo_total_time(input_easy input_seconds)
  ```

  <a id="worked-capi_24ad6ec9182dd704"></a>
  **LMX example · `curl_easy_getinfo_total_time`**

  Did the last transfer on the easy handle take more than a quarter of a second?

  ```lm2
  double: seconds := 0.0
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_total_time(easy, @seconds)
  int: slow := status = 0 && seconds > 0.25
  ```

  A duration of 0.30 seconds exceeds the threshold. Exactly 0.25 seconds is within the limit.

  **C implementation** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_24ad6ec9182dd704).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_getinfo_response_code`](../../docs/core_catalog/bindings/typed/curl.lm2#L488)

  Stores the last server response code. The field is zero if no response has arrived.

  **Call shape [`curl_easy_getinfo_response_code`](../../docs/core_catalog/bindings/typed/curl.lm2#L488):**

  ```lm2
  net\curl\curl_easy_getinfo_response_code(input_easy input_status)
  ```

  <a id="worked-capi_cf6f10ba3fefb776"></a>
  **LMX example · `curl_easy_getinfo_response_code`**

  After an HTTP request, check whether the server returned 404. The easy handle retains details of the last transfer.

  ```lm2
  long: response := 0
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_response_code(easy, @response)
  int: notFound := status = 0 && response = 404
  ```

  A zero status means the query succeeded. Only then do we compare the server response with 404.

  **C implementation** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cf6f10ba3fefb776).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_getinfo_effective_url`](../../docs/core_catalog/bindings/typed/curl.lm2#L496)

  Stores a pointer to the last requested URL after redirects. The string belongs to libcurl.

  **Call shape [`curl_easy_getinfo_effective_url`](../../docs/core_catalog/bindings/typed/curl.lm2#L496):**

  ```lm2
  net\curl\curl_easy_getinfo_effective_url(input_easy input_url)
  ```

  <a id="worked-capi_7b203014f78d8912"></a>
  **LMX example · `curl_easy_getinfo_effective_url`**

  After following a redirect from `/old` to `/new`, retrieve the final request URL.

  ```lm2
  @char: finalUrl
  net\curl\CURLcode: status := net\curl\curl_easy_getinfo_effective_url(easy, @finalUrl)
  int: canRead := status = 0 && finalUrl != 0
  ```

  When `canRead` is 1, `finalUrl` points to the full URL. Copy the string if you need it after releasing the handle.

  **C implementation** [easy.c:902 (curl_easy_getinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_7b203014f78d8912).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

### Setting transfer options

Start with a URL and a timeout. Each method passes the option constant and a value of the required type to libcurl. Use `curl_easy_setopt_*` for one transfer and `curl_multi_setopt_*` for a group.

To have libcurl call your code, supply a callback. For example, `curl_easy_setopt_writefunction` selects the function that receives each part of the response. Use `curl_easy_setopt_writedata` to pass it the address of the object that collects the data.

- [`net\curl\curl_easy_setopt_share`](../../docs/core_catalog/bindings/typed/curl.lm2#L504)

  Attaches a shared data handle to a transfer. Several transfers can use the same CURLSH.

  **Call shape [`curl_easy_setopt_share`](../../docs/core_catalog/bindings/typed/curl.lm2#L504):**

  ```lm2
  net\curl\curl_easy_setopt_share(input_easy input_share)
  ```

  <a id="worked-capi_02e8c04c6270368e"></a>
  **LMX example · `curl_easy_setopt_share`**

  Attach a `share` handle configured for a shared DNS cache.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_share(easy share)
  int: sharedDns := status = 0
  ```

  Other transfers using that handle can reuse the cached records. Detach every transfer before releasing the shared handle.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_02e8c04c6270368e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_stderr`](../../docs/core_catalog/bindings/typed/curl.lm2#L512)

  Directs libcurl diagnostics to an open stream.

  **Call shape [`curl_easy_setopt_stderr`](../../docs/core_catalog/bindings/typed/curl.lm2#L512):**

  ```lm2
  net\curl\curl_easy_setopt_stderr(input_easy input_stream)
  ```

  <a id="worked-capi_a73dcead24380559"></a>
  **LMX example · `curl_easy_setopt_stderr`**

  Choose an open file stream `stream` for diagnostic output.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_stderr(easy stream)
  int: logSelected := status = 0
  ```

  With verbose output enabled, the stream receives the messages. Keep it open until logging finishes.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_a73dcead24380559).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_writedata`](../../docs/core_catalog/bindings/typed/curl.lm2#L520)

  Supplies application data to the write callback. Keep the context alive while the callback can run.

  **Call shape [`curl_easy_setopt_writedata`](../../docs/core_catalog/bindings/typed/curl.lm2#L520):**

  ```lm2
  net\curl\curl_easy_setopt_writedata(input_easy input_context)
  ```

  <a id="worked-capi_39d6a2a49c67622e"></a>
  **LMX example · `curl_easy_setopt_writedata`**

  The installed write callback adds each block size to a counter. Supply the address of `received` through the transfer handle.

  ```lm2
  size_t: received := 0
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_writedata(easy, @received)
  ```

  Two 512-byte blocks bring the count to 1024. Keep the counter alive throughout the callbacks.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_39d6a2a49c67622e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_chunk_bgn_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L528)

  Installs a callback for the start of each file in a wildcard transfer.

  **Call shape [`curl_easy_setopt_chunk_bgn_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L528):**

  ```lm2
  net\curl\curl_easy_setopt_chunk_bgn_function(input_easy input_onBegin)
  ```

  <a id="worked-capi_2586e6260bf390c4"></a>
  **LMX example · `curl_easy_setopt_chunk_bgn_function`**

  For a wildcard download, have `onBegin` check the size of each file before reading it.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_chunk_bgn_function(easy onBegin)
  int: filterReady := status = 0
  ```

  The callback can return `CURL_CHUNK_BGN_FUNC_SKIP` for an oversized file. The transfer then moves on to the next file.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2586e6260bf390c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_chunk_end_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L536)

  Installs a callback for the end of each file in a wildcard transfer.

  **Call shape [`curl_easy_setopt_chunk_end_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L536):**

  ```lm2
  net\curl\curl_easy_setopt_chunk_end_function(input_easy input_onEnd)
  ```

  <a id="worked-capi_62f13ac2eff6708f"></a>
  **LMX example · `curl_easy_setopt_chunk_end_function`**

  Use `onEnd` to close the current output file during a wildcard download.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_chunk_end_function(easy onEnd)
  int: finishReady := status = 0
  ```

  Return `CURL_CHUNK_END_FUNC_OK` after handling the file successfully.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_62f13ac2eff6708f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_closesocketfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L544)

  Asks the application to close sockets that libcurl no longer needs.

  **Call shape [`curl_easy_setopt_closesocketfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L544):**

  ```lm2
  net\curl\curl_easy_setopt_closesocketfunction(input_easy input_closeSocket)
  ```

  <a id="worked-capi_e42afc6b152f409e"></a>
  **LMX example · `curl_easy_setopt_closesocketfunction`**

  The application tracks open sockets. Register `closeSocket` to remove each socket from the list when it closes.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_closesocketfunction(easy closeSocket)
  int: closeReady := status = 0
  ```

  The callback closes the socket and removes its entry. It returns 0 on success.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e42afc6b152f409e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_conv_from_network_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L552)

  Passes the legacy network character conversion callback. This libcurl version returns CURLE_UNKNOWN_OPTION for this option.

  **Call shape [`curl_easy_setopt_conv_from_network_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L552):**

  ```lm2
  net\curl\curl_easy_setopt_conv_from_network_function(input_easy input_convert)
  ```

  <a id="worked-capi_92b588d04ba30ab4"></a>
  **LMX example · `curl_easy_setopt_conv_from_network_function`**

  Check whether the legacy `convert` callback can convert incoming data.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_conv_from_network_function(easy convert)
  int: unsupported := status = CurlNative\CURLE_UNKNOWN_OPTION()
  ```

  This library returns `CURLE_UNKNOWN_OPTION`. The application must convert the received bytes itself.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_92b588d04ba30ab4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_stream_depends`](../../docs/core_catalog/bindings/typed/curl.lm2#L559)

  Passes the former dependency on another transfer. This version accepts the option without changing priorities.

  **Call shape [`curl_easy_setopt_stream_depends`](../../docs/core_catalog/bindings/typed/curl.lm2#L559):**

  ```lm2
  net\curl\curl_easy_setopt_stream_depends(input_easy input_parentTransfer)
  ```

  <a id="worked-capi_4abbf7a853f41760"></a>
  **LMX example · `curl_easy_setopt_stream_depends`**

  A legacy client marks an image transfer as dependent on the page transfer `parentTransfer`.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_stream_depends(easy parentTransfer)
  int: accepted := status = 0
  ```

  The library accepts this option for compatibility. Even with `accepted = 1` either request can finish first.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_4abbf7a853f41760).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_httppost`](../../docs/core_catalog/bindings/typed/curl.lm2#L567)

  Sets a multipart HTTP form in the legacy format. Use CURLOPT_MIMEPOST for a curl_mime form.

  **Call shape [`curl_easy_setopt_httppost`](../../docs/core_catalog/bindings/typed/curl.lm2#L567):**

  ```lm2
  net\curl\curl_easy_setopt_httppost(input_easy input_form)
  ```

  <a id="worked-capi_ad73eb4bd142e7b3"></a>
  **LMX example · `curl_easy_setopt_httppost`**

  In an older client, `form` points to an existing `curl_httppost` field list. Attach it to the request.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_httppost(easy form)
  int: attached := status = 0
  ```

  Keep the list alive through the transfer. New forms can use `curl_easy_setopt_mimepost` with a `curl_mime` object.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ad73eb4bd142e7b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_mimepost`](../../docs/core_catalog/bindings/typed/curl.lm2#L575)

  Sets the MIME parts to send. Keep the form alive until the transfer ends.

  **Call shape [`curl_easy_setopt_mimepost`](../../docs/core_catalog/bindings/typed/curl.lm2#L575):**

  ```lm2
  net\curl\curl_easy_setopt_mimepost(input_easy input_form)
  ```

  <a id="worked-capi_7c8e58db67765ab8"></a>
  **LMX example · `curl_easy_setopt_mimepost`**

  Attach a photo to a report. Assume `form` contains two MIME parts, the text and the image file.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_mimepost(easy form)
  int: attached := status = 0
  ```

  Status 0 confirms that the form is attached. Starting the transfer sends both parts. Keep the form alive until it finishes.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_7c8e58db67765ab8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_infilesize_large`](../../docs/core_catalog/bindings/typed/curl.lm2#L583)

  Specifies the upload file size in bytes. The curl_off_t type accommodates large files.

  **Call shape [`curl_easy_setopt_infilesize_large`](../../docs/core_catalog/bindings/typed/curl.lm2#L583):**

  ```lm2
  net\curl\curl_easy_setopt_infilesize_large(input_easy input_bytes)
  ```

  <a id="worked-capi_cb22c5eb1211a1a3"></a>
  **LMX example · `curl_easy_setopt_infilesize_large`**

  Set the upload size on easy before sending an 8 MiB file.

  ```lm2
  net\curl\curl_off_t: bytes := 8388608
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_infilesize_large(easy bytes)
  int: sizeSet := status = 0
  ```

  One mebibyte is 1,048,576 bytes. The option supplies the length of 8,388,608 bytes. A callback reads the data later.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cb22c5eb1211a1a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_httpheader`](../../docs/core_catalog/bindings/typed/curl.lm2#L591)

  Supplies HTTP request headers. Keep the list alive while a transfer uses it.

  **Call shape [`curl_easy_setopt_httpheader`](../../docs/core_catalog/bindings/typed/curl.lm2#L591):**

  ```lm2
  net\curl\curl_easy_setopt_httpheader(input_easy input_headers)
  ```

  <a id="worked-capi_cd8c5be376c57fe5"></a>
  **LMX example · `curl_easy_setopt_httpheader`**

  The headers list contains an Accept header requesting JSON. Attach the list to the easy handle.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_httpheader(easy headers)
  int: attached := status = 0
  ```

  A zero status means the list was attached. Keep it alive while libcurl uses these headers.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cd8c5be376c57fe5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_curlu`](../../docs/core_catalog/bindings/typed/curl.lm2#L599)

  Sets the request address from an existing CURLU handle.

  **Call shape [`curl_easy_setopt_curlu`](../../docs/core_catalog/bindings/typed/curl.lm2#L599):**

  ```lm2
  net\curl\curl_easy_setopt_curlu(input_easy input_address)
  ```

  <a id="worked-capi_1faa1ea1b41eda07"></a>
  **LMX example · `curl_easy_setopt_curlu`**

  The application has assembled a host and path in the `CURLU` handle `address`. Pass the complete handle.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_curlu(easy address)
  int: targetSet := status = 0
  ```

  Libcurl will use that URL for the next request. Keep the handle alive until the transfer finishes.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1faa1ea1b41eda07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_debugfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L607)

  Routes detailed diagnostics to the application callback when CURLOPT_VERBOSE is enabled.

  **Call shape [`curl_easy_setopt_debugfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L607):**

  ```lm2
  net\curl\curl_easy_setopt_debugfunction(input_easy input_onDebug)
  ```

  <a id="worked-capi_dddcfdf81bdd6edd"></a>
  **LMX example · `curl_easy_setopt_debugfunction`**

  With `CURLOPT_VERBOSE` enabled, have `onDebug` count incoming response headers.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_debugfunction(easy onDebug)
  int: traceReady := status = 0
  ```

  Filter by the `CURLINFO_HEADER_IN` message type. A separate argument supplies the data length.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_dddcfdf81bdd6edd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_errorbuffer`](../../docs/core_catalog/bindings/typed/curl.lm2#L615)

  Supplies a writable error buffer of at least CURL_ERROR_SIZE bytes. Keep it valid until detached or until the handle is cleaned up.

  **Call shape [`curl_easy_setopt_errorbuffer`](../../docs/core_catalog/bindings/typed/curl.lm2#L615):**

  ```lm2
  net\curl\curl_easy_setopt_errorbuffer(input_easy input_buffer)
  ```

  <a id="worked-capi_2c770dc064774799"></a>
  **LMX example · `curl_easy_setopt_errorbuffer`**

  Reserve 256 bytes for diagnostic text, matching `CURL_ERROR_SIZE` in the library header.

  ```lm2
  [256]char: message
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_errorbuffer(easy, @message[0])
  int: attached := status = 0
  ```

  When `attached = 1`, keep the buffer alive until detached or until the handle is released. On failure, read the message if present.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2c770dc064774799).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_fnmatch_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L623)

  Supplies the filename matcher for wildcard transfers.

  **Call shape [`curl_easy_setopt_fnmatch_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L623):**

  ```lm2
  net\curl\curl_easy_setopt_fnmatch_function(input_easy input_match)
  ```

  <a id="worked-capi_d1a8d3c433beab28"></a>
  **LMX example · `curl_easy_setopt_fnmatch_function`**

  For a wildcard transfer using `*.csv`, have `match` treat `csv` and `CSV` as equivalent.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_fnmatch_function(easy match)
  int: matcherReady := status = 0
  ```

  For `table.CSV` this callback returns `CURL_FNMATCHFUNC_MATCH`.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d1a8d3c433beab28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_hstsreadfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L631)

  Tells libcurl how to read stored HTTP Strict Transport Security rules one entry at a time.

  **Call shape [`curl_easy_setopt_hstsreadfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L631):**

  ```lm2
  net\curl\curl_easy_setopt_hstsreadfunction(input_easy input_readEntry)
  ```

  <a id="worked-capi_e183e38a563c16a1"></a>
  **LMX example · `curl_easy_setopt_hstsreadfunction`**

  Enable HSTS to require HTTPS for known hosts. Use `readEntry` to restore saved rules.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_hstsreadfunction(easy readEntry)
  int: readerReady := status = 0
  ```

  The callback supplies one entry per call and returns `CURLSTS_DONE` when it reaches the end.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e183e38a563c16a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_hstswritefunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L639)

  Installs a callback to save HTTP Strict Transport Security rules from the libcurl cache.

  **Call shape [`curl_easy_setopt_hstswritefunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L639):**

  ```lm2
  net\curl\curl_easy_setopt_hstswritefunction(input_easy input_writeEntry)
  ```

  <a id="worked-capi_42f6fb76f9a66ed1"></a>
  **LMX example · `curl_easy_setopt_hstswritefunction`**

  Use `writeEntry` to save each host name and the expiry time of its HTTPS requirement in the HSTS cache.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_hstswritefunction(easy writeEntry)
  int: writerReady := status = 0
  ```

  The library supplies one entry at a time. Copy the fields that must survive the callback.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_42f6fb76f9a66ed1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_interleavefunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L647)

  Delivers RTP data interleaved with RTSP commands on the same connection.

  **Call shape [`curl_easy_setopt_interleavefunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L647):**

  ```lm2
  net\curl\curl_easy_setopt_interleavefunction(input_easy input_receiveFrame)
  ```

  <a id="worked-capi_b62388d25c4691ec"></a>
  **LMX example · `curl_easy_setopt_interleavefunction`**

  A camera sends RTP media over its RTSP control connection. Route these data blocks to `receiveFrame`.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_interleavefunction(easy receiveFrame)
  int: receiverReady := status = 0
  ```

  The callback receives the block with its channel header and returns the number of bytes consumed.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b62388d25c4691ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_ioctlfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L655)

  Sets the legacy I/O control callback. To rewind a source, use CURLOPT_SEEKFUNCTION.

  **Call shape [`curl_easy_setopt_ioctlfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L655):**

  ```lm2
  net\curl\curl_easy_setopt_ioctlfunction(input_easy input_onControl)
  ```

  <a id="worked-capi_eb3aaa15c7b77d2b"></a>
  **LMX example · `curl_easy_setopt_ioctlfunction`**

  An older client may resend a file after a redirect. Register `onControl` to restart reading from the beginning.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_ioctlfunction(easy onControl)
  int: controlReady := status = 0
  ```

  The `CURLIOCMD_RESTARTREAD` command requests a restart. A new client can use `curl_easy_setopt_seekfunction` to reposition the file.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_eb3aaa15c7b77d2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_timeout_ms`](../../docs/core_catalog/bindings/typed/curl.lm2#L663)

  Sets the time limit for the entire transfer in milliseconds. Zero removes this limit.

  **Call shape [`curl_easy_setopt_timeout_ms`](../../docs/core_catalog/bindings/typed/curl.lm2#L663):**

  ```lm2
  net\curl\curl_easy_setopt_timeout_ms(input_easy input_milliseconds)
  ```

  <a id="worked-capi_4917216838ac4ff3"></a>
  **LMX example · `curl_easy_setopt_timeout_ms`**

  Allow one and a half seconds for the next request on easy, including connection setup.

  ```lm2
  long: milliseconds := 1500
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_timeout_ms(easy milliseconds)
  int: configured := status = 0
  ```

  The limit is expressed in milliseconds. A zero status means libcurl accepted the setting.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_4917216838ac4ff3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_opensocketfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L671)

  Asks the application to create a socket for a connection to the given address.

  **Call shape [`curl_easy_setopt_opensocketfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L671):**

  ```lm2
  net\curl\curl_easy_setopt_opensocketfunction(input_easy input_openSocket)
  ```

  <a id="worked-capi_b9f3ab5aa48bb728"></a>
  **LMX example · `curl_easy_setopt_opensocketfunction`**

  Use `openSocket` to create sockets and log the descriptors in the application.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_opensocketfunction(easy openSocket)
  int: openerReady := status = 0
  ```

  Return the new socket descriptor, or `CURL_SOCKET_BAD` if socket creation failed.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b9f3ab5aa48bb728).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_postfields`](../../docs/core_catalog/bindings/typed/curl.lm2#L679)

  Supplies a POST body without copying it. Keep the buffer alive through the transfer and specify a length separately for binary data.

  **Call shape [`curl_easy_setopt_postfields`](../../docs/core_catalog/bindings/typed/curl.lm2#L679):**

  ```lm2
  net\curl\curl_easy_setopt_postfields(input_easy input_body)
  ```

  <a id="worked-capi_df65aac35b6dd71d"></a>
  **LMX example · `curl_easy_setopt_postfields`**

  Let `body` point to the null-terminated C string `page=2&limit=10`. Use it as the POST request body.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_postfields(easy body)
  int: bodySet := status = 0
  ```

  The library retains the pointer. Keep these bytes unchanged until the transfer ends.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_df65aac35b6dd71d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_prereqfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L687)

  Installs a callback that runs after connection setup and before the request is sent.

  **Call shape [`curl_easy_setopt_prereqfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L687):**

  ```lm2
  net\curl\curl_easy_setopt_prereqfunction(input_easy input_beforeRequest)
  ```

  <a id="worked-capi_851ec29a8dbf6da2"></a>
  **LMX example · `curl_easy_setopt_prereqfunction`**

  The client logs the peer address after connecting. Register `beforeRequest` for this step.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_prereqfunction(easy beforeRequest)
  int: checkReady := status = 0
  ```

  The address is available when the callback runs. Returning `CURL_PREREQFUNC_OK` allows the request to proceed.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_851ec29a8dbf6da2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_progressfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L695)

  Installs the legacy progress callback with double counters. Use CURLOPT_XFERINFOFUNCTION for integer counters.

  **Call shape [`curl_easy_setopt_progressfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L695):**

  ```lm2
  net\curl\curl_easy_setopt_progressfunction(input_easy input_onProgress)
  ```

  <a id="worked-capi_f8c099c40fe319ba"></a>
  **LMX example · `curl_easy_setopt_progressfunction`**

  A legacy progress display `onProgress` takes `double` counters. Register it with `CURLOPT_NOPROGRESS` disabled.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_progressfunction(easy onProgress)
  int: progressReady := status = 0
  ```

  When the total size is unknown, display only the bytes received. For integer counters use `curl_easy_setopt_xferinfofunction`.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f8c099c40fe319ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_readfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L703)

  Installs a callback to fill the upload buffer with data to send.

  **Call shape [`curl_easy_setopt_readfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L703):**

  ```lm2
  net\curl\curl_easy_setopt_readfunction(input_easy input_readBody)
  ```

  <a id="worked-capi_a84a3d416eff9faa"></a>
  **LMX example · `curl_easy_setopt_readfunction`**

  Send a file in chunks. Use `readBody` to fill the next buffer supplied by libcurl.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_readfunction(easy readBody)
  int: readerReady := status = 0
  ```

  The callback returns the number of bytes placed in the buffer. Zero signals the end of the input.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_a84a3d416eff9faa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_resolver_start_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L711)

  Sets the callback that runs before a host name is resolved to a network address.

  **Call shape [`curl_easy_setopt_resolver_start_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L711):**

  ```lm2
  net\curl\curl_easy_setopt_resolver_start_function(input_easy input_beforeResolve)
  ```

  <a id="worked-capi_bb21757badaa54e4"></a>
  **LMX example · `curl_easy_setopt_resolver_start_function`**

  Use `beforeResolve` to record when the lookup of a host address starts.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_resolver_start_function(easy beforeResolve)
  int: clockReady := status = 0
  ```

  The timestamp is taken when libcurl starts name resolution. A cache hit may avoid a new lookup.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_bb21757badaa54e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_seekfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L719)

  Allows libcurl to reposition the upload source when it needs to resend data.

  **Call shape [`curl_easy_setopt_seekfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L719):**

  ```lm2
  net\curl\curl_easy_setopt_seekfunction(input_easy input_seek)
  ```

  <a id="worked-capi_f66d72a3126c2e4c"></a>
  **LMX example · `curl_easy_setopt_seekfunction`**

  Resending a file may require reading earlier data again. Register `seek` to reposition the file.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_seekfunction(easy seek)
  int: seekReady := status = 0
  ```

  Return `CURL_SEEKFUNC_OK` after reaching the requested position.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f66d72a3126c2e4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_sockoptfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L727)

  Installs a socket setup callback that runs after socket creation and before connection.

  **Call shape [`curl_easy_setopt_sockoptfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L727):**

  ```lm2
  net\curl\curl_easy_setopt_sockoptfunction(input_easy input_configureSocket)
  ```

  <a id="worked-capi_fff172a9e68896d7"></a>
  **LMX example · `curl_easy_setopt_sockoptfunction`**

  Let `configureSocket` choose the socket buffer size before connecting.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_sockoptfunction(easy configureSocket)
  int: setupReady := status = 0
  ```

  Libcurl supplies the socket descriptor. Return `CURL_SOCKOPT_OK` once setup is complete.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_fff172a9e68896d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_ssh_hostkeyfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L735)

  Asks the application to check an SSH server key before the connection proceeds.

  **Call shape [`curl_easy_setopt_ssh_hostkeyfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L735):**

  ```lm2
  net\curl\curl_easy_setopt_ssh_hostkeyfunction(input_easy input_checkHostKey)
  ```

  <a id="worked-capi_1655242d77493420"></a>
  **LMX example · `curl_easy_setopt_ssh_hostkeyfunction`**

  For an SFTP connection, delegate host key verification to `checkHostKey` with a known expected key.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_ssh_hostkeyfunction(easy checkHostKey)
  int: checkReady := status = 0
  ```

  The callback compares the key type, length and bytes. It returns `CURLE_OK` to accept a match.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1655242d77493420).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_ssh_keyfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L743)

  Installs a callback to compare an SSH server key against the known-host record.

  **Call shape [`curl_easy_setopt_ssh_keyfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L743):**

  ```lm2
  net\curl\curl_easy_setopt_ssh_keyfunction(input_easy input_compareKeys)
  ```

  <a id="worked-capi_cba389d5d1d9133d"></a>
  **LMX example · `curl_easy_setopt_ssh_keyfunction`**

  With a `known_hosts` file configured, have `compareKeys` check the server key against the stored key.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_ssh_keyfunction(easy compareKeys)
  int: comparisonReady := status = 0
  ```

  If the key differs, the callback can reject the connection with `CURLKHSTAT_REJECT`.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cba389d5d1d9133d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_ssl_ctx_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L751)

  Allows the application to configure the TLS context before the handshake.

  **Call shape [`curl_easy_setopt_ssl_ctx_function`](../../docs/core_catalog/bindings/typed/curl.lm2#L751):**

  ```lm2
  net\curl\curl_easy_setopt_ssl_ctx_function(input_easy input_configureTls)
  ```

  <a id="worked-capi_20bddeea57719574"></a>
  **LMX example · `curl_easy_setopt_ssl_ctx_function`**

  The application supplies a set of trusted certificates. Use `configureTls` to add them to the TLS context.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_ssl_ctx_function(easy configureTls)
  int: setupReady := status = 0
  ```

  The callback receives the context before the TLS handshake. The TLS backend determines how to add certificates.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_20bddeea57719574).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_url`](../../docs/core_catalog/bindings/typed/curl.lm2#L759)

  Sets the URL for the next transfer. Libcurl copies the null-terminated string.

  **Call shape [`curl_easy_setopt_url`](../../docs/core_catalog/bindings/typed/curl.lm2#L759):**

  ```lm2
  net\curl\curl_easy_setopt_url(input_easy input_url)
  ```

  <a id="worked-capi_979a7bf098201461"></a>
  **LMX example · `curl_easy_setopt_url`**

  Let `url` point to the null-terminated C string `https://example.org/`. Start the request once libcurl accepts the address.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_url(easy url)
  if: status = 0
      status := net\curl\curl_easy_perform(easy)
  ```

  A setup failure skips the request. Otherwise `status` holds the transfer result. Query the HTTP response code separately.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_979a7bf098201461).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_trailerfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L767)

  Supplies a callback to build trailing headers sent after the request body.

  **Call shape [`curl_easy_setopt_trailerfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L767):**

  ```lm2
  net\curl\curl_easy_setopt_trailerfunction(input_easy input_appendHeaders)
  ```

  <a id="worked-capi_fc270ae18b6eaf82"></a>
  **LMX example · `curl_easy_setopt_trailerfunction`**

  The checksum becomes known only after reading the entire file. Use `appendHeaders` to add it to the trailing headers.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_trailerfunction(easy appendHeaders)
  int: trailerReady := status = 0
  ```

  For a chunked HTTP upload, the callback builds the list of headers following the body and returns `CURL_TRAILERFUNC_OK` on success.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_fc270ae18b6eaf82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_writefunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L775)

  Installs the callback that receives each block of downloaded data.

  **Call shape [`curl_easy_setopt_writefunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L775):**

  ```lm2
  net\curl\curl_easy_setopt_writefunction(input_easy input_receiveBody)
  ```

  <a id="worked-capi_f3bffa7b9a42dd97"></a>
  **LMX example · `curl_easy_setopt_writefunction`**

  Collect the response in memory. Register `receiveBody` to append each block to the bytes already stored.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_writefunction(easy receiveBody)
  int: receiverReady := status = 0
  ```

  Block sizes vary. After storing a 512-byte block successfully, the callback returns 512.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f3bffa7b9a42dd97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_easy_setopt_xferinfofunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L783)

  Sets a progress callback with integer byte counts. Disable CURLOPT_NOPROGRESS to receive notifications.

  **Call shape [`curl_easy_setopt_xferinfofunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L783):**

  ```lm2
  net\curl\curl_easy_setopt_xferinfofunction(input_easy input_onProgress)
  ```

  <a id="worked-capi_7dc95a54224e822a"></a>
  **LMX example · `curl_easy_setopt_xferinfofunction`**

  Report download progress in bytes using `onProgress`. Disable `CURLOPT_NOPROGRESS` first.

  ```lm2
  net\curl\CURLcode: status := net\curl\curl_easy_setopt_xferinfofunction(easy onProgress)
  int: progressReady := status = 0
  ```

  Receiving 512 of 2048 bytes gives 25% progress. Skip the division when the total is unknown.

  **C implementation** [setopt.c:2932 (curl_easy_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_7dc95a54224e822a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_socketdata`](../../docs/core_catalog/bindings/typed/curl.lm2#L791)

  Supplies the socket callback with application data shared by the transfer group.

  **Call shape [`curl_multi_setopt_socketdata`](../../docs/core_catalog/bindings/typed/curl.lm2#L791):**

  ```lm2
  net\curl\curl_multi_setopt_socketdata(input_multi input_context)
  ```

  <a id="worked-capi_6d10a95f27f1aaf7"></a>
  **LMX example · `curl_multi_setopt_socketdata`**

  One event loop manages the transfer group. Pass the pointer `context` to the socket callback.

  ```lm2
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_socketdata(multi context)
  int: contextSet := status = 0
  ```

  Each event delivers that same pointer to the callback. Keep the data available for every call.

  **C implementation** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6d10a95f27f1aaf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_pipelining_site_bl`](../../docs/core_catalog/bindings/typed/curl.lm2#L799)

  Passes the former HTTP pipelining exclusion list. This version accepts the list without changing its behaviour.

  **Call shape [`curl_multi_setopt_pipelining_site_bl`](../../docs/core_catalog/bindings/typed/curl.lm2#L799):**

  ```lm2
  net\curl\curl_multi_setopt_pipelining_site_bl(input_multi input_sites)
  ```

  <a id="worked-capi_64fb6b4273df88e3"></a>
  **LMX example · `curl_multi_setopt_pipelining_site_bl`**

  A legacy client passes a null-terminated list `sites` of hosts excluded from HTTP pipelining.

  ```lm2
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_pipelining_site_bl(multi sites)
  int: accepted := status = 0
  ```

  Libcurl accepts the list for compatibility and leaves request scheduling unchanged.

  **C implementation** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_64fb6b4273df88e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_content_length_penalty_size`](../../docs/core_catalog/bindings/typed/curl.lm2#L807)

  Passes the former HTTP pipelining response size threshold. This option has no scheduling effect in this version.

  **Call shape [`curl_multi_setopt_content_length_penalty_size`](../../docs/core_catalog/bindings/typed/curl.lm2#L807):**

  ```lm2
  net\curl\curl_multi_setopt_content_length_penalty_size(input_multi input_bytes)
  ```

  <a id="worked-capi_190857a67dbf4492"></a>
  **LMX example · `curl_multi_setopt_content_length_penalty_size`**

  A legacy HTTP pipeline used a 1 MiB response threshold. Check whether libcurl still accepts it.

  ```lm2
  net\curl\curl_off_t: bytes := 1048576
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_content_length_penalty_size(multi bytes)
  ```

  The status is 0. The option remains for compatibility and no longer changes the scheduling of requests.

  **C implementation** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_190857a67dbf4492).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_max_total_connections`](../../docs/core_catalog/bindings/typed/curl.lm2#L815)

  Limits the total number of simultaneous connections for a transfer group. Zero removes the limit.

  **Call shape [`curl_multi_setopt_max_total_connections`](../../docs/core_catalog/bindings/typed/curl.lm2#L815):**

  ```lm2
  net\curl\curl_multi_setopt_max_total_connections(input_multi input_limit)
  ```

  <a id="worked-capi_0df37b342782d84a"></a>
  **LMX example · `curl_multi_setopt_max_total_connections`**

  Limit the multi handle to six simultaneous connections.

  ```lm2
  long: limit := 6
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_max_total_connections(multi limit)
  int: configured := status = 0
  ```

  Once configured, new connections beyond the limit wait for capacity. Several requests may share a connection.

  **C implementation** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_0df37b342782d84a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_notifyfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L823)

  Registers a notification callback for the transfer group. Select the events of interest separately.

  **Call shape [`curl_multi_setopt_notifyfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L823):**

  ```lm2
  net\curl\curl_multi_setopt_notifyfunction(input_multi input_onNotify)
  ```

  <a id="worked-capi_ff9b392e35f0d885"></a>
  **LMX example · `curl_multi_setopt_notifyfunction`**

  Let `onNotify` wake the event loop when transfer completion messages arrive.

  ```lm2
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_notifyfunction(multi onNotify)
  int: notifierReady := status = 0
  ```

  After registering the callback, enable `CURLMNOTIFY_INFO_READ` with `curl_multi_notify_enable`. Registration and event selection are separate steps.

  **C implementation** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ff9b392e35f0d885).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_pushfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L831)

  Lets the application accept or decline a transfer offered by an HTTP/2 server.

  **Call shape [`curl_multi_setopt_pushfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L831):**

  ```lm2
  net\curl\curl_multi_setopt_pushfunction(input_multi input_onPush)
  ```

  <a id="worked-capi_c0d61211967ca896"></a>
  **LMX example · `curl_multi_setopt_pushfunction`**

  An HTTP/2 server offers additional files. Register `onPush` to accept only resources the client needs.

  ```lm2
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_pushfunction(multi onPush)
  int: pushReady := status = 0
  ```

  For a file that is already cached, the callback can decline the offer with `CURL_PUSH_DENY`.

  **C implementation** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c0d61211967ca896).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_socketfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L839)

  Tells the event loop when to start or stop monitoring a socket.

  **Call shape [`curl_multi_setopt_socketfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L839):**

  ```lm2
  net\curl\curl_multi_setopt_socketfunction(input_multi input_onSocket)
  ```

  <a id="worked-capi_ee648cfb5e74f23a"></a>
  **LMX example · `curl_multi_setopt_socketfunction`**

  Integrate the transfer group into an event loop. Use `onSocket` to update the list of watched sockets.

  ```lm2
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_socketfunction(multi onSocket)
  int: watcherReady := status = 0
  ```

  On `CURL_POLL_REMOVE` the callback stops watching that socket. Libcurl manages its lifetime.

  **C implementation** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ee648cfb5e74f23a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl\curl_multi_setopt_timerfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L847)

  Tells the event loop when to schedule the timer for its next call to libcurl.

  **Call shape [`curl_multi_setopt_timerfunction`](../../docs/core_catalog/bindings/typed/curl.lm2#L847):**

  ```lm2
  net\curl\curl_multi_setopt_timerfunction(input_multi input_onTimer)
  ```

  <a id="worked-capi_43d9c9c1dd3b5942"></a>
  **LMX example · `curl_multi_setopt_timerfunction`**

  Attach the onTimer callback to multi so it can update the event loop timer.

  ```lm2
  net\curl\CURLMcode: status := net\curl\curl_multi_setopt_timerfunction(multi onTimer)
  int: installed := status = 0
  ```

  A zero result confirms registration. When libcurl supplies an interval of −1, the callback should cancel the previous timer.

  **C implementation** [multi.c:3330 (curl_multi_setopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_43d9c9c1dd3b5942).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

### Characters, strings and conversions

Supporting functions compare and convert textual values.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `uri`, `hostinfo`, `uptr`, `scheme_str`, `flags` | APR parse reads uri/hostinfo and writes URI components into uptr using pool p; unparse reads uptr and uses flags to select components. Scheme_str selects the scheme whose default port is queried. For getdate, p is a date string. |
| `format`, `varargs`, `args`, `fd`, `buffer`, `maxlength` | Format and its arguments specify formatted text. Fd is the output stream; buffer is output storage. Maxlength bounds writing in bytes, including the terminating NUL. |
| `s1`, `s2`, `n`, `variable`, `unused` | S1/s2 are strings to compare; n limits comparison length. Variable names an environment variable. Getdate unused is reserved and passed as NULL. |
| `arg1`, `arg2`, `arg3`, `arg4` | For fread/fwrite, arg1 is the output/input buffer, arg2 the element size in bytes, arg3 the element count, and arg4 the stream. For strcasecmp/strncasecmp, arg1/arg2 are strings and arg3 is the comparison limit. |

- [`net\uri_parse`](../../docs/core_catalog/bindings/net.lm2#L1098)

  Parse a given URI, fill in all supplied fields of a apr_uri_t structure. This eliminates the necessity of extracting host, port, path, query info repeatedly in the modules.

  **Result:** APR_SUCCESS for success or error code

  **Call shape [`apr_uri_parse`](../../docs/core_catalog/bindings/net.lm2#L1098):**

  ```lm2
  net\apr_util\uri_parse(input_p input_uri input_uptr)
  ```

  **C implementation:** [apr_uri.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-722)

  Source: [apr_uri.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-150) · [LMX adapter: net.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1086) · [apr_uri.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-159) · [LMX adapter: net.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3e5d83a8f4dbb99d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

  <a id="scenario-more_systems_apu_uri_components"></a>
  **Build a public URL from parsed components**

  Parse a URL containing a user name, port and query. apr_uri_unparse selects which components to include in a new string.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/os.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/platform_extra_apr_util.lm2"

  MoreSystemsApuUriComponents:
      return: int
      run:
          Standard\assert(os\apr\initialize() = AprUtilNative\APR_SUCCESS())
          @os\memory\apr\apr_pool_t: pool := 0
          Standard\assert(os\memory\apr\pool_create_ex(@pool 0 0 0) = AprUtilNative\APR_SUCCESS())
          net\apr_util\apr_uri_t: parts
          Standard\assert(net\apr_util\uri_parse(pool "https://user@example.test:8443/a?x=1" @parts) = AprUtilNative\APR_SUCCESS())
          Standard\assert(Standard\strcmp(parts\hostname "example.test") = 0 && parts\port = 8443)
          Standard\assert(Standard\strcmp(parts\path "/a") = 0 && Standard\strcmp(parts\query "x=1") = 0)
          @char: publicUrl := net\apr_util\uri_unparse(pool @parts AprUtilNative\APR_URI_UNP_OMITUSERINFO() | AprUtilNative\APR_URI_UNP_OMITQUERY())
          Standard\assert(publicUrl != 0 && Standard\strcmp(publicUrl "https://example.test:8443/a") = 0)
          os\memory\apr\pool_destroy(pool)
          os\apr\terminate()
          Standard\puts("public URL = https://example.test:8443/a")
          return: 0
  ```

  The new URL https://example.test:8443/a preserves the host, port and path while omitting user information and the query. All strings live until the pool is destroyed.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_apu_uri_components.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_apu_uri_components.lm3&lang=en&ref=main#line-1)

- [`net\uri_parse_hostinfo`](../../docs/core_catalog/bindings/net.lm2#L1082)

  Special case for CONNECT parsing: it comes with the hostinfo part only

  **Result:** APR_SUCCESS for success or error code

  **Call shape [`apr_uri_parse_hostinfo`](../../docs/core_catalog/bindings/net.lm2#L1082):**

  ```lm2
  net\apr_util\uri_parse_hostinfo(input_p input_hostinfo input_uptr)
  ```

  **C implementation:** [apr_uri.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-916)

  Source: [apr_uri.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-162) · [LMX adapter: net.lm2:1071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1071) · [apr_uri.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-169) · [LMX adapter: net.lm2:1071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1071)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_91c7f4fd77a10eaf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`net\uri_port_of_scheme`](../../docs/core_catalog/bindings/net.lm2#L1066)

  Return the default port for a given scheme. The schemes recognized are http, ftp, https, gopher, wais, nntp, snews, and prospero

  **Result:** The default port for this scheme

  **Call shape [`apr_uri_port_of_scheme`](../../docs/core_catalog/bindings/net.lm2#L1066):**

  ```lm2
  net\apr_util\uri_port_of_scheme(input_scheme_str)
  ```

  <a id="worked-capi_83d297b6a90ebddd"></a>
  **LMX example · `apr_uri_port_of_scheme`**

  Collect the inputs of `uri_port_of_scheme` in one method description.

  ```lm2
  ReadUriPortOfScheme:
      const: @char: scheme_str
      return: net\apr_util\apr_port_t
      run:
          return: net\apr_util\uri_port_of_scheme(scheme_str)
  ```

  Calling `run` yields a `apr_port_t` value that another method of the same input type can receive.

  **C implementation:** [apr_uri.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-73)

  Source: [apr_uri.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-121) · [LMX adapter: net.lm2:1058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1058) · [apr_uri.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-127) · [LMX adapter: net.lm2:1058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1058)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_83d297b6a90ebddd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`net\uri_unparse`](../../docs/core_catalog/bindings/net.lm2#L1118)

  Unparse a apr_uri_t structure to an URI string. Optionally suppress the password for security reasons.

  **Result:** The uri as a string

  **Call shape [`apr_uri_unparse`](../../docs/core_catalog/bindings/net.lm2#L1118):**

  ```lm2
  net\apr_util\uri_unparse(input_p input_uptr input_flags)
  ```

  **C implementation:** [apr_uri.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-90)

  Source: [apr_uri.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-129) · [LMX adapter: net.lm2:1103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1103) · [apr_uri.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-146) · [LMX adapter: net.lm2:1103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_264d6a2fe0d67480).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`net\curl_getdate`](../../docs/core_catalog/bindings/net.lm2#L2541)

  NAME curl_getdate()

  **Call shape [`curl_getdate`](../../docs/core_catalog/bindings/net.lm2#L2541):**

  ```lm2
  net\curl\curl_getdate(input_p input_unused)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Returns the time, in seconds since 1 Jan 1970 of the time string given in
  the first argument. The time argument in the second parameter is unused
  and should be set to NULL.

  </details>

  **C implementation:** [parsedate.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fparsedate.c&lang=en#line-718)

  Source: [curl.h:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2890) · [LMX adapter: net.lm2:2532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2532) · [curl.h:2899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2899) · [LMX adapter: net.lm2:2532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2532)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_025e62202beef778).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_getdate](https://curl.se/libcurl/c/curl_getdate.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_getenv`](../../docs/core_catalog/bindings/net.lm2#L2266)

  NAME curl_getenv()

  **Call shape [`curl_getenv`](../../docs/core_catalog/bindings/net.lm2#L2266):**

  ```lm2
  net\curl\curl_getenv(input_variable)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Returns a malloc()'ed string that MUST be curl_free()ed after usage is
  complete. DEPRECATED - see lib/README.curlx

  </details>

  **C implementation:** [getenv.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fgetenv.c&lang=en#line-26)

  Source: [curl.h:2700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2700) · [LMX adapter: net.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2260) · [curl.h:2708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2708) · [LMX adapter: net.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2260)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c02ce1a818ab347d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_getenv](https://curl.se/libcurl/c/curl_getenv.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_maprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c617cd188add3188)

  **Call form `curl_maprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [mprintf.c:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1417)

  Source: [mprintf.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-74) · [LMX description: base_curl.lmx:234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-234)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c617cd188add3188).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_maprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mfprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_edabcf503cdc9b8e)

  **Call form `curl_mfprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [mprintf.c:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1488)

  Source: [mprintf.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-58) · [LMX description: base_curl.lmx:235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_edabcf503cdc9b8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mfprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_861cfc914dec0395)

  **Call form `curl_mprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [mprintf.c:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1498)

  Source: [mprintf.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-56) · [LMX description: base_curl.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-248)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_861cfc914dec0395).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_msnprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6e51b34b7b5738b3)

  **Call form `curl_msnprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [mprintf.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1272)

  Source: [mprintf.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-62) · [LMX description: base_curl.lmx:249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-249)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6e51b34b7b5738b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_msnprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_msprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_33c81082a283eab3)

  **Call form `curl_msprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [mprintf.c:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1444)

  Source: [mprintf.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-60) · [LMX description: base_curl.lmx:250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-250)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_33c81082a283eab3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_msprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mvaprintf`](../../docs/core_catalog/bindings/net.lm2#L2564)

  **Call shape [`curl_mvaprintf`](../../docs/core_catalog/bindings/net.lm2#L2564):**

  ```lm2
  net\curl\curl_mvaprintf(input_format input_args)
  ```

  **C implementation:** [mprintf.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1395)

  Source: [mprintf.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-76) · [LMX adapter: net.lm2:2557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2557)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b6cb9c4558a62f17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvaprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mvfprintf`](../../docs/core_catalog/bindings/net.lm2#L3065)

  **Call shape [`curl_mvfprintf`](../../docs/core_catalog/bindings/net.lm2#L3065):**

  ```lm2
  net\curl\curl_mvfprintf(input_fd input_format input_args)
  ```

  **C implementation:** [mprintf.c:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1476)

  Source: [mprintf.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-67) · [LMX adapter: net.lm2:3056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3056)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2c55277186ea4d38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvfprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mvprintf`](../../docs/core_catalog/bindings/net.lm2#L2553)

  **Call shape [`curl_mvprintf`](../../docs/core_catalog/bindings/net.lm2#L2553):**

  ```lm2
  net\curl\curl_mvprintf(input_format input_args)
  ```

  **C implementation:** [mprintf.c:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1515)

  Source: [mprintf.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-65) · [LMX adapter: net.lm2:2546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2546)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b47b652328fdee2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mvsnprintf`](../../docs/core_catalog/bindings/net.lm2#L3110)

  **Call shape [`curl_mvsnprintf`](../../docs/core_catalog/bindings/net.lm2#L3110):**

  ```lm2
  net\curl\curl_mvsnprintf(input_buffer input_maxlength input_format input_args)
  ```

  **C implementation:** [mprintf.c:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1247)

  Source: [mprintf.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-71) · [LMX adapter: net.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3099)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d2cc9e88a0d69e8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvsnprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mvsprintf`](../../docs/core_catalog/bindings/net.lm2#L3094)

  **Call shape [`curl_mvsprintf`](../../docs/core_catalog/bindings/net.lm2#L3094):**

  ```lm2
  net\curl\curl_mvsprintf(input_buffer input_format input_args)
  ```

  **C implementation:** [mprintf.c:1508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1508)

  Source: [mprintf.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-69) · [LMX adapter: net.lm2:3085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3085)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_57feed99c313c3b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvsprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_strequal`](../../docs/core_catalog/bindings/net.lm2#L2256)

  curl_strequal() and curl_strnequal() are subject for removal in a future release

  **Call shape [`curl_strequal`](../../docs/core_catalog/bindings/net.lm2#L2256):**

  ```lm2
  net\curl\curl_strequal(input_s1 input_s2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  --- public function ---

  </details>

  **C implementation:** [strequal.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=en#line-76)

  Source: [strequal.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=en#line-75) · [curl.h:2451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2451) · [LMX adapter: net.lm2:2249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2249)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_24a6fc47304e058f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_strequal](https://curl.se/libcurl/c/curl_strequal.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_strnequal`](../../docs/core_catalog/bindings/net.lm2#L2507)

  --- public function ---

  **Call shape [`curl_strnequal`](../../docs/core_catalog/bindings/net.lm2#L2507):**

  ```lm2
  net\curl\curl_strnequal(input_s1 input_s2 input_n)
  ```

  **C implementation:** [strequal.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=en#line-87)

  Source: [strequal.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=en#line-86) · [curl.h:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2454) · [LMX adapter: net.lm2:2498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2498)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_fbbdc53a0aa06eeb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_strnequal](https://curl.se/libcurl/c/curl_strnequal.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\fread`](../../docs/core_catalog/bindings/net.lm2#L3080)

  **Call shape [`fread`](../../docs/core_catalog/bindings/net.lm2#L3080):**

  ```lm2
  net\curl\fread(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Source: [stdcheaders.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=en#line-29) · [LMX adapter: net.lm2:3070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_0163eb10f6af60f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\fwrite`](../../docs/core_catalog/bindings/net.lm2#L2579)

  **Upstream usage excerpt:**

  ```c
      /* open file for writing */
      out->stream = fopen(out->filename, "wb");
      if(!out->stream)
        return 0; /* failure, cannot open file to write */
    }
    return fwrite(buffer, size, nmemb, out->stream);
  }

  int main(void)
  {
    CURL *curl;
    struct FtpFile ftpfile = {
      "yourfile.bin", /* name to store the file as if successful */
  ```

  Use an SSH/SFTP server, an account and an SSH agent holding a key supported by libssh2. Example license — curl; COPYING retained.

  **Call shape [`fwrite`](../../docs/core_catalog/bindings/net.lm2#L2579):**

  ```lm2
  net\curl\fwrite(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Source: [stdcheaders.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=en#line-30) · [LMX adapter: net.lm2:2569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2569) · [sftpget.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fsftpget.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_91398fd9669fc0ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L2226)

  **Call shape [`strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L2226):**

  ```lm2
  net\curl\strcasecmp(input_arg1 input_arg2)
  ```

  Source: [stdcheaders.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=en#line-32) · [LMX adapter: net.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2220)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1899621977d001ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L2494)

  **Call shape [`strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L2494):**

  ```lm2
  net\curl\strncasecmp(input_arg1 input_arg2 input_arg3)
  ```

  Source: [stdcheaders.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=en#line-33) · [LMX adapter: net.lm2:2486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2486)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b62ca0d2b02e9f8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

<a id="example-capi_24a6fc47304e058f"></a>
#### LMX example · `curl_strequal`

The address uses `HTTP` while the protocol list uses `http`. Supply both as zero-terminated C strings.

```lm2
SameProtocol:
    const: @char: supplied
    const: @char: expected
    return: int
    run:
        return: net\curl\curl_strequal(supplied expected)
```

A result of 1 means the names match when ASCII letter case is ignored.

[`curl_strequal`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_24a6fc47304e058f) · [Reference inputs](../../docs/core_catalog/bindings/base_curl.help.lm2#L63) · [Call check](../../docs/core_catalog/bindings/base_curl.help.lm2#L77)

**Practical examples**

- [Change a URL path with correct escaping](../../docs/core_catalog/bindings/help/base_curl.md#scenario-more_systems_curl_url_parts)

### Single transfer: easy

Create an easy object, set options, perform the transfer and query its result.

| Arguments | Purpose and use |
| --- | --- |
| `curl`, `option`, `info`, `varargs` | Curl is the easy handle. Option determines the input argument type for setopt; info determines the output pointer type for getinfo. |
| `id`, `name`, `prev`, `action`, `error` | Id/name selects an option description; next continues after prev. Action is the pause/resume mask. Error selects a textual error description. |
| `buffer`, `buflen`, `n` | Send reads buffer; recv fills it; buflen is the available byte count. N receives the number of bytes actually transferred. |
| `export_fn`, `userptr`, `session_key`, `shmac`, `shmac_len`, `sdata`, `sdata_len` | Export_fn receives cached TLS sessions with userptr. Import takes previously exported session_key, shmac, and sdata; both lengths are byte counts. |

- [`net\curl_easy_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3408)

  curl_easy_cleanup() is the external interface to cleaning/freeing the given easy handle.

  **Upstream usage excerpt:**

  ```c
      if(result != CURLE_OK)
        fprintf(stderr, "curl_easy_perform() failed: %s\n",
                curl_easy_strerror(result));

      /* always cleanup */
      curl_easy_cleanup(curl);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Replace `postit.example.com` with the address of your POST handler. Example license — curl; COPYING retained.

  **Call shape [`curl_easy_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3408):**

  ```lm2
  net\curl\curl_easy_cleanup(input_curl)
  ```

  **C implementation:** [easy.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-883)

  Source: [easy.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-879) · [easy.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-44) · [LMX adapter: net.lm2:3403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3403)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_225046a52fbf3ea1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_cleanup](https://curl.se/libcurl/c/curl_easy_cleanup.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_duphandle`](../../docs/core_catalog/bindings/net.lm2#L3373)

  NAME curl_easy_duphandle()

  **Call shape [`curl_easy_duphandle`](../../docs/core_catalog/bindings/net.lm2#L3373):**

  ```lm2
  net\curl\curl_easy_duphandle(input_curl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Creates a new curl session handle with the same options set for the handle
  passed in. Duplicating a handle could only be a matter of cloning data and
  options, internal state info and things like persistent connections cannot
  be transferred. It is useful in multi-threaded applications when you can run
  curl_easy_duphandle() for each new thread to avoid a series of identical
  curl_easy_setopt() invokes in every thread.

  curl_easy_duphandle() is an external interface to allow duplication of a
  given input easy handle. The returned handle will be a new working handle
  with all options set exactly as the input source handle.

  </details>

  **C implementation:** [easy.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1002)

  Source: [easy.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-997) · [easy.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-61) · [LMX adapter: net.lm2:3367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3367)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_beaf9af516f52561).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_duphandle](https://curl.se/libcurl/c/curl_easy_duphandle.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_getinfo`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_64e04b4d26bae66b)

  NAME curl_easy_getinfo()

  **Call form `curl_easy_getinfo`:** variadic arguments require a finite typed specialization

  **Upstream usage excerpt:**

  ```c
  {
    struct myprogress *myp = (struct myprogress *)p;
    CURL *curl = myp->curl;
    curl_off_t curtime = 0;

    curl_easy_getinfo(curl, CURLINFO_TOTAL_TIME_T, &curtime);

    /* under certain circumstances it may be desirable for certain functionality
       to only run every N seconds, in order to do this the transaction time can
       be used */
    if((curtime - myp->lastruntime) >= MINIMAL_PROGRESS_FUNCTIONALITY_INTERVAL) {
      myp->lastruntime = curtime;
      fprintf(stderr, "TOTAL TIME: %" CURL_FORMAT_CURL_OFF_T
  ```

  The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Request internal information from the curl session with this function.
  The third argument MUST be pointing to the specific type of the used option
  which is documented in each man page of the option. The data pointed to
  is filled in accordingly and can be relied upon only if the function
  returns CURLE_OK. This function is intended to get used *AFTER* a performed
  transfer, all results from this function are undefined until the transfer
  is completed.

  </details>

  **C implementation:** [easy.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

  Source: [easy.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-46) · [LMX description: base_curl.lmx:193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-193) · [easy.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-59) · [LMX description: base_curl.lmx:193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_64e04b4d26bae66b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_getinfo](https://curl.se/libcurl/c/curl_easy_getinfo.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_init`](../../docs/core_catalog/bindings/net.lm2#L3308)

  curl_easy_init() is the external interface to alloc, setup and init an easy handle that is returned. If anything goes wrong, NULL is returned.

  **Upstream usage excerpt:**

  ```c
  result = curl_global_init(CURL_GLOBAL_ALL);
  if(result != CURLE_OK)
    return (int)result;

  /* get a curl handle */
  curl = curl_easy_init();
  if(curl) {
    /* First set the URL that is about to receive our POST. This URL can
       be an https:// URL if that is what should receive the data. */
    curl_easy_setopt(curl, CURLOPT_URL, "http://postit.example.com/moo.cgi");
    /* Now specify the POST data */
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, "name=daniel&project=curl");

  ```

  Replace `postit.example.com` with the address of your POST handler. Example license — curl; COPYING retained.

  **Call shape [`curl_easy_init`](../../docs/core_catalog/bindings/net.lm2#L3308):**

  ```lm2
  net\curl\curl_easy_init()
  ```

  **C implementation:** [easy.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-368)

  Source: [easy.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-364) · [easy.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-41) · [LMX adapter: net.lm2:3301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_bb3a1e7def17c747).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_init](https://curl.se/libcurl/c/curl_easy_init.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_option_by_id`](../../docs/core_catalog/bindings/net.lm2#L2180)

  **Call shape [`curl_easy_option_by_id`](../../docs/core_catalog/bindings/net.lm2#L2180):**

  ```lm2
  net\curl\curl_easy_option_by_id(input_id)
  ```

  **C implementation — source variants:** [easygetopt.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-59) · [easygetopt.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-85)

  Source: [options.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Foptions.h&lang=en#line-62) · [LMX adapter: net.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2175)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d83f346608fa9c1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_option_by_id](https://curl.se/libcurl/c/curl_easy_option_by_id.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_option_by_name`](../../docs/core_catalog/bindings/net.lm2#L2245)

  **Call shape [`curl_easy_option_by_name`](../../docs/core_catalog/bindings/net.lm2#L2245):**

  ```lm2
  net\curl\curl_easy_option_by_name(input_name)
  ```

  **C implementation — source variants:** [easygetopt.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-53) · [easygetopt.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-79)

  Source: [options.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Foptions.h&lang=en#line-59) · [LMX adapter: net.lm2:2240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2240)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_aaf3d553857445ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_option_by_name](https://curl.se/libcurl/c/curl_easy_option_by_name.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_option_next`](../../docs/core_catalog/bindings/net.lm2#L3500)

  Iterates over available options

  **Call shape [`curl_easy_option_next`](../../docs/core_catalog/bindings/net.lm2#L3500):**

  ```lm2
  net\curl\curl_easy_option_next(input_prev)
  ```

  **C implementation — source variants:** [easygetopt.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-65) · [easygetopt.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-91)

  Source: [easygetopt.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-64) · [options.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Foptions.h&lang=en#line-65) · [LMX adapter: net.lm2:3494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3494)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_3631c6d89d8fbb87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_option_next](https://curl.se/libcurl/c/curl_easy_option_next.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_pause`](../../docs/core_catalog/bindings/net.lm2#L2965)

  NAME curl_easy_pause()

  **Call shape [`curl_easy_pause`](../../docs/core_catalog/bindings/net.lm2#L2965):**

  ```lm2
  net\curl\curl_easy_pause(input_curl input_action)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  The curl_easy_pause function pauses or unpauses transfers. Select the new
  state by setting the action bitmask, use the convenience defines below.

  curl_easy_pause() allows an application to pause or unpause a specific
  transfer and direction. This function sets the full new state for the
  current connection this easy handle operates on.

  NOTE: if you have the receiving paused and you call this function to remove
  the pausing, you may get your write callback called at this point.

  Action is a bitmask consisting of CURLPAUSE_* bits in curl/curl.h

  NOTE: This is one of few API functions that are allowed to be called from
  within a callback.

  </details>

  **C implementation:** [easy.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1194)

  Source: [easy.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1181) · [curl.h:3273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3273) · [LMX adapter: net.lm2:2957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2957)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ab559074f9c3151d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_pause](https://curl.se/libcurl/c/curl_easy_pause.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_recv`](../../docs/core_catalog/bindings/net.lm2#L2982)

  NAME curl_easy_recv()

  **Call shape [`curl_easy_recv`](../../docs/core_catalog/bindings/net.lm2#L2982):**

  ```lm2
  net\curl\curl_easy_recv(input_curl input_buffer input_buflen input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Receives data from the connected socket. Use after successful
  curl_easy_perform() with CURLOPT_CONNECT_ONLY option.

  </details>

  **C implementation:** [easy.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1300)

  Source: [easy.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-88) · [LMX adapter: net.lm2:2970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2970) · [easy.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-96) · [LMX adapter: net.lm2:2970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2970)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_92223f22e4fb4985).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_recv](https://curl.se/libcurl/c/curl_easy_recv.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_reset`](../../docs/core_catalog/bindings/net.lm2#L3414)

  NAME curl_easy_reset()

  **Call shape [`curl_easy_reset`](../../docs/core_catalog/bindings/net.lm2#L3414):**

  ```lm2
  net\curl\curl_easy_reset(input_curl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Re-initializes a curl handle to the default values. This puts back the
  handle to the same state as it was in when it was created.

  It does keep: live connections, the Session ID cache, the DNS cache and the
  cookies.

  curl_easy_reset() is an external interface that allows an app to re-
  initialize a session handle to the default values.

  </details>

  **C implementation:** [easy.c:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1142)

  Source: [easy.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1138) · [easy.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-75) · [LMX adapter: net.lm2:3403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3403)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_3a658951007c2916).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_reset](https://curl.se/libcurl/c/curl_easy_reset.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_send`](../../docs/core_catalog/bindings/net.lm2#L2931)

  NAME curl_easy_send()

  **Call shape [`curl_easy_send`](../../docs/core_catalog/bindings/net.lm2#L2931):**

  ```lm2
  net\curl\curl_easy_send(input_curl input_buffer input_buflen input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Sends data over the connected socket. Use after successful
  curl_easy_perform() with CURLOPT_CONNECT_ONLY option.

  Sends data over the connected socket. Use after successful
  curl_easy_perform() with CURLOPT_CONNECT_ONLY option.

  </details>

  **C implementation:** [easy.c:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1371)

  Source: [easy.c:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1367) · [easy.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-99) · [LMX adapter: net.lm2:2919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2919)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b9ff88788ecc8aaf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_send](https://curl.se/libcurl/c/curl_easy_send.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_setopt`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_0aa67a0801ca23dc)

  **Call form `curl_easy_setopt`:** variadic arguments require a finite typed specialization

  **Upstream usage excerpt:**

  ```c
  /* get a curl handle */
  curl = curl_easy_init();
  if(curl) {
    /* First set the URL that is about to receive our POST. This URL can
       be an https:// URL if that is what should receive the data. */
    curl_easy_setopt(curl, CURLOPT_URL, "http://postit.example.com/moo.cgi");
    /* Now specify the POST data */
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, "name=daniel&project=curl");

    /* Perform the request, result gets the return code */
    result = curl_easy_perform(curl);
    /* Check for errors */
    if(result != CURLE_OK)
  ```

  Replace `postit.example.com` with the address of your POST handler. Example license — curl; COPYING retained.

  **C implementation:** [setopt.c:2932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  Source: [easy.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-42) · [LMX description: base_curl.lmx:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-206) · [http-post.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_0aa67a0801ca23dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_setopt](https://curl.se/libcurl/c/curl_easy_setopt.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_ssls_export`](../../docs/core_catalog/bindings/net.lm2#L3018)

  NAME curl_easy_ssls_export()

  **Call shape [`curl_easy_ssls_export`](../../docs/core_catalog/bindings/net.lm2#L3018):**

  ```lm2
  net\curl\curl_easy_ssls_export(input_curl input_export_fn input_userptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  The curl_easy_ssls_export function iterates over all SSL sessions stored
  in the easy handle (or underlying share) and invokes the passed
  callback.

  </details>

  **C implementation:** [easy.c:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1437)

  Source: [curl.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3322) · [LMX adapter: net.lm2:3007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3007) · [curl.h:3332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3332) · [LMX adapter: net.lm2:3007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_fbe67489847645ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_ssls_export](https://curl.se/libcurl/c/curl_easy_ssls_export.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_ssls_import`](../../docs/core_catalog/bindings/net.lm2#L2859)

  NAME curl_easy_ssls_import()

  **Call shape [`curl_easy_ssls_import`](../../docs/core_catalog/bindings/net.lm2#L2859):**

  ```lm2
  net\curl\curl_easy_ssls_import(input_curl input_session_key input_shmac input_shmac_len input_sdata input_sdata_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  The curl_easy_ssls_import function adds a previously exported SSL session
  to the SSL session cache of the easy handle (or the underlying share).

  </details>

  **C implementation:** [easy.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1409)

  Source: [curl.h:3293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3293) · [LMX adapter: net.lm2:2843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2843) · [curl.h:3301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3301) · [LMX adapter: net.lm2:2843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2843)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b214fdcd95bfb5d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_ssls_import](https://curl.se/libcurl/c/curl_easy_ssls_import.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_strerror`](../../docs/core_catalog/bindings/net.lm2#L2158)

  NAME curl_easy_strerror()

  **Upstream usage excerpt:**

  ```c
      /* Perform the request, result gets the return code */
      result = curl_easy_perform(curl);
      /* Check for errors */
      if(result != CURLE_OK)
        fprintf(stderr, "curl_easy_perform() failed: %s\n",
                curl_easy_strerror(result));

      /* always cleanup */
      curl_easy_cleanup(curl);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Replace `postit.example.com` with the address of your POST handler. Example license — curl; COPYING retained.

  **Call shape [`curl_easy_strerror`](../../docs/core_catalog/bindings/net.lm2#L2158):**

  ```lm2
  net\curl\curl_easy_strerror(input_error)
  ```

  <a id="worked-capi_2f7fae68b63fb233"></a>
  **LMX example · `curl_easy_strerror`**

  Save the address returned by `curl_easy_strerror` and check it before accessing the data.

  ```lm2
  const: @char: address := net\curl\curl_easy_strerror(givenError)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  The curl_easy_strerror function may be used to turn a CURLcode value
  into the equivalent human readable error string. This is useful
  for printing meaningful error messages.

  </details>

  **C implementation:** [strerror.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=en#line-34)

  Source: [curl.h:3251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3251) · [LMX adapter: net.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2152) · [curl.h:3260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3260) · [LMX adapter: net.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2152)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2f7fae68b63fb233).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_strerror](https://curl.se/libcurl/c/curl_easy_strerror.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_upkeep`](../../docs/core_catalog/bindings/net.lm2#L3389)

  NAME curl_easy_upkeep()

  **Call shape [`curl_easy_upkeep`](../../docs/core_catalog/bindings/net.lm2#L3389):**

  ```lm2
  net\curl\curl_easy_upkeep(input_curl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Performs connection upkeep for the given session handle.

  Performs connection upkeep for the given session handle.

  </details>

  **C implementation:** [easy.c:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1396)

  Source: [easy.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1393) · [easy.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-110) · [LMX adapter: net.lm2:3377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3377)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e4c4e2223f807aab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_upkeep](https://curl.se/libcurl/c/curl_easy_upkeep.html) · [Repository: curl](https://github.com/curl/curl)

### URLs and headers

URL parsing and encoding are separate from constructing and reading request headers.

| Arguments | Purpose and use |
| --- | --- |
| `curl`, `string`, `length`, `inlength`, `outlength` | Escape/unescape reads string of the supplied byte length; zero input length means a NUL-terminated string. Outlength receives the decoded byte length. Release the returned string with curl_free. |
| `name`, `nameindex`, `origin`, `request`, `hout`, `prev`, `h`, `num` | Header selects name and occurrence nameindex, origin, and request number, returning the entry through hout. Nextheader continues after prev. Pushheader searches h by name or index num. |
| `list`, `data`, `u`, `in`, `what`, `part`, `flags`, `error` | Slist_append adds string data to list. U/in is a URL object; what selects a URL part. Set reads part; get returns an allocated string through part; flags controls behavior. Error selects an error description. |
| `p`, `q`, `header_size_increment`, `header_size`, `size` | P/q is a pbuf. Add_header reserves header_size_increment bytes before the payload; remove/free_header removes the specified bytes. Positive pbuf_header header_size adds space; negative values remove it. |

- [`net\curl_easy_escape`](../../docs/core_catalog/bindings/net.lm2#L2874)

  NAME curl_easy_escape()

  **Call shape [`curl_easy_escape`](../../docs/core_catalog/bindings/net.lm2#L2874):**

  ```lm2
  net\curl\curl_easy_escape(input_curl input_string input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Escapes URL strings (converts all letters consider illegal in URLs to their
  %XX versions). This function returns a new allocated string or NULL if an
  error occurred.

  Escapes for URL the given unescaped string of given length.
  'data' is ignored since 7.82.0.

  </details>

  **C implementation:** [escape.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-156)

  Source: [escape.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-153) · [curl.h:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2719) · [LMX adapter: net.lm2:2864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2864)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d906f296f48c763b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_escape](https://curl.se/libcurl/c/curl_easy_escape.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_header`](../../docs/core_catalog/bindings/net.lm2#L2914)

  public API

  **Upstream usage excerpt:**

  ```c
  /* Check for errors */
  if(result != CURLE_OK)
    fprintf(stderr, "curl_easy_perform() failed: %s\n",
            curl_easy_strerror(result));

  if(CURLHE_OK == curl_easy_header(curl, "Content-Type", 0, CURLH_HEADER,
                                   -1, &header))
    printf("Got content-type: %s\n", header->value);

  printf("All server headers:\n");
  {
    struct curl_header *h;
    struct curl_header *prev = NULL;
  ```

  The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

  **Call shape [`curl_easy_header`](../../docs/core_catalog/bindings/net.lm2#L2914):**

  ```lm2
  net\curl\curl_easy_header(input_curl input_name input_nameindex input_origin input_request input_hout)
  ```

  **C implementation — source variants:** [headers.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-56) · [headers.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-485)

  Source: [headers.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-55) · [header.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fheader.h&lang=en#line-58) · [LMX adapter: net.lm2:2896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2896)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d0c2ec1b38c6544e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_header](https://curl.se/libcurl/c/curl_easy_header.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_nextheader`](../../docs/core_catalog/bindings/net.lm2#L3051)

  public API

  **Upstream usage excerpt:**

  ```c
  printf("All server headers:\n");
  {
    struct curl_header *h;
    struct curl_header *prev = NULL;
    do {
      h = curl_easy_nextheader(curl, CURLH_HEADER, -1, prev);
      if(h)
        printf(" %s: %s (%u)\n", h->name, h->value, (unsigned int)h->amount);
      prev = h;
    } while(h);
  }
  /* always cleanup */
  curl_easy_cleanup(curl);
  ```

  The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

  **Call shape [`curl_easy_nextheader`](../../docs/core_catalog/bindings/net.lm2#L3051):**

  ```lm2
  net\curl\curl_easy_nextheader(input_curl input_origin input_request input_prev)
  ```

  **C implementation — source variants:** [headers.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-218) · [headers.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-501)

  Source: [headers.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-217) · [header.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fheader.h&lang=en#line-65) · [LMX adapter: net.lm2:3038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3038)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2a234657cd441322).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_nextheader](https://curl.se/libcurl/c/curl_easy_nextheader.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_unescape`](../../docs/core_catalog/bindings/net.lm2#L2891)

  NAME curl_easy_unescape()

  **Call shape [`curl_easy_unescape`](../../docs/core_catalog/bindings/net.lm2#L2891):**

  ```lm2
  net\curl\curl_easy_unescape(input_curl input_string input_inlength input_outlength)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Unescapes URL encoding in strings (converts all %XX codes to their 8-bit
  versions). This function returns a new allocated string or NULL if an error
  occurred.
  Conversion

  Note: On non-ASCII platforms the ASCII %XX codes are
  converted into the host encoding.

  Unescapes the given URL escaped string of given length. Returns a
  pointer to a malloced string with length given in *olen.
  If length == 0, the length is assumed to be strlen(string).
  If olen == NULL, no output length is stored.
  'data' is ignored since 7.82.0.

  </details>

  **C implementation:** [escape.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-312)

  Source: [escape.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-305) · [curl.h:2736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2736) · [LMX adapter: net.lm2:2879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2879)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_31b6df92ceabde26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_unescape](https://curl.se/libcurl/c/curl_easy_unescape.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_escape`](../../docs/core_catalog/bindings/net.lm2#L2520)

  the previous version:

  **Call shape [`curl_escape`](../../docs/core_catalog/bindings/net.lm2#L2520):**

  ```lm2
  net\curl\curl_escape(input_string input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  for ABI-compatibility with previous versions

  </details>

  **C implementation:** [escape.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-36)

  Source: [escape.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-35) · [curl.h:2732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2732) · [LMX adapter: net.lm2:2512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2512)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_da64c0f3926c796e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_escape](https://curl.se/libcurl/c/curl_escape.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_pushheader_byname`](../../docs/core_catalog/bindings/net.lm2#L3272)

  push header access function. Only to be used from within the push callback

  **Call shape [`curl_pushheader_byname`](../../docs/core_catalog/bindings/net.lm2#L3272):**

  ```lm2
  net\curl\curl_pushheader_byname(input_h input_name)
  ```

  **C implementation — source variants:** [http2.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=en#line-696) · [http2.c:3009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=en#line-3009)

  Source: [http2.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=en#line-693) · [multi.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-513) · [LMX adapter: net.lm2:3264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3264)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_3f88402d7ade763e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_pushheader_byname](https://curl.se/libcurl/c/curl_pushheader_byname.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_pushheader_bynum`](../../docs/core_catalog/bindings/net.lm2#L3284)

  **Call shape [`curl_pushheader_bynum`](../../docs/core_catalog/bindings/net.lm2#L3284):**

  ```lm2
  net\curl\curl_pushheader_bynum(input_h input_num)
  ```

  <a id="worked-capi_51bbd504ea7aa380"></a>
  **LMX example · `curl_pushheader_bynum`**

  Save the address returned by `curl_pushheader_bynum` and check it before accessing the data.

  ```lm2
  @char: address := net\curl\curl_pushheader_bynum(h num)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation — source variants:** [http2.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=en#line-680) · [http2.c:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=en#line-3002)

  Source: [multi.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-511) · [LMX adapter: net.lm2:3277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3277)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_51bbd504ea7aa380).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_pushheader_bynum](https://curl.se/libcurl/c/curl_pushheader_bynum.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_slist_append`](../../docs/core_catalog/bindings/net.lm2#L3297)

  NAME curl_slist_append()

  **Upstream usage excerpt:**

  ```c
  curl = curl_easy_init();
  if(curl) {
    struct curl_slist *chunk = NULL;

    /* Remove a header curl would otherwise add by itself */
    chunk = curl_slist_append(chunk, "Accept:");

    /* Add a custom header */
    chunk = curl_slist_append(chunk, "Another: yes");

    /* Modify a header curl otherwise adds differently */
    chunk = curl_slist_append(chunk, "Host: example.com");

  ```

  Provide a local HTTP server or replace the localhost address in the source. Example license — curl; COPYING retained.

  **Call shape [`curl_slist_append`](../../docs/core_catalog/bindings/net.lm2#L3297):**

  ```lm2
  net\curl\curl_slist_append(input_list input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Appends a string to a linked list. If no list exists, it is created first.
  Returns the new list, after appending.

  curl_slist_append() appends a string to the linked list. It always returns
  the address of the first record, so that you can use this function as an
  initialization function as well as an append function. If you find this
  bothersome, then create a separate _init function and call it
  appropriately from within the program.

  </details>

  **C implementation:** [slist.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=en#line-85)

  Source: [slist.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=en#line-78) · [curl.h:2870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2870) · [LMX adapter: net.lm2:3289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3289)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_77ed6ee7f7815598).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_slist_append](https://curl.se/libcurl/c/curl_slist_append.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_slist_free_all`](../../docs/core_catalog/bindings/net.lm2#L3530)

  NAME curl_slist_free_all()

  **Upstream usage excerpt:**

  ```c

      /* always cleanup */
      curl_easy_cleanup(curl);

      /* free the custom headers */
      curl_slist_free_all(chunk);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Provide a local HTTP server or replace the localhost address in the source. Example license — curl; COPYING retained.

  **Call shape [`curl_slist_free_all`](../../docs/core_catalog/bindings/net.lm2#L3530):**

  ```lm2
  net\curl\curl_slist_free_all(input_list)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  free a previously built curl_slist.

  be nice and clean up resources

  </details>

  **C implementation:** [slist.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=en#line-124)

  Source: [slist.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=en#line-123) · [curl.h:2881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2881) · [LMX adapter: net.lm2:3525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3525)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_92dbb5fb8e17cde2).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_slist_free_all](https://curl.se/libcurl/c/curl_slist_free_all.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_unescape`](../../docs/core_catalog/bindings/net.lm2#L2527)

  the previous version

  **Call shape [`curl_unescape`](../../docs/core_catalog/bindings/net.lm2#L2527):**

  ```lm2
  net\curl\curl_unescape(input_string input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  for ABI-compatibility with previous versions

  </details>

  **C implementation:** [escape.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-42)

  Source: [escape.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-41) · [curl.h:2752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2752) · [LMX adapter: net.lm2:2512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2512)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_9c8f34182d0750e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_unescape](https://curl.se/libcurl/c/curl_unescape.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_url`](../../docs/core_catalog/bindings/net.lm2#L3335)

  curl_url() creates a new CURLU handle and returns a pointer to it. Must be freed with curl_url_cleanup().

  **Upstream usage excerpt:**

  ```c
  CURLcode result = curl_global_init(CURL_GLOBAL_ALL);
  if(result != CURLE_OK)
    return (int)result;

  /* init curl URL */
  urlp = curl_url();
  uc = curl_url_set(urlp, CURLUPART_URL,
                    "http://example.com/path/index.html", 0);

  if(uc) {
    fprintf(stderr, "curl_url_set() failed: %s", curl_url_strerror(uc));
    goto cleanup;
  }
  ```

  The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

  **Call shape [`curl_url`](../../docs/core_catalog/bindings/net.lm2#L3335):**

  ```lm2
  net\curl\curl_url()
  ```

  **C implementation:** [urlapi.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-1412)

  Source: [urlapi.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-110) · [LMX adapter: net.lm2:3329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3329) · [urlapi.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-114) · [LMX adapter: net.lm2:3329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3329)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c6d8a63c6aafabe5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url](https://curl.se/libcurl/c/curl_url.html) · [Repository: curl](https://github.com/curl/curl)

  <a id="scenario-more_systems_curl_url_parts"></a>
  **Change a URL path with correct escaping**

  Parse a URL containing a/../b, then replace its path with “/red blue”. curl stores URL components separately and escapes the space when setting the path.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_curl.lm2"

  MoreSystemsCurlUrlParts:
      return: int
      run:
          @net\curl\CURLU: url := net\curl\curl_url()
          Standard\assert(url != 0)
          Standard\assert(net\curl\curl_url_set(url CurlNative\CURLUPART_URL() "https://example.test/a/../b" 0) = CurlNative\CURLUE_OK())
          @char: text := 0
          Standard\assert(net\curl\curl_url_get(url CurlNative\CURLUPART_PATH() @text 0) = CurlNative\CURLUE_OK() && Standard\strcmp(text "/b") = 0)
          net\curl\curl_free(text)
          Standard\assert(net\curl\curl_url_set(url CurlNative\CURLUPART_PATH() "/red blue" CurlNative\CURLU_URLENCODE()) = CurlNative\CURLUE_OK())
          Standard\assert(net\curl\curl_url_get(url CurlNative\CURLUPART_URL() @text 0) = CurlNative\CURLUE_OK())
          Standard\assert(Standard\strcmp(text "https://example.test/red%20blue") = 0)
          net\curl\curl_free(text)
          Standard\assert(net\curl\curl_url_get(url CurlNative\CURLUPART_PATH() @text CurlNative\CURLU_URLDECODE()) = CurlNative\CURLUE_OK())
          Standard\assert(Standard\strcmp(text "/red blue") = 0)
          net\curl\curl_free(text)
          net\curl\curl_url_cleanup(url)
          Standard\puts("URL = https://example.test/red%20blue")
          return: 0
  ```

  The initial path normalizes to /b. The full URL becomes https://example.test/red%20blue, while requesting a decoded path returns “/red blue”.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_curl_url_parts.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_curl_url_parts.lm3&lang=en&ref=main#line-1)

- [`net\curl_url_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3476)

  curl_url_cleanup() frees the CURLU handle and related resources used for the URL parsing. It does not free strings previously returned with the URL API.

  **Upstream usage excerpt:**

  ```c
        fprintf(stderr, "curl_easy_perform() failed: %s\n",
                curl_easy_strerror(result));
    }

  cleanup:
    curl_url_cleanup(urlp);
    curl_easy_cleanup(curl);
    curl_global_cleanup();
    return (int)result;
  }
  ```

  The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

  **Call shape [`curl_url_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3476):**

  ```lm2
  net\curl\curl_url_cleanup(input_u)
  ```

  **C implementation:** [urlapi.c:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-1417)

  Source: [urlapi.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-116) · [LMX adapter: net.lm2:3470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3470) · [urlapi.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-121) · [LMX adapter: net.lm2:3470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3470)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_4c6a748e9b425ef1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_cleanup](https://curl.se/libcurl/c/curl_url_cleanup.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_url_dup`](../../docs/core_catalog/bindings/net.lm2#L3489)

  curl_url_dup() duplicates a CURLU handle and returns a new copy. The new handle must also be freed with curl_url_cleanup().

  **Call shape [`curl_url_dup`](../../docs/core_catalog/bindings/net.lm2#L3489):**

  ```lm2
  net\curl\curl_url_dup(input_in)
  ```

  **C implementation:** [urlapi.c:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-1434)

  Source: [urlapi.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-123) · [LMX adapter: net.lm2:3481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3481) · [urlapi.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-127) · [LMX adapter: net.lm2:3481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3481)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d77164632747734a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_dup](https://curl.se/libcurl/c/curl_url_dup.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_url_get`](../../docs/core_catalog/bindings/net.lm2#L3129)

  curl_url_get() extracts a specific part of the URL from a CURLU handle. Returns error code. The returned pointer MUST be freed with curl_free() afterwards.

  **Call shape [`curl_url_get`](../../docs/core_catalog/bindings/net.lm2#L3129):**

  ```lm2
  net\curl\curl_url_get(input_u input_what input_part input_flags)
  ```

  **C implementation:** [urlapi.c:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-1682)

  Source: [urlapi.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-129) · [LMX adapter: net.lm2:3115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3115) · [urlapi.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-134) · [LMX adapter: net.lm2:3115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_9361f87c1683fde4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_get](https://curl.se/libcurl/c/curl_url_get.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_url_set`](../../docs/core_catalog/bindings/net.lm2#L2838)

  curl_url_set() sets a specific part of the URL in a CURLU handle. Returns error code. The passed in string is copied. Passing a NULL instead of a part string, clears that part.

  **Upstream usage excerpt:**

  ```c
  if(result != CURLE_OK)
    return (int)result;

  /* init curl URL */
  urlp = curl_url();
  uc = curl_url_set(urlp, CURLUPART_URL,
                    "http://example.com/path/index.html", 0);

  if(uc) {
    fprintf(stderr, "curl_url_set() failed: %s", curl_url_strerror(uc));
    goto cleanup;
  }

  ```

  The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

  **Call shape [`curl_url_set`](../../docs/core_catalog/bindings/net.lm2#L2838):**

  ```lm2
  net\curl\curl_url_set(input_u input_what input_part input_flags)
  ```

  **C implementation:** [urlapi.c:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-2090)

  Source: [urlapi.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-137) · [LMX adapter: net.lm2:2825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2825) · [urlapi.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-142) · [LMX adapter: net.lm2:2825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2825)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f5e5d0ca05df4fe6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_set](https://curl.se/libcurl/c/curl_url_set.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_url_strerror`](../../docs/core_catalog/bindings/net.lm2#L2135)

  curl_url_strerror() turns a CURLUcode value into the equivalent human readable error string. This is useful for printing meaningful error messages.

  **Upstream usage excerpt:**

  ```c
  urlp = curl_url();
  uc = curl_url_set(urlp, CURLUPART_URL,
                    "http://example.com/path/index.html", 0);

  if(uc) {
    fprintf(stderr, "curl_url_set() failed: %s", curl_url_strerror(uc));
    goto cleanup;
  }

  /* get a curl handle */
  curl = curl_easy_init();
  if(curl) {
    /* set urlp to use as working URL */
  ```

  The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

  **Call shape [`curl_url_strerror`](../../docs/core_catalog/bindings/net.lm2#L2135):**

  ```lm2
  net\curl\curl_url_strerror(input_error)
  ```

  **C implementation:** [strerror.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=en#line-420)

  Source: [urlapi.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-145) · [LMX adapter: net.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2128) · [urlapi.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-150) · [LMX adapter: net.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f8fddac1b197a527).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_strerror](https://curl.se/libcurl/c/curl_url_strerror.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\pbuf_add_header`](../../docs/core_catalog/bindings/net.lm2#L22738)

  Adjusts the payload pointer to reveal headers in the payload.

  **Result:** non-zero on failure, zero on success.

  **Call shape [`pbuf_add_header`](../../docs/core_catalog/bindings/net.lm2#L22738):**

  ```lm2
  net\lwip\pbuf_add_header(input_p input_header_size_increment)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Adjusts the ->payload pointer so that space for a header
  appears in the pbuf payload.

  The ->payload, ->tot_len and ->len fields are adjusted.

  </details>

  **C implementation:** [pbuf.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-556)

  Source: [pbuf.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-535) · [pbuf.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-288) · [LMX adapter: net.lm2:22726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22726)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3673f12eb7816299).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:288 (lwip: pbuf_add_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-288) · [LMX adapter: net.lm2:22726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22726)

- [`net\pbuf_add_header_force`](../../docs/core_catalog/bindings/net.lm2#L22746)

  Same as `pbuf_add_header` but does not check if 'header_size > 0' is allowed. This is used internally only, to allow PBUF_REF for RX.

  **Call shape [`pbuf_add_header_force`](../../docs/core_catalog/bindings/net.lm2#L22746):**

  ```lm2
  net\lwip\pbuf_add_header_force(input_p input_header_size_increment)
  ```

  **C implementation:** [pbuf.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-566)

  Source: [pbuf.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-561) · [pbuf.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-289) · [LMX adapter: net.lm2:22726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22726)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f8a1dfc1fd2cd4bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:289 (lwip: pbuf_add_header_force)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-289) · [LMX adapter: net.lm2:22726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22726)

- [`net\pbuf_free_header`](../../docs/core_catalog/bindings/net.lm2#L22787)

  Similar to pbuf_header(-size) but de-refs header pbufs for (size >= p->len)

  **Result:** the new head pbuf

  **Call shape [`pbuf_free_header`](../../docs/core_catalog/bindings/net.lm2#L22787):**

  ```lm2
  net\lwip\pbuf_free_header(input_q input_size)
  ```

  **C implementation:** [pbuf.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-676)

  Source: [pbuf.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-666) · [pbuf.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-291) · [LMX adapter: net.lm2:22777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22777)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fa7f683291442755).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:291 (lwip: pbuf_free_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-291) · [LMX adapter: net.lm2:22777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22777)

- [`net\pbuf_header`](../../docs/core_catalog/bindings/net.lm2#L22712)

  Adjusts the payload pointer to hide or reveal headers in the payload.

  **Result:** non-zero on failure, zero on success.

  **Call shape [`pbuf_header`](../../docs/core_catalog/bindings/net.lm2#L22712):**

  ```lm2
  net\lwip\pbuf_header(input_p input_header_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Adjusts the ->payload pointer so that space for a header
  (dis)appears in the pbuf payload.

  The ->payload, ->tot_len and ->len fields are adjusted.

  </details>

  **C implementation:** [pbuf.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-651)

  Source: [pbuf.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-630) · [pbuf.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-286) · [LMX adapter: net.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22699)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_893076b6f59346b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:286 (lwip: pbuf_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-286) · [LMX adapter: net.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22699)

- [`net\pbuf_header_force`](../../docs/core_catalog/bindings/net.lm2#L22721)

  Same as pbuf_header but does not check if 'header_size > 0' is allowed. This is used internally only, to allow PBUF_REF for RX.

  **Call shape [`pbuf_header_force`](../../docs/core_catalog/bindings/net.lm2#L22721):**

  ```lm2
  net\lwip\pbuf_header_force(input_p input_header_size)
  ```

  **C implementation:** [pbuf.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-661)

  Source: [pbuf.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-656) · [pbuf.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-287) · [LMX adapter: net.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22699)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5c1d7fd536950af0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:287 (lwip: pbuf_header_force)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-287) · [LMX adapter: net.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22699)

- [`net\pbuf_remove_header`](../../docs/core_catalog/bindings/net.lm2#L22760)

  Adjusts the payload pointer to hide headers in the payload.

  **Result:** non-zero on failure, zero on success.

  **Call shape [`pbuf_remove_header`](../../docs/core_catalog/bindings/net.lm2#L22760):**

  ```lm2
  net\lwip\pbuf_remove_header(input_p input_header_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Adjusts the ->payload pointer so that space for a header
  disappears in the pbuf payload.

  The ->payload, ->tot_len and ->len fields are adjusted.

  </details>

  **C implementation:** [pbuf.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-587)

  Source: [pbuf.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-571) · [pbuf.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-290) · [LMX adapter: net.lm2:22750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22750)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3ad1a9c7b5b5781c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:290 (lwip: pbuf_remove_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-290) · [LMX adapter: net.lm2:22750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22750)

### Request bodies and multipart

Multipart parts specify data, field names and associated request-body headers.

| Arguments | Purpose and use |
| --- | --- |
| `curl`, `easy`, `mime`, `part`, `subparts`, `form`, `httppost`, `last_post` | Easy/curl selects the transfer; mime/form holds a multipart body, and part is one component. Formadd updates head httppost and tail last_post; subparts nests another MIME body. |
| `data`, `datasize`, `filename`, `name`, `mimetype`, `encoding` | Data is part content and datasize its byte length. Filedata reads filename; mime_filename sets the filename shown to the recipient. Name/mimetype/encoding sets the field name, MIME type, and encoding. |
| `readfunc`, `seekfunc`, `freefunc`, `append`, `arg`, `varargs` | Data_cb takes read, seek, and release callbacks with shared arg. Formget passes serialized chunks to append with arg. Formadd varargs supplies properties of the new part. |
| `headers`, `take_ownership` | Headers is the part-header list; take_ownership determines whether the MIME object frees it. |

- [`net\curl_easy_perform`](../../docs/core_catalog/bindings/net.lm2#L3383)

  curl_easy_perform() is the external interface that performs a blocking transfer as previously setup.

  **Upstream usage excerpt:**

  ```c
  curl_easy_setopt(curl, CURLOPT_URL, "http://postit.example.com/moo.cgi");
  /* Now specify the POST data */
  curl_easy_setopt(curl, CURLOPT_POSTFIELDS, "name=daniel&project=curl");

  /* Perform the request, result gets the return code */
  result = curl_easy_perform(curl);
  /* Check for errors */
  if(result != CURLE_OK)
    fprintf(stderr, "curl_easy_perform() failed: %s\n",
            curl_easy_strerror(result));

  /* always cleanup */
  curl_easy_cleanup(curl);
  ```

  Replace `postit.example.com` with the address of your POST handler. Example license — curl; COPYING retained.

  **Call shape [`curl_easy_perform`](../../docs/core_catalog/bindings/net.lm2#L3383):**

  ```lm2
  net\curl\curl_easy_perform(input_curl)
  ```

  **C implementation:** [easy.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-849)

  Source: [easy.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-845) · [easy.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-43) · [LMX adapter: net.lm2:3377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3377)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e6f36bbff10761af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_perform](https://curl.se/libcurl/c/curl_easy_perform.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_formadd`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d7429ac70a754f82)

  **Call form `curl_formadd`:** variadic arguments require a finite typed specialization; the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation — source variants:** [formdata.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-615) · [formdata.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-850)

  Source: [curl.h:2662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2662) · [LMX description: base_curl.lmx:216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-216)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d7429ac70a754f82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_formadd](https://curl.se/libcurl/c/curl_formadd.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_formfree`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ca5c02049f0b8508)

  curl_formfree() is an external function to free up a whole form post chain

  **Call form `curl_formfree`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation — source variants:** [formdata.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-671) · [formdata.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-867)

  Source: [formdata.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-667) · [curl.h:2698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2698) · [LMX description: base_curl.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ca5c02049f0b8508).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_formfree](https://curl.se/libcurl/c/curl_formfree.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_formget`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_5d96da4dee86cf7b)

  curl_formget() Serialize a curl_httppost struct. Returns 0 on success.

  **Call form `curl_formget`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation — source variants:** [formdata.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-633) · [formdata.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-858)

  Source: [formdata.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-626) · [curl.h:2688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2688) · [LMX description: base_curl.lmx:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-218)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_5d96da4dee86cf7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_formget](https://curl.se/libcurl/c/curl_formget.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_addpart`](../../docs/core_catalog/bindings/net.lm2#L3511)

  NAME curl_mime_addpart()

  **Call shape [`curl_mime_addpart`](../../docs/core_catalog/bindings/net.lm2#L3511):**

  ```lm2
  net\curl\curl_mime_addpart(input_mime)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Append a new empty part to the given mime context and return a handle to
  the created part.

  Create a mime part and append it to a mime handle's part list.

  </details>

  **C implementation — source variants:** [mime.c:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1278) · [mime.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2245)

  Source: [mime.c:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1277) · [curl.h:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2482) · [LMX adapter: net.lm2:3505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3505)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_9b1e48e1140819a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_addpart](https://curl.se/libcurl/c/curl_mime_addpart.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_data`](../../docs/core_catalog/bindings/net.lm2#L3206)

  NAME curl_mime_data()

  **Call shape [`curl_mime_data`](../../docs/core_catalog/bindings/net.lm2#L3206):**

  ```lm2
  net\curl\curl_mime_data(input_part input_data input_datasize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Set mime part data source from memory data,

  Set mime part content from memory data.

  </details>

  **C implementation — source variants:** [mime.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1337) · [mime.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2279)

  Source: [mime.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1336) · [curl.h:2530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2530) · [LMX adapter: net.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3195)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6cc3058b3d13ee35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_data](https://curl.se/libcurl/c/curl_mime_data.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_data_cb`](../../docs/core_catalog/bindings/net.lm2#L3229)

  NAME curl_mime_data_cb()

  **Call shape [`curl_mime_data_cb`](../../docs/core_catalog/bindings/net.lm2#L3229):**

  ```lm2
  net\curl\curl_mime_data_cb(input_part input_datasize input_readfunc input_seekfunc input_freefunc input_arg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Set mime part data source from callback function.

  Set mime part content from callback.

  </details>

  **C implementation — source variants:** [mime.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1479) · [mime.c:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2294)

  Source: [mime.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1478) · [curl.h:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2550) · [LMX adapter: net.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3211)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_91ae41d0baab0760).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_data_cb](https://curl.se/libcurl/c/curl_mime_data_cb.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_encoder`](../../docs/core_catalog/bindings/net.lm2#L3143)

  NAME curl_mime_encoder()

  **Call shape [`curl_mime_encoder`](../../docs/core_catalog/bindings/net.lm2#L3143):**

  ```lm2
  net\curl\curl_mime_encoder(input_part input_encoding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Set mime data transfer encoder.

  Set mime data transfer encoder.

  </details>

  **C implementation — source variants:** [mime.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1438) · [mime.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2272)

  Source: [mime.c:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1437) · [curl.h:2520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2520) · [LMX adapter: net.lm2:3134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3134)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_930fa55d6f440a7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_encoder](https://curl.se/libcurl/c/curl_mime_encoder.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_filedata`](../../docs/core_catalog/bindings/net.lm2#L3156)

  NAME curl_mime_filedata()

  **Call shape [`curl_mime_filedata`](../../docs/core_catalog/bindings/net.lm2#L3156):**

  ```lm2
  net\curl\curl_mime_filedata(input_part input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Set mime part data source from named file.

  Set mime part content from named local file.

  </details>

  **C implementation — source variants:** [mime.c:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1364) · [mime.c:2287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2287)

  Source: [mime.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1363) · [curl.h:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2540) · [LMX adapter: net.lm2:3147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_09ee675dbb504652).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_filedata](https://curl.se/libcurl/c/curl_mime_filedata.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_filename`](../../docs/core_catalog/bindings/net.lm2#L3164)

  NAME curl_mime_filename()

  **Call shape [`curl_mime_filename`](../../docs/core_catalog/bindings/net.lm2#L3164):**

  ```lm2
  net\curl\curl_mime_filename(input_part input_filename)
  ```

  <a id="worked-capi_702a710aae35a2f4"></a>
  **LMX example · `curl_mime_filename`**

  Collect the inputs of `curl_mime_filename` in one method description.

  ```lm2
  ReadCurlMimeFilename:
      @net\curl\curl_mimepart: part
      const: @char: filename
      return: net\curl\CURLcode
      run:
          return: net\curl\curl_mime_filename(part filename)
  ```

  Calling `run` yields a `CURLcode` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Set mime part remote filename.

  Set mime part remote filename.

  </details>

  **C implementation — source variants:** [mime.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1320) · [mime.c:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2258)

  Source: [mime.c:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1319) · [curl.h:2501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2501) · [LMX adapter: net.lm2:3147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_702a710aae35a2f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_filename](https://curl.se/libcurl/c/curl_mime_filename.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_free`](../../docs/core_catalog/bindings/net.lm2#L3520)

  NAME curl_mime_free()

  **Call shape [`curl_mime_free`](../../docs/core_catalog/bindings/net.lm2#L3520):**

  ```lm2
  net\curl\curl_mime_free(input_mime)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  release a mime handle and its substructures.

  Non-recursively delete a mime handle and its parts.

  </details>

  **C implementation — source variants:** [mime.c:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1094) · [mime.c:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2240)

  Source: [mime.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1093) · [curl.h:2473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2473) · [LMX adapter: net.lm2:3515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3515)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b481787d032f339a).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_free](https://curl.se/libcurl/c/curl_mime_free.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_headers`](../../docs/core_catalog/bindings/net.lm2#L3259)

  NAME curl_mime_headers()

  **Call shape [`curl_mime_headers`](../../docs/core_catalog/bindings/net.lm2#L3259):**

  ```lm2
  net\curl\curl_mime_headers(input_part input_headers input_take_ownership)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Set mime part headers.

  Set mime part headers.

  </details>

  **C implementation — source variants:** [mime.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1461) · [mime.c:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2316)

  Source: [mime.c:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1460) · [curl.h:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2573) · [LMX adapter: net.lm2:3248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3248)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_830f31febd312f8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_headers](https://curl.se/libcurl/c/curl_mime_headers.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_init`](../../docs/core_catalog/bindings/net.lm2#L3424)

  NAME curl_mime_init()

  **Call shape [`curl_mime_init`](../../docs/core_catalog/bindings/net.lm2#L3424):**

  ```lm2
  net\curl\curl_mime_init(input_easy)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Create a mime context and return its handle. The easy parameter is the
  target handle.

  Mime not compiled in: define stubs for externally-referenced functions.

  </details>

  **C implementation — source variants:** [mime.c:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1246) · [mime.c:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2234)

  Source: [mime.c:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2233) · [curl.h:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2463) · [LMX adapter: net.lm2:3418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3418)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_3632f1ce8af6a479).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_init](https://curl.se/libcurl/c/curl_mime_init.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_name`](../../docs/core_catalog/bindings/net.lm2#L3190)

  NAME curl_mime_name()

  **Call shape [`curl_mime_name`](../../docs/core_catalog/bindings/net.lm2#L3190):**

  ```lm2
  net\curl\curl_mime_name(input_part input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Set mime/form part name.

  Set mime part name.

  </details>

  **C implementation — source variants:** [mime.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1303) · [mime.c:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2251)

  Source: [mime.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1302) · [curl.h:2492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2492) · [LMX adapter: net.lm2:3181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3181)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e64a5792f2125256).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_name](https://curl.se/libcurl/c/curl_mime_name.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_subparts`](../../docs/core_catalog/bindings/net.lm2#L3243)

  NAME curl_mime_subparts()

  **Call shape [`curl_mime_subparts`](../../docs/core_catalog/bindings/net.lm2#L3243):**

  ```lm2
  net\curl\curl_mime_subparts(input_part input_subparts)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Set mime part data source from subparts.

  </details>

  **C implementation — source variants:** [mime.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1553) · [mime.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2309)

  Source: [curl.h:2564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2564) · [LMX adapter: net.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3234) · [curl.h:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2571) · [LMX adapter: net.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3234)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_af47510b16345f1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_subparts](https://curl.se/libcurl/c/curl_mime_subparts.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_type`](../../docs/core_catalog/bindings/net.lm2#L3177)

  NAME curl_mime_type()

  **Call shape [`curl_mime_type`](../../docs/core_catalog/bindings/net.lm2#L3177):**

  ```lm2
  net\curl\curl_mime_type(input_part input_mimetype)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Set mime part type.

  Set mime part type.

  </details>

  **C implementation — source variants:** [mime.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1412) · [mime.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2265)

  Source: [mime.c:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1411) · [curl.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2511) · [LMX adapter: net.lm2:3168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3168)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_09eb18e37e6575a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_type](https://curl.se/libcurl/c/curl_mime_type.html) · [Repository: curl](https://github.com/curl/curl)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`p` is memory returned by a libcurl allocation-producing function; curl_free releases that allocation.

- [`net\curl_free`](../../docs/core_catalog/bindings/net.lm2#L3362)

  NAME curl_free()

  **Call shape [`curl_free`](../../docs/core_catalog/bindings/net.lm2#L3362):**

  ```lm2
  net\curl\curl_free(input_p)
  ```

  <a id="worked-capi_570104005b07b024"></a>
  **LMX example · `curl_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      net\curl\curl_free(p)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `curl_free`.

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Provided for de-allocation in the same translation unit that did the
  allocation. Added in libcurl 7.10

  For operating systems/environments that use different malloc/free
  systems for the app and for this library, we provide a free that uses
  the library's memory system

  </details>

  **C implementation:** [escape.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-339)

  Source: [escape.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-336) · [curl.h:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2756) · [LMX adapter: net.lm2:3357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3357)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_570104005b07b024).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_free](https://curl.se/libcurl/c/curl_free.html) · [Repository: curl](https://github.com/curl/curl)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `flags`, `m`, `f`, `r`, `s`, `c` | Flags selects global subsystems. Init_mem takes malloc/free/realloc/strdup/calloc callbacks in m/f/r/s/c. |
| `id`, `name`, `avail` | Sslset selects a TLS backend by id or name; avail returns the available backends. |
| `config`, `stamp` | Config selects trace categories. Stamp identifies the version-information structure requested by version_info. |

- [`net\curl_global_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3352)

  NAME curl_global_cleanup()

  **Upstream usage excerpt:**

  ```c
                curl_easy_strerror(result));

      /* always cleanup */
      curl_easy_cleanup(curl);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Replace `postit.example.com` with the address of your POST handler. Example license — curl; COPYING retained.

  **Call shape [`curl_global_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3352):**

  ```lm2
  net\curl\curl_global_cleanup()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  curl_global_cleanup() should be invoked exactly once for each application
  that uses libcurl

  curl_global_cleanup() globally cleanups curl.

  </details>

  **C implementation:** [easy.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-289)

  Source: [easy.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-286) · [curl.h:2799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2799) · [LMX adapter: net.lm2:3347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_393d7668044fb391).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_cleanup](https://curl.se/libcurl/c/curl_global_cleanup.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_global_init`](../../docs/core_catalog/bindings/net.lm2#L2481)

  NAME curl_global_init()

  **Upstream usage excerpt:**

  ```c
  {
    CURL *curl;
    CURLcode result;

    /* In Windows, this inits the Winsock stuff */
    result = curl_global_init(CURL_GLOBAL_ALL);
    if(result != CURLE_OK)
      return (int)result;

    /* get a curl handle */
    curl = curl_easy_init();
    if(curl) {
      /* First set the URL that is about to receive our POST. This URL can
  ```

  Replace `postit.example.com` with the address of your POST handler. Example license — curl; COPYING retained.

  **Call shape [`curl_global_init`](../../docs/core_catalog/bindings/net.lm2#L2481):**

  ```lm2
  net\curl\curl_global_init(input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  curl_global_init() should be invoked exactly once for each application that
  uses libcurl and before any call of other libcurl functions.

  This function is thread-safe if CURL_VERSION_THREADSAFE is set in the
  curl_version_info_data.features flag (fetch by curl_version_info()).

  curl_global_init() globally initializes curl given a bitwise set of the
  different features of what to initialize.

  </details>

  **C implementation:** [easy.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-233)

  Source: [easy.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-229) · [curl.h:2766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2766) · [LMX adapter: net.lm2:2475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2475)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_0f3b55fc07f96b64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_init](https://curl.se/libcurl/c/curl_global_init.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_global_init_mem`](../../docs/core_catalog/bindings/net.lm2#L2615)

  NAME curl_global_init_mem()

  **Call shape [`curl_global_init_mem`](../../docs/core_catalog/bindings/net.lm2#L2615):**

  ```lm2
  net\curl\curl_global_init_mem(input_flags input_m input_f input_r input_s input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  curl_global_init() or curl_global_init_mem() should be invoked exactly once
  for each application that uses libcurl. This function can be used to
  initialize libcurl and set user defined memory management callback
  functions. Users can implement memory management routines to check for
  memory leaks, check for misuse of the curl library etc. User registered
  callback routines is invoked by this library instead of the system
  memory management routines like malloc, free etc.

  curl_global_init_mem() globally initializes curl and also registers the
  user provided callback routines.

  </details>

  **C implementation:** [easy.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-249)

  Source: [easy.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-245) · [curl.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2779) · [LMX adapter: net.lm2:2599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2599)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_963668ef3b257294).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_init_mem](https://curl.se/libcurl/c/curl_global_init_mem.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_global_sslset`](../../docs/core_catalog/bindings/net.lm2#L2594)

  curl_global_sslset() globally initializes the SSL backend to use.

  **Call shape [`curl_global_sslset`](../../docs/core_catalog/bindings/net.lm2#L2594):**

  ```lm2
  net\curl\curl_global_sslset(input_id input_name input_avail)
  ```

  **C implementation:** [easy.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-350)

  Source: [easy.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-347) · [curl.h:2867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2867) · [LMX adapter: net.lm2:2584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2584)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_a4f0df4269109bcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_sslset](https://curl.se/libcurl/c/curl_global_sslset.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_global_trace`](../../docs/core_catalog/bindings/net.lm2#L2236)

  NAME curl_global_trace()

  **Call shape [`curl_global_trace`](../../docs/core_catalog/bindings/net.lm2#L2236):**

  ```lm2
  net\curl\curl_global_trace(input_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  curl_global_trace() can be invoked at application start to
  configure which components in curl should participate in tracing.

  This function is thread-safe if CURL_VERSION_THREADSAFE is set in the
  curl_version_info_data.features flag (fetch by curl_version_info()).

  curl_global_trace() globally initializes curl logging.

  </details>

  **C implementation:** [easy.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-330)

  Source: [easy.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-327) · [curl.h:2809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2809) · [LMX adapter: net.lm2:2230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2230)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_9b1e58ae188d4e29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_trace](https://curl.se/libcurl/c/curl_global_trace.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_version`](../../docs/core_catalog/bindings/net.lm2#L3344)

  NAME curl_version()

  **Call shape [`curl_version`](../../docs/core_catalog/bindings/net.lm2#L3344):**

  ```lm2
  net\curl\curl_version()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Returns a static ASCII string of the libcurl version.

  curl_version() returns a pointer to a static buffer.

  It is implemented to work multi-threaded by making sure repeated invokes
  generate the exact same string and never write any temporary data like
  zeros in the data.

  </details>

  **C implementation:** [version.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=en#line-140)

  Source: [version.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=en#line-130) · [curl.h:2710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2710) · [LMX adapter: net.lm2:3338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3338)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_73b66e32017748d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_version](https://curl.se/libcurl/c/curl_version.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_version_info`](../../docs/core_catalog/bindings/net.lm2#L2215)

  NAME curl_version_info()

  **Call shape [`curl_version_info`](../../docs/core_catalog/bindings/net.lm2#L2215):**

  ```lm2
  net\curl\curl_version_info(input_stamp)
  ```

  <a id="worked-capi_8de366afb6fc7876"></a>
  **LMX example · `curl_version_info`**

  Save the address returned by `curl_version_info` and check it before accessing the data.

  ```lm2
  @net\curl\curl_version_info_data: address := net\curl\curl_version_info(stamp)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  This function returns a pointer to a static copy of the version info
  struct. See above.

  </details>

  **C implementation:** [version.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=en#line-574)

  Source: [curl.h:3241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3241) · [LMX adapter: net.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2209) · [curl.h:3249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3249) · [LMX adapter: net.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2209)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_8de366afb6fc7876).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_version_info](https://curl.se/libcurl/c/curl_version_info.html) · [Repository: curl](https://github.com/curl/curl)

### Multiple transfers: multi

Multi combines transfers and reports socket, timer and completion work.

| Arguments | Purpose and use |
| --- | --- |
| `m`, `curl`, `option`, `varargs`, `info`, `pvalue`, `notification`, `error` | M manages easy handles curl. Option selects a setopt input; info selects the metric written into pvalue. Notification selects notifications; error is an error code. |
| `sockfd`, `sockp`, `s`, `ev_bitmask` | Assign associates sockp with socket sockfd. Socket_action takes socket s and readiness mask ev_bitmask. |
| `read_fd_set`, `write_fd_set`, `exc_fd_set`, `max_fd`, `running_handles`, `msgs_in_queue` | Fdset fills waiting sets and max_fd. Running_handles receives the number of unfinished transfers; msgs_in_queue receives the messages remaining after info_read. |
| `extra_fds`, `extra_nfds`, `timeout_ms`, `ret` | Poll/wait includes extra_nfds extra descriptors in extra_fds, waits up to timeout_ms milliseconds, and returns the ready count through ret. Multi_timeout writes the recommended delay to timeout_ms. |
| `ufds`, `size`, `fd_count` | Waitfds fills ufds with capacity size entries; fd_count reports the required descriptor count. |

- [`net\curl_multi_add_handle`](../../docs/core_catalog/bindings/net.lm2#L2677)

  Name: curl_multi_add_handle()

  **Result:** CURLMcode type, general multi error code.

  **Upstream usage excerpt:**

  ```c
  /* init a multi stack */
  multi = curl_multi_init();
  if(multi) {

    /* add the individual transfers */
    curl_multi_add_handle(multi, curl);

    do {
      CURLMcode mresult = curl_multi_perform(multi, &still_running);

      if(!mresult)
        /* wait for activity, timeout or "nothing" */
        mresult = curl_multi_poll(multi, NULL, 0, 1000, NULL);
  ```

  The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

  **Call shape [`curl_multi_add_handle`](../../docs/core_catalog/bindings/net.lm2#L2677):**

  ```lm2
  net\curl\curl_multi_add_handle(input_m input_curl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc:    add a standard curl handle to the multi stack

  </details>

  **C implementation:** [multi.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-573)

  Source: [multi.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-128) · [LMX adapter: net.lm2:2668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2668) · [multi.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-135) · [LMX adapter: net.lm2:2668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2668)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6221abd410beecac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_add_handle](https://curl.se/libcurl/c/curl_multi_add_handle.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_assign`](../../docs/core_catalog/bindings/net.lm2#L2663)

  Name: curl_multi_assign()

  **Result:** CURLM error code.

  **Call shape [`curl_multi_assign`](../../docs/core_catalog/bindings/net.lm2#L2663):**

  ```lm2
  net\curl\curl_multi_assign(input_m input_sockfd input_sockp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc:    This function sets an association in the multi handle between the
  given socket and a private pointer of the application. This is
  (only) useful for curl_multi_socket uses.

  </details>

  **C implementation:** [multi.c:3835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3835)

  Source: [multi.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-441) · [LMX adapter: net.lm2:2652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2652) · [multi.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-450) · [LMX adapter: net.lm2:2652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cb05bf14aa944f2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_assign](https://curl.se/libcurl/c/curl_multi_assign.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3436)

  Name: curl_multi_cleanup()

  **Result:** CURLMcode type, general multi error code.

  **Upstream usage excerpt:**

  ```c

      } while(still_running);

      curl_multi_remove_handle(multi, curl);

      curl_multi_cleanup(multi);
    }

    curl_easy_cleanup(curl);
  }

  curl_global_cleanup();

  ```

  The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

  **Call shape [`curl_multi_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3436):**

  ```lm2
  net\curl\curl_multi_cleanup(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc:    Cleans up and removes a whole multi stack. It does not free or
  touch any individual easy handles in any way. We need to define
  in what state those handles are going to be if this function is
  called in the middle of a transfer.

  </details>

  **C implementation:** [multi.c:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-2984)

  Source: [multi.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-219) · [LMX adapter: net.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3429) · [multi.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-229) · [LMX adapter: net.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3429)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2b628589caaae459).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_cleanup](https://curl.se/libcurl/c/curl_multi_cleanup.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_fdset`](../../docs/core_catalog/bindings/net.lm2#L2706)

  Name: curl_multi_fdset()

  **Result:** CURLMcode type, general multi error code.

  **Call shape [`curl_multi_fdset`](../../docs/core_catalog/bindings/net.lm2#L2706):**

  ```lm2
  net\curl\curl_multi_fdset(input_m input_read_fd_set input_write_fd_set input_exc_fd_set input_max_fd)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc:    Ask curl for its fd_set sets. The app can use these to select() or
  poll() on. We want curl_multi_perform() called as soon as one of
  them are ready.

  </details>

  **C implementation:** [multi.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1240)

  Source: [multi.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-148) · [LMX adapter: net.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2690) · [multi.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-157) · [LMX adapter: net.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2690)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6894d80b99b9bf51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_fdset](https://curl.se/libcurl/c/curl_multi_fdset.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_get_handles`](../../docs/core_catalog/bindings/net.lm2#L3454)

  Name: curl_multi_get_handles()

  **Result:** NULL on failure, otherwise a CURL **array pointer

  **Call shape [`curl_multi_get_handles`](../../docs/core_catalog/bindings/net.lm2#L3454):**

  ```lm2
  net\curl\curl_multi_get_handles(input_m)
  ```

  <a id="worked-capi_8a04cab82b5f6cf5"></a>
  **LMX example · `curl_multi_get_handles`**

  Save the address returned by `curl_multi_get_handles` and check it before accessing the data.

  ```lm2
  @@net\curl\CURL: address := net\curl\curl_multi_get_handles(m)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Desc:    Returns an allocated array holding all handles currently added to
  the multi handle. Marks the final entry with a NULL pointer. If
  there is no easy handle added to the multi handle, this function
  returns an array with the first entry as a NULL pointer.

  </details>

  **C implementation:** [multi.c:3916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3916)

  Source: [multi.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-453) · [LMX adapter: net.lm2:3447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3447) · [multi.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-463) · [LMX adapter: net.lm2:3447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3447)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_8a04cab82b5f6cf5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_get_handles](https://curl.se/libcurl/c/curl_multi_get_handles.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_get_offt`](../../docs/core_catalog/bindings/net.lm2#L2631)

  Name: curl_multi_get_offt()

  **Result:** CULRM_OK or error when value could not be obtained.

  **Call shape [`curl_multi_get_offt`](../../docs/core_catalog/bindings/net.lm2#L2631):**

  ```lm2
  net\curl\curl_multi_get_offt(input_m input_info input_pvalue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc:    Retrieves a numeric value for the `CURLMINFO_*` enums.

  </details>

  **C implementation:** [multi.c:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3946)

  Source: [multi.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-485) · [LMX adapter: net.lm2:2620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2620) · [multi.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-492) · [LMX adapter: net.lm2:2620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2620)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_76cacf19caab702f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_get_offt](https://curl.se/libcurl/c/curl_multi_get_offt.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_info_read`](../../docs/core_catalog/bindings/net.lm2#L2721)

  Name: curl_multi_info_read()

  **Result:** A pointer to a filled-in struct, or NULL if it failed or ran out
  of structs. It also writes the number of messages left in the
  queue (after this read) in the integer the second argument points
  to.

  **Call shape [`curl_multi_info_read`](../../docs/core_catalog/bindings/net.lm2#L2721):**

  ```lm2
  net\curl\curl_multi_info_read(input_m input_msgs_in_queue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc:    Ask the multi handle if there is any messages/informationals from
  the individual transfers. Messages include informationals such as
  error code from the transfer or the fact that a transfer is
  completed. More details on these should be written down as well.

  Repeated calls to this function return a new struct each time,
  until a special "end of msgs" struct is returned as a signal that
  there is no more to get at this point.

  The data the returned pointer points to does not survive calling
  curl_multi_cleanup().

  The 'CURLMsg' struct is meant to be simple and only contain basic
  information. If more involved information is wanted, we provide
  the particular "transfer handle" in that struct and that
  should/could/would be used in subsequent curl_easy_getinfo() calls
  (or similar). The point being that we must never expose complex
  structs to applications, as then we undoubtably get backwards
  compatibility problems in the future.

  curl_multi_info_read()

  This function is the primary way for a multi/multi_socket application to
  figure out if a transfer has ended.

  </details>

  **C implementation:** [multi.c:3094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3094)

  Source: [multi.c:3087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3087) · [multi.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-231) · [LMX adapter: net.lm2:2711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2711)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_4f4cb555673f7a53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_info_read](https://curl.se/libcurl/c/curl_multi_info_read.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_init`](../../docs/core_catalog/bindings/net.lm2#L3318)

  Name: curl_multi_init()

  **Result:** a new CURLM handle to use in all 'curl_multi' functions.

  **Upstream usage excerpt:**

  ```c

  /* set the options (I left out a few, you get the point anyway) */
  curl_easy_setopt(curl, CURLOPT_URL, "https://www.example.com/");

  /* init a multi stack */
  multi = curl_multi_init();
  if(multi) {

    /* add the individual transfers */
    curl_multi_add_handle(multi, curl);

    do {
      CURLMcode mresult = curl_multi_perform(multi, &still_running);
  ```

  The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

  **Call shape [`curl_multi_init`](../../docs/core_catalog/bindings/net.lm2#L3318):**

  ```lm2
  net\curl\curl_multi_init()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc:    initialize multi-style curl usage

  </details>

  **C implementation:** [multi.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-377)

  Source: [multi.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-119) · [LMX adapter: net.lm2:3311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3311) · [multi.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-126) · [LMX adapter: net.lm2:3311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3311)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_75f95689eb694736).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_init](https://curl.se/libcurl/c/curl_multi_init.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_notify_disable`](../../docs/core_catalog/bindings/net.lm2#L2814)

  **Call shape [`curl_multi_notify_disable`](../../docs/core_catalog/bindings/net.lm2#L2814):**

  ```lm2
  net\curl\curl_multi_notify_disable(input_m input_notification)
  ```

  **C implementation:** [multi.c:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-4226)

  Source: [multi.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-551) · [LMX adapter: net.lm2:2807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2807)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cbe9e8522921dcf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_notify_disable](https://curl.se/libcurl/c/curl_multi_notify_disable.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_notify_enable`](../../docs/core_catalog/bindings/net.lm2#L2820)

  **Call shape [`curl_multi_notify_enable`](../../docs/core_catalog/bindings/net.lm2#L2820):**

  ```lm2
  net\curl\curl_multi_notify_enable(input_m input_notification)
  ```

  **C implementation:** [multi.c:4214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-4214)

  Source: [multi.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-554) · [LMX adapter: net.lm2:2807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2807)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c0f53e28574d6bb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_notify_enable](https://curl.se/libcurl/c/curl_multi_notify_enable.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_perform`](../../docs/core_catalog/bindings/net.lm2#L2735)

  Name: curl_multi_perform()

  **Result:** CURLMcode type, general multi error code. *NOTE* that this only
  returns errors etc regarding the whole multi stack. There might
  still have occurred problems on individual transfers even when
  this returns OK.

  **Upstream usage excerpt:**

  ```c

  /* add the individual transfers */
  curl_multi_add_handle(multi, curl);

  do {
    CURLMcode mresult = curl_multi_perform(multi, &still_running);

    if(!mresult)
      /* wait for activity, timeout or "nothing" */
      mresult = curl_multi_poll(multi, NULL, 0, 1000, NULL);

    if(mresult) {
      fprintf(stderr, "curl_multi_poll() failed, code %d.\n",
  ```

  The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

  **Call shape [`curl_multi_perform`](../../docs/core_catalog/bindings/net.lm2#L2735):**

  ```lm2
  net\curl\curl_multi_perform(input_m input_running_handles)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc: When the app thinks there is data available for curl it calls this
  function to read/write whatever there is right now. This returns
  as soon as the reads and writes are done. This function does not
  require that there actually is data available for reading or that
  data can be written, it can be called. It returns the number of
  handles that still transfer data in the second argument's
  integer-pointer.

  </details>

  **C implementation:** [multi.c:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-2972)

  Source: [multi.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-200) · [LMX adapter: net.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2725) · [multi.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-216) · [LMX adapter: net.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2725)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_eaefb387b512de84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_perform](https://curl.se/libcurl/c/curl_multi_perform.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_poll`](../../docs/core_catalog/bindings/net.lm2#L2790)

  Name: curl_multi_poll()

  **Result:** CURLMcode type, general multi error code.

  **Upstream usage excerpt:**

  ```c
  do {
    CURLMcode mresult = curl_multi_perform(multi, &still_running);

    if(!mresult)
      /* wait for activity, timeout or "nothing" */
      mresult = curl_multi_poll(multi, NULL, 0, 1000, NULL);

    if(mresult) {
      fprintf(stderr, "curl_multi_poll() failed, code %d.\n",
              (int)mresult);
      break;
    }

  ```

  The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

  **Call shape [`curl_multi_poll`](../../docs/core_catalog/bindings/net.lm2#L2790):**

  ```lm2
  net\curl\curl_multi_poll(input_m input_extra_fds input_extra_nfds input_timeout_ms input_ret)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc:     Poll on all fds within a CURLM set as well as any
  additional fds passed to the function.

  </details>

  **C implementation:** [multi.c:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1660)

  Source: [multi.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-177) · [LMX adapter: net.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2774) · [multi.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-185) · [LMX adapter: net.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2774)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d0627e579b718477).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_poll](https://curl.se/libcurl/c/curl_multi_poll.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_remove_handle`](../../docs/core_catalog/bindings/net.lm2#L2685)

  Name: curl_multi_remove_handle()

  **Result:** CURLMcode type, general multi error code.

  **Upstream usage excerpt:**

  ```c
          break;
        }

      } while(still_running);

      curl_multi_remove_handle(multi, curl);

      curl_multi_cleanup(multi);
    }

    curl_easy_cleanup(curl);
  }

  ```

  The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

  **Call shape [`curl_multi_remove_handle`](../../docs/core_catalog/bindings/net.lm2#L2685):**

  ```lm2
  net\curl\curl_multi_remove_handle(input_m input_curl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc:    removes a curl handle from the multi stack again

  </details>

  **C implementation:** [multi.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-884)

  Source: [multi.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-138) · [LMX adapter: net.lm2:2668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2668) · [multi.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-145) · [LMX adapter: net.lm2:2668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2668)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_834406933edd29b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_remove_handle](https://curl.se/libcurl/c/curl_multi_remove_handle.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_setopt`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e68ae901e3f85f95)

  Name: curl_multi_setopt()

  **Result:** CURLM error code.

  **Call form `curl_multi_setopt`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  Desc:    Sets options for the multi handle.

  </details>

  **C implementation:** [multi.c:3330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

  Source: [multi.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-431) · [LMX description: base_curl.lmx:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-264) · [multi.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-438) · [LMX description: base_curl.lmx:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-264)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e68ae901e3f85f95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_setopt](https://curl.se/libcurl/c/curl_multi_setopt.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_socket`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_dcd9e803d8780000)

  we define curl_multi_socket() in the public multi.h header

  **Call form `curl_multi_socket`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [multi.c:3464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3464)

  Source: [multi.c:3461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3461) · [multi.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-317) · [LMX description: base_curl.lmx:266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-266)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_dcd9e803d8780000).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_socket](https://curl.se/libcurl/c/curl_multi_socket.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_socket_action`](../../docs/core_catalog/bindings/net.lm2#L2647)

  **Call shape [`curl_multi_socket_action`](../../docs/core_catalog/bindings/net.lm2#L2647):**

  ```lm2
  net\curl\curl_multi_socket_action(input_m input_s input_ev_bitmask input_running_handles)
  ```

  **C implementation:** [multi.c:3476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3476)

  Source: [multi.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-319) · [LMX adapter: net.lm2:2636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2636)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_522636ed3c383508).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_socket_action](https://curl.se/libcurl/c/curl_multi_socket_action.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_socket_all`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2f751f4889c267db)

  **Call form `curl_multi_socket_all`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [multi.c:3489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3489)

  Source: [multi.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-325) · [LMX description: base_curl.lmx:269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-269)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2f751f4889c267db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_socket_all](https://curl.se/libcurl/c/curl_multi_socket_all.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_strerror`](../../docs/core_catalog/bindings/net.lm2#L2004)

  Name: curl_multi_strerror()

  **Result:** A pointer to a null-terminated error message.

  **Call shape [`curl_multi_strerror`](../../docs/core_catalog/bindings/net.lm2#L2004):**

  ```lm2
  net\curl\curl_multi_strerror(input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc:    The curl_multi_strerror function may be used to turn a CURLMcode
  value into the equivalent human readable error string. This is
  useful for printing meaningful error messages.

  </details>

  **C implementation:** [strerror.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=en#line-326)

  Source: [multi.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-262) · [LMX adapter: net.lm2:1997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1997) · [multi.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-271) · [LMX adapter: net.lm2:1997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1997)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_27f1032fcae3c447).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_strerror](https://curl.se/libcurl/c/curl_multi_strerror.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_timeout`](../../docs/core_catalog/bindings/net.lm2#L2750)

  Name: curl_multi_timeout()

  **Result:** CURLM error code.

  **Call shape [`curl_multi_timeout`](../../docs/core_catalog/bindings/net.lm2#L2750):**

  ```lm2
  net\curl\curl_multi_timeout(input_m input_timeout_ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc:    Returns the maximum number of milliseconds the app is allowed to
  wait before curl_multi_socket() or curl_multi_perform() must be
  called (to allow libcurl's timed events to take place).

  </details>

  **C implementation:** [multi.c:3562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3562)

  Source: [multi.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-334) · [LMX adapter: net.lm2:2740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2740) · [multi.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-343) · [LMX adapter: net.lm2:2740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2740)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_5ce1f93c1fee37d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_timeout](https://curl.se/libcurl/c/curl_multi_timeout.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_wait`](../../docs/core_catalog/bindings/net.lm2#L2802)

  Name: curl_multi_wait()

  **Result:** CURLMcode type, general multi error code.

  **Call shape [`curl_multi_wait`](../../docs/core_catalog/bindings/net.lm2#L2802):**

  ```lm2
  net\curl\curl_multi_wait(input_m input_extra_fds input_extra_nfds input_timeout_ms input_ret)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc:     Poll on all fds within a CURLM set as well as any
  additional fds passed to the function.

  </details>

  **C implementation:** [multi.c:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1644)

  Source: [multi.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-163) · [LMX adapter: net.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2774) · [multi.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-171) · [LMX adapter: net.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2774)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ba9e42482d3e61cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_wait](https://curl.se/libcurl/c/curl_multi_wait.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_waitfds`](../../docs/core_catalog/bindings/net.lm2#L2769)

  Name: curl_multi_waitfds()

  **Result:** CURLMcode type, general multi error code.

  **Call shape [`curl_multi_waitfds`](../../docs/core_catalog/bindings/net.lm2#L2769):**

  ```lm2
  net\curl\curl_multi_waitfds(input_m input_ufds input_size input_fd_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc:    Ask curl for fds for polling. The app can use these to poll on.
  We want curl_multi_perform() called as soon as one of them are
  ready. Passing zero size allows to get a number of fds.

  </details>

  **C implementation:** [multi.c:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1295)

  Source: [multi.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-522) · [LMX adapter: net.lm2:2755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2755) · [multi.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-531) · [LMX adapter: net.lm2:2755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2755)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b5834e5ab3ef66e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_waitfds](https://curl.se/libcurl/c/curl_multi_waitfds.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_wakeup`](../../docs/core_catalog/bindings/net.lm2#L3443)

  Name: curl_multi_wakeup()

  **Result:** CURLMcode type, general multi error code.

  **Call shape [`curl_multi_wakeup`](../../docs/core_catalog/bindings/net.lm2#L3443):**

  ```lm2
  net\curl\curl_multi_wakeup(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Desc:     wakes up a sleeping curl_multi_poll call.

  </details>

  **C implementation:** [multi.c:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1676)

  Source: [multi.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-191) · [LMX adapter: net.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3429) · [multi.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-198) · [LMX adapter: net.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3429)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_469c91b150b07d33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_wakeup](https://curl.se/libcurl/c/curl_multi_wakeup.html) · [Repository: curl](https://github.com/curl/curl)

### Shared transfer data

A share object shares selected data between transfers and specifies locking callbacks.

`sh`, `option`, `varargs`, `error` — Sh holds shared transfer data. Option selects shared data or a locking callback and determines its additional argument. Error selects an error description.

- [`net\curl_share_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3465)

  **Call shape [`curl_share_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3465):**

  ```lm2
  net\curl\curl_share_cleanup(input_sh)
  ```

  **C implementation:** [curl_share.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=en#line-359)

  Source: [curl.h:3111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3111) · [LMX adapter: net.lm2:3459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3459)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_688125b227f6fc79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_share_cleanup](https://curl.se/libcurl/c/curl_share_cleanup.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_share_init`](../../docs/core_catalog/bindings/net.lm2#L3326)

  **Call shape [`curl_share_init`](../../docs/core_catalog/bindings/net.lm2#L3326):**

  ```lm2
  net\curl\curl_share_init()
  ```

  **C implementation:** [curl_share.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=en#line-71)

  Source: [curl.h:3109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3109) · [LMX adapter: net.lm2:3321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3321)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d160282d49209f43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_share_init](https://curl.se/libcurl/c/curl_share_init.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_share_setopt`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_81698f100422a8a8)

  **Call form `curl_share_setopt`:** variadic arguments require a finite typed specialization

  **C implementation:** [curl_share.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=en#line-194)

  Source: [curl.h:3110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3110) · [LMX description: base_curl.lmx:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-294)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_81698f100422a8a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_share_setopt](https://curl.se/libcurl/c/curl_share_setopt.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_share_strerror`](../../docs/core_catalog/bindings/net.lm2#L2075)

  NAME curl_share_strerror()

  **Call shape [`curl_share_strerror`](../../docs/core_catalog/bindings/net.lm2#L2075):**

  ```lm2
  net\curl\curl_share_strerror(input_error)
  ```

  <a id="worked-capi_1696662a194137b0"></a>
  **LMX example · `curl_share_strerror`**

  Save the address returned by `curl_share_strerror` and check it before accessing the data.

  ```lm2
  const: @char: address := net\curl\curl_share_strerror(givenError)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  The curl_share_strerror function may be used to turn a CURLSHcode value
  into the equivalent human readable error string. This is useful
  for printing meaningful error messages.

  </details>

  **C implementation:** [strerror.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=en#line-385)

  Source: [curl.h:3262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3262) · [LMX adapter: net.lm2:2069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2069) · [curl.h:3271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3271) · [LMX adapter: net.lm2:2069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2069)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1696662a194137b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_share_strerror](https://curl.se/libcurl/c/curl_share_strerror.html) · [Repository: curl](https://github.com/curl/curl)

### Sending and receiving data

Operations transfer the next chunk or report received data; interpret the result together with the transfer length.

| Arguments | Purpose and use |
| --- | --- |
| `curl`, `buffer`, `buffer_arg`, `buflen`, `recv`, `sent`, `metap` | Curl is the WebSocket connection. Recv fills buffer and returns the byte count through recv and frame metadata through metap. Send reads buflen bytes from buffer_arg and returns sent. |
| `flags`, `fragsize`, `frame_len` | Flags selects frame type and send behavior. With CURLWS_OFFSET, fragsize declares the full frame size when sending in parts; frame_len supplies the start_frame payload size. Sizes are byte counts. |

- [`net\curl_ws_meta`](../../docs/core_catalog/bindings/net.lm2#L3399)

  bits for the CURLOPT_WS_OPTIONS bitmask:

  **Call shape [`curl_ws_meta`](../../docs/core_catalog/bindings/net.lm2#L3399):**

  ```lm2
  net\curl\curl_ws_meta(input_curl)
  ```

  <a id="worked-capi_c968663621a573d8"></a>
  **LMX example · `curl_ws_meta`**

  Save the address returned by `curl_ws_meta` and check it before accessing the data.

  ```lm2
  const: @net\curl\struct_curl_ws_frame: address := net\curl\curl_ws_meta(curl)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation — source variants:** [ws.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-1948) · [ws.c:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-2060)

  Source: [websockets.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-88) · [LMX adapter: net.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3393) · [websockets.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-92) · [LMX adapter: net.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3393)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c968663621a573d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_ws_meta](https://curl.se/libcurl/c/curl_ws_meta.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_ws_recv`](../../docs/core_catalog/bindings/net.lm2#L3002)

  NAME curl_ws_recv()

  **Call shape [`curl_ws_recv`](../../docs/core_catalog/bindings/net.lm2#L3002):**

  ```lm2
  net\curl\curl_ws_recv(input_curl input_buffer input_buflen input_recv input_metap)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Receives data from the websocket connection. Use after successful
  curl_easy_perform() with CURLOPT_CONNECT_ONLY option.

  </details>

  **C implementation — source variants:** [ws.c:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-1596) · [ws.c:2034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-2034)

  Source: [websockets.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-47) · [LMX adapter: net.lm2:2987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2987) · [websockets.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-55) · [LMX adapter: net.lm2:2987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2987)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_7269e28ba48a2bf5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_ws_recv](https://curl.se/libcurl/c/curl_ws_recv.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_ws_send`](../../docs/core_catalog/bindings/net.lm2#L2952)

  NAME curl_ws_send()

  **Call shape [`curl_ws_send`](../../docs/core_catalog/bindings/net.lm2#L2952):**

  ```lm2
  net\curl\curl_ws_send(input_curl input_buffer_arg input_buflen input_sent input_fragsize input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Sends data over the websocket connection. Use after successful
  curl_easy_perform() with CURLOPT_CONNECT_ONLY option.

  </details>

  **C implementation — source variants:** [ws.c:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-1855) · [ws.c:2046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-2046)

  Source: [websockets.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-62) · [LMX adapter: net.lm2:2936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2936) · [websockets.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-70) · [LMX adapter: net.lm2:2936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2936)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_bf206ba5de51853b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_ws_send](https://curl.se/libcurl/c/curl_ws_send.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_ws_start_frame`](../../docs/core_catalog/bindings/net.lm2#L3033)

  NAME curl_ws_start_frame()

  **Call shape [`curl_ws_start_frame`](../../docs/core_catalog/bindings/net.lm2#L3033):**

  ```lm2
  net\curl\curl_ws_start_frame(input_curl input_flags input_frame_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DESCRIPTION

  Buffers a websocket frame header with the given flags and length.
  Errors when a previous frame is not complete, e.g. not all its
  payload has been added.

  </details>

  **C implementation — source variants:** [ws.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-1963) · [ws.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-2066)

  Source: [websockets.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-75) · [LMX adapter: net.lm2:3023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3023) · [websockets.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-84) · [LMX adapter: net.lm2:3023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3023)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_9583a41df0c18242).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_ws_start_frame](https://curl.se/libcurl/c/curl_ws_start_frame.html) · [Repository: curl](https://github.com/curl/curl)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
