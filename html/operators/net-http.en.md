# HTTP requests

HTTP requests — the llhttp library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\http`.

The HTTP parser accepts successive message chunks and calls handlers for parsed elements. Initialize settings and state, feed bytes to execute, and use finish to check completion when the input stream ends.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| llhttp | [Help](../../docs/core_catalog/bindings/http_parser_llhttp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18745) | Parse HTTP messages incrementally with explicit parser settings and optional synchronous callbacks. |

## Contents

- [Request and response parsing](#purpose-parsing)
- [Header and body allowances](#purpose-messages)
- [State and callbacks](#purpose-configuration)

<a id="purpose-parsing"></a>
## Request and response parsing

Execute advances parsing; state queries read the parsed method or response status.

| Arguments | Purpose and use |
| --- | --- |
| `s`, `parser`, `p`, `endp`, `data`, `len` | S/parser holds parser state. Execute reads len bytes from data; internal_execute takes the half-open range p…endp. |
| `method`, `status` | The HTTP method or status code whose text name is requested. |

- [`net\http\llhttp__internal_execute`](../../docs/core_catalog/bindings/net.lm2#L18884)

  **Call shape [`llhttp__internal_execute`](../../docs/core_catalog/bindings/net.lm2#L18884):**

  ```lm2
  net\http\llhttp\llhttp__internal_execute(input_s input_p input_endp)
  ```

  **C implementation:** [llhttp.c:10162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fllhttp.c&lang=en#line-10162)

  Source: [llhttp.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-43) · [LMX adapter: net.lm2:18875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18875)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_f5f553635dd4a66a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:43 (llhttp: llhttp__internal_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-43) · [LMX adapter: net.lm2:18875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18875)

- [`net\http\llhttp_execute`](../../docs/core_catalog/bindings/net.lm2#L18914)

  Parse full or partial request/response, invoking user callbacks along the way.

  **Call shape [`llhttp_execute`](../../docs/core_catalog/bindings/net.lm2#L18914):**

  ```lm2
  net\http\llhttp\llhttp_execute(input_parser input_data input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If any of `llhttp_data_cb` returns errno not equal to `HPE_OK` - the parsing
  interrupts, and such errno is returned from `llhttp_execute()`. If
  `HPE_PAUSED` was used as a errno, the execution can be resumed with
  `llhttp_resume()` call.

  In a special case of CONNECT/Upgrade request/response `HPE_PAUSED_UPGRADE`
  is returned after fully parsing the request/response. If the user wishes to
  continue parsing, they need to invoke `llhttp_resume_after_upgrade()`.

  NOTE: if this function ever returns a non-pause type error, it will continue
  to return the same error upon each successive call up until `llhttp_init()`
  is called.

  </details>

  **C implementation:** [api.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-125)

  Source: [llhttp.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-662) · [LMX adapter: net.lm2:18903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18903) · [llhttp.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-679) · [LMX adapter: net.lm2:18903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18903)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_44faeddefb6da093).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:679 (llhttp: llhttp_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-679) · [LMX adapter: net.lm2:18903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18903)

  <a id="scenario-http-request-in-pieces"></a>
  **Parse an HTTP request split inside a header**

  Feed a GET request in two pieces: the first ends with “Ho”, and the second completes the Host header. Keep the same parser between pieces.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/net.lm2"
  include: "../bindings/extensions/llhttp.lm2"

  HttpRequestInPieces:
      return: int
      run:
          []char:
              first := "GET /status HTTP/1.1\r\nHo"
              second := "st: localhost\r\n\r\n"
          net\http\llhttp\llhttp_t: parser
          net\http\llhttp\llhttp_settings_t: settings
          net\http\llhttp_settings_init(@settings)
          net\http\llhttp_init(@parser LlhttpNative\HTTP_REQUEST() @settings)
          if: net\http\llhttp_execute(@parser @first[0] length(first)) != LlhttpNative\HPE_OK()
              return: 1
          if: net\http\llhttp_execute(@parser @second[0] length(second)) != LlhttpNative\HPE_OK()
              return: 1
          if: net\http\llhttp_get_method(@parser) != LlhttpNative\HTTP_GET()
              return: 1
          if: net\http\llhttp_get_http_major(@parser) != 1 || net\http\llhttp_get_http_minor(@parser) != 1
              return: 1
          if: net\http\llhttp_finish(@parser) != LlhttpNative\HPE_OK()
              return: 1
          Standard\puts("http-request-in-pieces: ok")
          return: 0
  ```

  After the second piece, the method is GET and the version is HTTP/1.1. End-of-input succeeds because the final line ending already completed the request.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-request-in-pieces.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-request-in-pieces.lm3&lang=en&ref=main#line-1)

- [`net\http\llhttp_get_method`](../../docs/core_catalog/bindings/net.lm2#L19146)

  **Call shape [`llhttp_get_method`](../../docs/core_catalog/bindings/net.lm2#L19146):**

  ```lm2
  net\http\llhttp\llhttp_get_method(input_parser)
  ```

  **C implementation:** [api.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-97)

  Source: [llhttp.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-644) · [LMX adapter: net.lm2:19128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_1dc35ecb7ae23818).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:644 (llhttp: llhttp_get_method)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-644) · [LMX adapter: net.lm2:19128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)

- [`net\http\llhttp_get_status_code`](../../docs/core_catalog/bindings/net.lm2#L19112)

  **Call shape [`llhttp_get_status_code`](../../docs/core_catalog/bindings/net.lm2#L19112):**

  ```lm2
  net\http\llhttp\llhttp_get_status_code(input_parser)
  ```

  **C implementation:** [api.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-101)

  Source: [llhttp.h:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-647) · [LMX adapter: net.lm2:19106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19106)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_64ca20ce939906db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:647 (llhttp: llhttp_get_status_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-647) · [LMX adapter: net.lm2:19106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19106)

  <a id="scenario-http-chunked-response"></a>
  **Separate HTTP framing from transport chunks**

  Parse a 200 response whose chunked body spells “Wikipedia”. Feed it one byte at a time so transport reads do not align with HTTP chunks.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/net.lm2"
  include: "../bindings/extensions/llhttp.lm2"

  HttpChunkedResponse:
      return: int
      run:
          []char: message := "HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n\r\n4\r\nWiki\r\n5\r\npedia\r\n0\r\n\r\n"
          net\http\llhttp\llhttp_t: parser
          net\http\llhttp\llhttp_settings_t: settings
          net\http\llhttp_settings_init(@settings)
          net\http\llhttp_init(@parser LlhttpNative\HTTP_RESPONSE() @settings)
          size_t:
              count := length(message)
              i := 0
          while: i < count
              if: net\http\llhttp_execute(@parser @message[i] 1) != LlhttpNative\HPE_OK()
                  return: 1
              i += 1
          if: net\http\llhttp_get_status_code(@parser) != 200
              return: 1
          []char: following := "HTTP/1.1 204 No Content\r\n\r\n"
          if: net\http\llhttp_execute(@parser @following[0] length(following)) != LlhttpNative\HPE_OK()
              return: 1
          if: net\http\llhttp_get_status_code(@parser) != 204
              return: 1
          if: net\http\llhttp_finish(@parser) != LlhttpNative\HPE_OK()
              return: 1
          Standard\puts("http-chunked-response: ok")
          return: 0
  ```

  The parser accepts all bytes, recognizes the final zero-length chunk and reports status 200. The same parser accepts a following 204 response without being initialized again.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-chunked-response.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-chunked-response.lm3&lang=en&ref=main#line-1)

- [`net\http\llhttp_method_name`](../../docs/core_catalog/bindings/net.lm2#L18801)

  Returns textual name of HTTP method

  **Call shape [`llhttp_method_name`](../../docs/core_catalog/bindings/net.lm2#L18801):**

  ```lm2
  net\http\llhttp\llhttp_method_name(input_method)
  ```

  <a id="worked-capi_ce7f75bb3e5c46ef"></a>
  **LMX example · `llhttp_method_name`**

  Save the address returned by `llhttp_method_name` and check it before accessing the data.

  ```lm2
  const: @char: address := net\http\llhttp\llhttp_method_name(method)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [api.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-218)

  Source: [llhttp.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-761) · [LMX adapter: net.lm2:18795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18795) · [llhttp.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-763) · [LMX adapter: net.lm2:18795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18795)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_ce7f75bb3e5c46ef).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:763 (llhttp: llhttp_method_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-763) · [LMX adapter: net.lm2:18795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18795)

- [`net\http\llhttp_status_name`](../../docs/core_catalog/bindings/net.lm2#L18836)

  Returns textual name of HTTP status

  **Call shape [`llhttp_status_name`](../../docs/core_catalog/bindings/net.lm2#L18836):**

  ```lm2
  net\http\llhttp\llhttp_status_name(input_status)
  ```

  **C implementation:** [api.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-227)

  Source: [llhttp.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-765) · [LMX adapter: net.lm2:18830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18830) · [llhttp.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-767) · [LMX adapter: net.lm2:18830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18830)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_5d02424bac4b456d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:767 (llhttp: llhttp_status_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-767) · [LMX adapter: net.lm2:18830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18830)

<a id="purpose-messages"></a>
## Header and body allowances

These parameters control parser allowances for header and chunked-body formats.

`parser` is the HTTP parser to configure; nonzero `enabled` permits the header/body variation named by the setter, and zero disables it.

- [`net\http\llhttp_set_lenient_chunked_length`](../../docs/core_catalog/bindings/net.lm2#L18928)

  Enables/disables lenient handling of conflicting `Transfer-Encoding` and `Content-Length` headers (disabled by default).

  **Call shape [`llhttp_set_lenient_chunked_length`](../../docs/core_catalog/bindings/net.lm2#L18928):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_chunked_length(input_parser input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Normally `llhttp` would error when `Transfer-Encoding` is present in
  conjunction with `Content-Length`. This error is important to prevent HTTP
  request smuggling, but may be less desirable for small number of cases
  involving legacy servers.

  **Enabling this flag can pose a security issue since you will be exposed to
  request smuggling attacks. USE WITH CAUTION!**

  </details>

  **C implementation:** [api.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-246)

  Source: [llhttp.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-783) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-795) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_cc46b76c10d86535).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:795 (llhttp: llhttp_set_lenient_chunked_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-795) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

- [`net\http\llhttp_set_lenient_header_value_relaxed`](../../docs/core_catalog/bindings/net.lm2#L18945)

  Enables/disables relaxed handling of unusual characters in header values.

  **Call shape [`llhttp_set_lenient_header_value_relaxed`](../../docs/core_catalog/bindings/net.lm2#L18945):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_header_value_relaxed(input_parser input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  RFC 9110 describes NULL, CR and LF as 'dangerous' and says they MUST be
  rejected, while other control characters are merely 'invalid' and discouraged,
  and are explicitly allowed by other standards (e.g. WHATWG Fetch) and
  in surprisingly common use on the web.

  This flag enables these 'invalid but common' characters, aiming to
  maximize compatibility without enabling any potentially dangerous scenarios.

  Unlike `llhttp_set_lenient_headers()`, this does NOT enable any other
  potentially unsafe behaviors (like accepting whitespace before colons
  or after the start line).

  </details>

  **C implementation:** [api.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-319)

  Source: [llhttp.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-902) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-917) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_2f65aff226b70296).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:917 (llhttp: llhttp_set_lenient_header_value_relaxed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-917) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

- [`net\http\llhttp_set_lenient_headers`](../../docs/core_catalog/bindings/net.lm2#L18953)

  Enables/disables lenient header value parsing (disabled by default).

  **Call shape [`llhttp_set_lenient_headers`](../../docs/core_catalog/bindings/net.lm2#L18953):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_headers(input_parser input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Lenient parsing disables header value token checks, extending llhttp's
  protocol support to highly non-compliant clients/server. No
  `HPE_INVALID_HEADER_TOKEN` will be raised for incorrect header values when
  lenient parsing is "on".

  **Enabling this flag can pose a security issue since you will be exposed to
  request smuggling attacks. USE WITH CAUTION!**

  </details>

  **C implementation:** [api.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-237)

  Source: [llhttp.h:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-769) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-780) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_a16a82699c0d314d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:780 (llhttp: llhttp_set_lenient_headers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-780) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

- [`net\http\llhttp_set_lenient_optional_crlf_after_chunk`](../../docs/core_catalog/bindings/net.lm2#L18979)

  Enables/disables lenient handling of chunks not separated via CRLF.

  **Call shape [`llhttp_set_lenient_optional_crlf_after_chunk`](../../docs/core_catalog/bindings/net.lm2#L18979):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_optional_crlf_after_chunk(input_parser input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Normally `llhttp` would error when after a chunk data a CRLF is missing before
  starting a new chunk.
  With this flag the new chunk can start immediately after the previous one.

  **Enabling this flag can pose a security issue since you will be exposed to
  request smuggling attacks. USE WITH CAUTION!**

  </details>

  **C implementation:** [api.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-295)

  Source: [llhttp.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-878) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-888) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_90ba1eeeada926c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:888 (llhttp: llhttp_set_lenient_optional_crlf_after_chunk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-888) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

- [`net\http\llhttp_set_lenient_spaces_after_chunk_size`](../../docs/core_catalog/bindings/net.lm2#L18997)

  Enables/disables lenient handling of spaces after chunk size.

  **Call shape [`llhttp_set_lenient_spaces_after_chunk_size`](../../docs/core_catalog/bindings/net.lm2#L18997):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_spaces_after_chunk_size(input_parser input_enabled)
  ```

  <a id="worked-capi_f59ed200d23fba79"></a>
  **LMX example · `llhttp_set_lenient_spaces_after_chunk_size`**

  Call `llhttp_set_lenient_spaces_after_chunk_size` only after a settings change.

  ```lm2
  if: settingsChanged
      net\http\llhttp\llhttp_set_lenient_spaces_after_chunk_size(parser enabled)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  Normally `llhttp` would error when after a chunk size is followed by one or more
  spaces are present instead of a CRLF or `;`.
  With this flag this check is disabled.

  **Enabling this flag can pose a security issue since you will be exposed to
  request smuggling attacks. USE WITH CAUTION!**

  </details>

  **C implementation:** [api.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-311)

  Source: [llhttp.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-890) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-900) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_f59ed200d23fba79).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:900 (llhttp: llhttp_set_lenient_spaces_after_chunk_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-900) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

<a id="purpose-configuration"></a>
## State and callbacks

Settings contain callbacks, while parser state retains progress, message version and error information.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`s`, `parser`, `type`, `settings` — S/parser is the state to initialize, reset, or release. Type selects requests, responses, or both. Settings supplies HTTP-event callbacks; settings_init initializes that set.

- [`net\http\llhttp__internal_init`](../../docs/core_catalog/bindings/net.lm2#L19090)

  **Call shape [`llhttp__internal_init`](../../docs/core_catalog/bindings/net.lm2#L19090):**

  ```lm2
  net\http\llhttp\llhttp__internal_init(input_s)
  ```

  **C implementation:** [llhttp.c:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fllhttp.c&lang=en#line-1214)

  Source: [llhttp.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-42) · [LMX adapter: net.lm2:19084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19084)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_93d29046a33fa353).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:42 (llhttp: llhttp__internal_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-42) · [LMX adapter: net.lm2:19084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19084)

- [`net\http\llhttp_alloc`](../../docs/core_catalog/bindings/net.lm2#L18870)

  **Call shape [`llhttp_alloc`](../../docs/core_catalog/bindings/net.lm2#L18870):**

  ```lm2
  net\http\llhttp\llhttp_alloc(input_type)
  ```

  **C implementation:** [api.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-71)

  Source: [llhttp.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-629) · [LMX adapter: net.lm2:18865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18865)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_9dd697bdc2b0af17).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:629 (llhttp: llhttp_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-629) · [LMX adapter: net.lm2:18865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18865)

- [`net\http\llhttp_free`](../../docs/core_catalog/bindings/net.lm2#L19168)

  **Call shape [`llhttp_free`](../../docs/core_catalog/bindings/net.lm2#L19168):**

  ```lm2
  net\http\llhttp\llhttp_free(input_parser)
  ```

  **C implementation:** [api.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-77)

  Source: [llhttp.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-632) · [LMX adapter: net.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_1a45d9420e948f62).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:632 (llhttp: llhttp_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-632) · [LMX adapter: net.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

- [`net\http\llhttp_init`](../../docs/core_catalog/bindings/net.lm2#L19029)

  Initialize the parser with specific type and user settings.

  **Call shape [`llhttp_init`](../../docs/core_catalog/bindings/net.lm2#L19029):**

  ```lm2
  net\http\llhttp\llhttp_init(input_parser input_type input_settings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: lifetime of `settings` has to be at least the same as the lifetime of
  the `parser` here. In practice, `settings` has to be either a static
  variable or be allocated with `malloc`, `new`, etc.

  </details>

  **C implementation:** [api.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-33)

  Source: [llhttp.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-618) · [LMX adapter: net.lm2:19018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19018) · [llhttp.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-625) · [LMX adapter: net.lm2:19018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19018)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_81f11b0f8196b67b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:625 (llhttp: llhttp_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-625) · [LMX adapter: net.lm2:19018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19018)

- [`net\http\llhttp_reset`](../../docs/core_catalog/bindings/net.lm2#L19183)

  Reset an already initialized parser back to the start state, preserving the existing parser type, callback settings, user data, and lenient flags.

  **Call shape [`llhttp_reset`](../../docs/core_catalog/bindings/net.lm2#L19183):**

  ```lm2
  net\http\llhttp\llhttp_reset(input_parser)
  ```

  <a id="worked-capi_131c4ec415023bfc"></a>
  **LMX example · `llhttp_reset`**

  Call `llhttp_reset` only after a settings change.

  ```lm2
  if: settingsChanged
      net\http\llhttp\llhttp_reset(parser)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation:** [api.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-110)

  Source: [llhttp.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-652) · [LMX adapter: net.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163) · [llhttp.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-656) · [LMX adapter: net.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_131c4ec415023bfc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:656 (llhttp: llhttp_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-656) · [LMX adapter: net.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

- [`net\http\llhttp_settings_init`](../../docs/core_catalog/bindings/net.lm2#L19101)

  Initialize the settings object

  **Call shape [`llhttp_settings_init`](../../docs/core_catalog/bindings/net.lm2#L19101):**

  ```lm2
  net\http\llhttp\llhttp_settings_init(input_settings)
  ```

  **C implementation:** [api.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-130)

  Source: [llhttp.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-658) · [LMX adapter: net.lm2:19095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19095) · [llhttp.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-660) · [LMX adapter: net.lm2:19095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19095)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_0d0f1e482e7441f8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:660 (llhttp: llhttp_settings_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-660) · [LMX adapter: net.lm2:19095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19095)

### Errors and capabilities

Error codes and text describe operation outcomes; capability information helps select a supported form.

`parser` holds the parse error and its position. `err` selects a textual code name; `reason` supplies the error explanation.

- [`net\http\llhttp_errno_name`](../../docs/core_catalog/bindings/net.lm2#L18778)

  Returns textual name of error code

  **Call shape [`llhttp_errno_name`](../../docs/core_catalog/bindings/net.lm2#L18778):**

  ```lm2
  net\http\llhttp\llhttp_errno_name(input_err)
  ```

  **C implementation:** [api.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-208)

  Source: [llhttp.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-757) · [LMX adapter: net.lm2:18772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18772) · [llhttp.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-759) · [LMX adapter: net.lm2:18772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18772)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_e06e464571eb92f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:759 (llhttp: llhttp_errno_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-759) · [LMX adapter: net.lm2:18772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18772)

- [`net\http\llhttp_get_errno`](../../docs/core_catalog/bindings/net.lm2#L19079)

  Returns the latest return error

  **Call shape [`llhttp_get_errno`](../../docs/core_catalog/bindings/net.lm2#L19079):**

  ```lm2
  net\http\llhttp\llhttp_get_errno(input_parser)
  ```

  <a id="worked-capi_8c3ca10bcbee7957"></a>
  **LMX example · `llhttp_get_errno`**

  Collect the inputs of `llhttp_get_errno` in one method description.

  ```lm2
  ReadLlhttpGetErrno:
      const: @net\http\llhttp\llhttp_t: parser
      return: net\http\llhttp\llhttp_errno_t
      run:
          return: net\http\llhttp\llhttp_get_errno(parser)
  ```

  Calling `run` yields a `llhttp_errno_t` value that another method of the same input type can receive.

  **C implementation:** [api.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-188)

  Source: [llhttp.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-729) · [LMX adapter: net.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19072) · [llhttp.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-731) · [LMX adapter: net.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19072)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_8c3ca10bcbee7957).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:731 (llhttp: llhttp_get_errno)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-731) · [LMX adapter: net.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19072)

  <a id="scenario-http-invalid-length"></a>
  **Reject an invalid length and reset the parser**

  Feed a request containing Content-Length: cats instead of a number. After rejection, reset the parser and supply a valid request.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/net.lm2"
  include: "../bindings/extensions/llhttp.lm2"

  HttpInvalidLength:
      return: int
      run:
          []char:
              bad := "POST / HTTP/1.1\r\nHost: local\r\nContent-Length: cats\r\n\r\n"
              good := "GET / HTTP/1.1\r\nHost: local\r\n\r\n"
          net\http\llhttp\llhttp_t: parser
          net\http\llhttp\llhttp_settings_t: settings
          net\http\llhttp_settings_init(@settings)
          net\http\llhttp_init(@parser LlhttpNative\HTTP_REQUEST() @settings)
          if: net\http\llhttp_execute(@parser @bad[0] length(bad)) != LlhttpNative\HPE_INVALID_CONTENT_LENGTH()
              return: 1
          if: net\http\llhttp_get_errno(@parser) != LlhttpNative\HPE_INVALID_CONTENT_LENGTH()
              return: 1
          if: net\http\llhttp_get_error_reason(@parser) = 0
              return: 1
          net\http\llhttp_reset(@parser)
          if: net\http\llhttp_execute(@parser @good[0] length(good)) != LlhttpNative\HPE_OK()
              return: 1
          if: net\http\llhttp_get_errno(@parser) != LlhttpNative\HPE_OK() || net\http\llhttp_finish(@parser) != LlhttpNative\HPE_OK()
              return: 1
          Standard\puts("http-invalid-length: ok")
          return: 0
  ```

  The first parse reports HPE_INVALID_CONTENT_LENGTH and an error reason. After reset, the new request succeeds without inheriting the previous error.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-invalid-length.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-invalid-length.lm3&lang=en&ref=main#line-1)

- [`net\http\llhttp_get_error_pos`](../../docs/core_catalog/bindings/net.lm2#L19042)

  Returns the pointer to the last parsed byte before the returned error. The pointer is relative to the `data` argument of `llhttp_execute()`.

  **Call shape [`llhttp_get_error_pos`](../../docs/core_catalog/bindings/net.lm2#L19042):**

  ```lm2
  net\http\llhttp\llhttp_get_error_pos(input_parser)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: this method might be useful for counting the number of parsed bytes.

  </details>

  **C implementation:** [api.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-203)

  Source: [llhttp.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-749) · [LMX adapter: net.lm2:19034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19034) · [llhttp.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-755) · [LMX adapter: net.lm2:19034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19034)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_2652da1b85bbb3c2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:755 (llhttp: llhttp_get_error_pos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-755) · [LMX adapter: net.lm2:19034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19034)

- [`net\http\llhttp_get_error_reason`](../../docs/core_catalog/bindings/net.lm2#L19049)

  Returns the verbal explanation of the latest returned error.

  **Call shape [`llhttp_get_error_reason`](../../docs/core_catalog/bindings/net.lm2#L19049):**

  ```lm2
  net\http\llhttp\llhttp_get_error_reason(input_parser)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: User callback should set error reason when returning the error. See
  `llhttp_set_error_reason()` for details.

  </details>

  **C implementation:** [api.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-193)

  Source: [llhttp.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-733) · [LMX adapter: net.lm2:19034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19034) · [llhttp.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-739) · [LMX adapter: net.lm2:19034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19034)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_33af83e51fa6f6e4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:739 (llhttp: llhttp_get_error_reason)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-739) · [LMX adapter: net.lm2:19034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19034)

- [`net\http\llhttp_set_error_reason`](../../docs/core_catalog/bindings/net.lm2#L18898)

  Assign verbal description to the returned error. Must be called in user callbacks right before returning the errno.

  **Call shape [`llhttp_set_error_reason`](../../docs/core_catalog/bindings/net.lm2#L18898):**

  ```lm2
  net\http\llhttp\llhttp_set_error_reason(input_parser input_reason)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: `HPE_USER` error code might be useful in user callbacks.

  </details>

  **C implementation:** [api.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-198)

  Source: [llhttp.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-741) · [LMX adapter: net.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18889) · [llhttp.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-747) · [LMX adapter: net.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18889)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_0bae8ba3bb81dc31).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:747 (llhttp: llhttp_set_error_reason)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-747) · [LMX adapter: net.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18889)

### HTTP parsing and state

The parser preserves progress between input chunks and reports parsed message elements.

`parser` is current HTTP parsing state. Finish signals end of input; pause/resume suspends or continues parsing, and resume_after_upgrade continues after a protocol upgrade.

- [`net\http\llhttp_finish`](../../docs/core_catalog/bindings/net.lm2#L19124)

  This method should be called when the other side has no further bytes to send (e.g. shutdown of readable side of the TCP connection.)

  **Call shape [`llhttp_finish`](../../docs/core_catalog/bindings/net.lm2#L19124):**

  ```lm2
  net\http\llhttp\llhttp_finish(input_parser)
  ```

  <a id="worked-capi_9dded0483d0a4c93"></a>
  **LMX example · `llhttp_finish`**

  Collect the inputs of `llhttp_finish` in one method description.

  ```lm2
  ReadLlhttpFinish:
      @net\http\llhttp\llhttp_t: parser
      return: net\http\llhttp\llhttp_errno_t
      run:
          return: net\http\llhttp\llhttp_finish(parser)
  ```

  Calling `run` yields a `llhttp_errno_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Requests without `Content-Length` and other messages might require treating
  all incoming bytes as the part of the body, up to the last byte of the
  connection. This method will invoke `on_message_complete()` callback if the
  request was terminated safely. Otherwise a error code would be returned.

  </details>

  **C implementation:** [api.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-135)

  Source: [llhttp.h:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-681) · [LMX adapter: net.lm2:19116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19116) · [llhttp.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-690) · [LMX adapter: net.lm2:19116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19116)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_9dded0483d0a4c93).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:690 (llhttp: llhttp_finish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-690) · [LMX adapter: net.lm2:19116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19116)

- [`net\http\llhttp_pause`](../../docs/core_catalog/bindings/net.lm2#L19175)

  Make further calls of `llhttp_execute()` return `HPE_PAUSED` and set appropriate error reason.

  **Call shape [`llhttp_pause`](../../docs/core_catalog/bindings/net.lm2#L19175):**

  ```lm2
  net\http\llhttp\llhttp_pause(input_parser)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Important: do not call this from user callbacks! User callbacks must return
  `HPE_PAUSED` if pausing is required.

  </details>

  **C implementation:** [api.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-160)

  Source: [llhttp.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-704) · [LMX adapter: net.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163) · [llhttp.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-711) · [LMX adapter: net.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_9244f9399ac426ee).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:711 (llhttp: llhttp_pause)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-711) · [LMX adapter: net.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

- [`net\http\llhttp_resume`](../../docs/core_catalog/bindings/net.lm2#L19191)

  Might be called to resume the execution after the pause in user's callback. See `llhttp_execute()` above for details.

  **Call shape [`llhttp_resume`](../../docs/core_catalog/bindings/net.lm2#L19191):**

  ```lm2
  net\http\llhttp\llhttp_resume(input_parser)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call this only if `llhttp_execute()` returns `HPE_PAUSED`.

  </details>

  **C implementation:** [api.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-170)

  Source: [llhttp.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-713) · [LMX adapter: net.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163) · [llhttp.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-719) · [LMX adapter: net.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_e73446591ec4684b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:719 (llhttp: llhttp_resume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-719) · [LMX adapter: net.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

- [`net\http\llhttp_resume_after_upgrade`](../../docs/core_catalog/bindings/net.lm2#L19199)

  Might be called to resume the execution after the pause in user's callback. See `llhttp_execute()` above for details.

  **Call shape [`llhttp_resume_after_upgrade`](../../docs/core_catalog/bindings/net.lm2#L19199):**

  ```lm2
  net\http\llhttp\llhttp_resume_after_upgrade(input_parser)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call this only if `llhttp_execute()` returns `HPE_PAUSED_UPGRADE`

  </details>

  **C implementation:** [api.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-179)

  Source: [llhttp.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-721) · [LMX adapter: net.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163) · [llhttp.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-727) · [LMX adapter: net.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_da432670d3a41cd0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:727 (llhttp: llhttp_resume_after_upgrade)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-727) · [LMX adapter: net.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`parser` is the processed HTTP parser; queries read its version, message type, upgrade and body-completion conditions.

- [`net\http\llhttp_get_http_major`](../../docs/core_catalog/bindings/net.lm2#L19134)

  **Call shape [`llhttp_get_http_major`](../../docs/core_catalog/bindings/net.lm2#L19134):**

  ```lm2
  net\http\llhttp\llhttp_get_http_major(input_parser)
  ```

  **C implementation:** [api.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-89)

  Source: [llhttp.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-638) · [LMX adapter: net.lm2:19128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_1a66d89f3f5099e5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:638 (llhttp: llhttp_get_http_major)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-638) · [LMX adapter: net.lm2:19128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)

- [`net\http\llhttp_get_http_minor`](../../docs/core_catalog/bindings/net.lm2#L19140)

  **Call shape [`llhttp_get_http_minor`](../../docs/core_catalog/bindings/net.lm2#L19140):**

  ```lm2
  net\http\llhttp\llhttp_get_http_minor(input_parser)
  ```

  **C implementation:** [api.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-93)

  Source: [llhttp.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-641) · [LMX adapter: net.lm2:19128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_661b494a129065eb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:641 (llhttp: llhttp_get_http_minor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-641) · [LMX adapter: net.lm2:19128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)

- [`net\http\llhttp_get_type`](../../docs/core_catalog/bindings/net.lm2#L19153)

  Some getters required to get stuff from the parser

  **Call shape [`llhttp_get_type`](../../docs/core_catalog/bindings/net.lm2#L19153):**

  ```lm2
  net\http\llhttp\llhttp_get_type(input_parser)
  ```

  <a id="worked-capi_a7b3dc8ff7a08572"></a>
  **LMX example · `llhttp_get_type`**

  Compare the result of `llhttp_get_type` with a reference value `expected` of the same type.

  ```lm2
  uint8_t: observed := net\http\llhttp\llhttp_get_type(parser)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [api.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-85)

  Source: [api.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-83) · [llhttp.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-635) · [LMX adapter: net.lm2:19128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_a7b3dc8ff7a08572).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:635 (llhttp: llhttp_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-635) · [LMX adapter: net.lm2:19128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)

- [`net\http\llhttp_get_upgrade`](../../docs/core_catalog/bindings/net.lm2#L19159)

  **Call shape [`llhttp_get_upgrade`](../../docs/core_catalog/bindings/net.lm2#L19159):**

  ```lm2
  net\http\llhttp\llhttp_get_upgrade(input_parser)
  ```

  **C implementation:** [api.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-105)

  Source: [llhttp.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-650) · [LMX adapter: net.lm2:19128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_1ba55d8ab6952440).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:650 (llhttp: llhttp_get_upgrade)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-650) · [LMX adapter: net.lm2:19128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)

- [`net\http\llhttp_message_needs_eof`](../../docs/core_catalog/bindings/net.lm2#L19061)

  Returns `1` if the incoming message is parsed until the last byte, and has to be completed by calling `llhttp_finish()` on EOF

  **Call shape [`llhttp_message_needs_eof`](../../docs/core_catalog/bindings/net.lm2#L19061):**

  ```lm2
  net\http\llhttp\llhttp_message_needs_eof(input_parser)
  ```

  **C implementation:** [http.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fhttp.c&lang=en#line-129)

  Source: [llhttp.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-692) · [LMX adapter: net.lm2:19053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053) · [llhttp.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-696) · [LMX adapter: net.lm2:19053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_f7713a0b53f9415e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:696 (llhttp: llhttp_message_needs_eof)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-696) · [LMX adapter: net.lm2:19053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053)

- [`net\http\llhttp_should_keep_alive`](../../docs/core_catalog/bindings/net.lm2#L19068)

  Returns `1` if there might be any other messages following the last that was successfully parsed.

  **Call shape [`llhttp_should_keep_alive`](../../docs/core_catalog/bindings/net.lm2#L19068):**

  ```lm2
  net\http\llhttp\llhttp_should_keep_alive(input_parser)
  ```

  **C implementation:** [http.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fhttp.c&lang=en#line-156)

  Source: [llhttp.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-698) · [LMX adapter: net.lm2:19053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053) · [llhttp.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-702) · [LMX adapter: net.lm2:19053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_340745d72b699f0f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:702 (llhttp: llhttp_should_keep_alive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-702) · [LMX adapter: net.lm2:19053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053)

<a id="example-capi_1a66d89f3f5099e5"></a>
#### LMX example · `llhttp_get_http_major`

Parse a complete HTTP/1.1 GET request. Read the major version while the parser still refers to this request.

```lm2
HttpSeries:
    @net\http\llhttp\llhttp_t: parser
    return: uint8_t
    run:
        return: net\http\llhttp\llhttp_get_http_major(parser)
```

The result is 1. Distinguishing 1.1 from 1.0 also requires the minor version.

[`llhttp_get_http_major`](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_1a66d89f3f5099e5) · [Reference inputs](../../docs/core_catalog/bindings/http_parser_llhttp.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/http_parser_llhttp.help.lm2#L67)

**Practical examples**

- [Separate HTTP framing from transport chunks](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#scenario-http-chunked-response)
- [Reject an invalid length and reset the parser](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#scenario-http-invalid-length)
- [Parse an HTTP request split inside a header](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#scenario-http-request-in-pieces)

### Message-format allowances

These settings allow specific deviations from the usual HTTP message format.

`parser` is the HTTP parser to configure; nonzero `enabled` permits the message variation named by the setter, and zero disables it.

- [`net\http\llhttp_set_lenient_data_after_close`](../../docs/core_catalog/bindings/net.lm2#L18936)

  Enables/disables lenient handling of additional data received after a message ends and keep-alive is disabled.

  **Call shape [`llhttp_set_lenient_data_after_close`](../../docs/core_catalog/bindings/net.lm2#L18936):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_data_after_close(input_parser input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Normally `llhttp` would error when additional unexpected data is received if the message
  contains the `Connection` header with `close` value.
  With this flag the extra data will discarded without throwing an error.

  **Enabling this flag can pose a security issue since you will be exposed to
  poisoning attacks. USE WITH CAUTION!**

  </details>

  **C implementation:** [api.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-279)

  Source: [llhttp.h:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-840) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-851) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_ee52d82ef39b5ba7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:851 (llhttp: llhttp_set_lenient_data_after_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-851) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

- [`net\http\llhttp_set_lenient_keep_alive`](../../docs/core_catalog/bindings/net.lm2#L18961)

  Enables/disables lenient handling of `Connection: close` and HTTP/1.0 requests responses.

  **Call shape [`llhttp_set_lenient_keep_alive`](../../docs/core_catalog/bindings/net.lm2#L18961):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_keep_alive(input_parser input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Normally `llhttp` would error on (in strict mode) or discard (in loose mode)
  the HTTP request/response after the request/response with `Connection: close`
  and `Content-Length`. This is important to prevent cache poisoning attacks,
  but might interact badly with outdated and insecure clients. With this flag
  the extra request/response will be parsed normally.

  **Enabling this flag can pose a security issue since you will be exposed to
  poisoning attacks. USE WITH CAUTION!**

  </details>

  **C implementation:** [api.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-255)

  Source: [llhttp.h:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-798) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-811) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_20ccef48c479b0ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:811 (llhttp: llhttp_set_lenient_keep_alive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-811) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

- [`net\http\llhttp_set_lenient_optional_cr_before_lf`](../../docs/core_catalog/bindings/net.lm2#L18970)

  Enables/disables lenient handling of line separators.

  **Call shape [`llhttp_set_lenient_optional_cr_before_lf`](../../docs/core_catalog/bindings/net.lm2#L18970):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_optional_cr_before_lf(input_parser input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Normally `llhttp` would error when a LF is not preceded by CR when terminating the
  request line, the status line, the headers, a chunk header or a chunk data.
  With this flag only a LF is required to terminate such sections.

  **Enabling this flag can pose a security issue since you will be exposed to
  request smuggling attacks. USE WITH CAUTION!**

  </details>

  **C implementation:** [api.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-303)

  Source: [llhttp.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-865) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-876) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_e62e46677a3b5632).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:876 (llhttp: llhttp_set_lenient_optional_cr_before_lf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-876) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

- [`net\http\llhttp_set_lenient_optional_lf_after_cr`](../../docs/core_catalog/bindings/net.lm2#L18988)

  Enables/disables lenient handling of incomplete CRLF sequences.

  **Call shape [`llhttp_set_lenient_optional_lf_after_cr`](../../docs/core_catalog/bindings/net.lm2#L18988):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_optional_lf_after_cr(input_parser input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Normally `llhttp` would error when a CR is not followed by LF when terminating the
  request line, the status line, the headers or a chunk header.
  With this flag only a CR is required to terminate such sections.

  **Enabling this flag can pose a security issue since you will be exposed to
  request smuggling attacks. USE WITH CAUTION!**

  </details>

  **C implementation:** [api.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-287)

  Source: [llhttp.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-853) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-863) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_511bdfd169943041).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:863 (llhttp: llhttp_set_lenient_optional_lf_after_cr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-863) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

- [`net\http\llhttp_set_lenient_transfer_encoding`](../../docs/core_catalog/bindings/net.lm2#L19005)

  Enables/disables lenient handling of `Transfer-Encoding` header.

  **Call shape [`llhttp_set_lenient_transfer_encoding`](../../docs/core_catalog/bindings/net.lm2#L19005):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_transfer_encoding(input_parser input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Normally `llhttp` would error when a `Transfer-Encoding` has `chunked` value
  and another value after it (either in a single header or in multiple
  headers whose value are internally joined using `, `).
  This is mandated by the spec to reliably determine request body size and thus
  avoid request smuggling.
  With this flag the extra value will be parsed normally.

  **Enabling this flag can pose a security issue since you will be exposed to
  request smuggling attacks. USE WITH CAUTION!**

  </details>

  **C implementation:** [api.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-263)

  Source: [llhttp.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-813) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-826) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_fcf723fd88c9d9c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:826 (llhttp: llhttp_set_lenient_transfer_encoding)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-826) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

- [`net\http\llhttp_set_lenient_version`](../../docs/core_catalog/bindings/net.lm2#L19013)

  Enables/disables lenient handling of HTTP version.

  **Call shape [`llhttp_set_lenient_version`](../../docs/core_catalog/bindings/net.lm2#L19013):**

  ```lm2
  net\http\llhttp\llhttp_set_lenient_version(input_parser input_enabled)
  ```

  <a id="worked-capi_7b71ad9fa2ab275f"></a>
  **LMX example · `llhttp_set_lenient_version`**

  Call `llhttp_set_lenient_version` only after a settings change.

  ```lm2
  if: settingsChanged
      net\http\llhttp\llhttp_set_lenient_version(parser enabled)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  Normally `llhttp` would error when the HTTP version in the request or status line
  is not `0.9`, `1.0`, `1.1` or `2.0`.
  With this flag the invalid value will be parsed normally.

  **Enabling this flag can pose a security issue since you will allow unsupported
  HTTP versions. USE WITH CAUTION!**

  </details>

  **C implementation:** [api.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-271)

  Source: [llhttp.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-828) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-838) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

  [Full method reference](../../docs/core_catalog/bindings/help/http_parser_llhttp.md#method-capi_7b71ad9fa2ab275f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:838 (llhttp: llhttp_set_lenient_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-838) · [LMX adapter: net.lm2:18919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

[All operator groups](../operators.en.md)
