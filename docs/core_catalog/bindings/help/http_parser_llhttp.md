# http_parser:llhttp — method reference

Pinned source version: `9.4.4`. License: MIT.

<a id="example"></a>
## LMX example · `llhttp_get_http_major`

Parse a complete HTTP/1.1 GET request. Read the major version while the parser still refers to this request.

```lm2
HttpSeries:
    @net\http\llhttp\llhttp_t: parser
    return: uint8_t
    run:
        return: net\http\llhttp\llhttp_get_http_major(parser)
```

The result is 1. Distinguishing 1.1 from 1.0 also requires the minor version.

[`llhttp_get_http_major`](#method-capi_1a66d89f3f5099e5)

## Practical examples

- [Separate HTTP framing from transport chunks](#scenario-http-chunked-response)
- [Reject an invalid length and reset the parser](#scenario-http-invalid-length)
- [Parse an HTTP request split inside a header](#scenario-http-request-in-pieces)

## Function examples

[`llhttp_finish`](#worked-capi_9dded0483d0a4c93) · [`llhttp_get_errno`](#worked-capi_8c3ca10bcbee7957) · [`llhttp_get_type`](#worked-capi_a7b3dc8ff7a08572) · [`llhttp_method_name`](#worked-capi_ce7f75bb3e5c46ef)

[`llhttp_reset`](#worked-capi_131c4ec415023bfc) · [`llhttp_set_lenient_spaces_after_chunk_size`](#worked-capi_f59ed200d23fba79) · [`llhttp_set_lenient_version`](#worked-capi_7b71ad9fa2ab275f)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_f5f553635dd4a66a"></a>
## `llhttp__internal_execute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@llhttp__internal_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `p` | `const: @char` | Beginning/current position of the input byte span consumed by the generated HTTP parser. † |
| `endp` | `const: @char` | One-past-the-end pointer delimiting the available HTTP input span. † |

**LMX result type:** `int`.

```c
int llhttp__internal_execute ( llhttp__internal_t * s , const char * p , const char * endp )
```

**Native result:** `int`.

**Call shape [`llhttp__internal_execute`](../net.lm2#L18884):**

```lm2
net\http\llhttp\llhttp__internal_execute(input_s input_p input_endp)
```

**C implementation:** [llhttp.c:10162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fllhttp.c&lang=en#line-10162)

Source: [llhttp.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-43) · [LMX adapter: net.lm2:18875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18875)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:43 (llhttp: llhttp__internal_execute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-43) · [LMX adapter: net.lm2:18875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18875)


<a id="method-capi_93d29046a33fa353"></a>
## `llhttp__internal_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@llhttp__internal_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `int`.

```c
int llhttp__internal_init ( llhttp__internal_t * s )
```

**Native result:** `int`.

**Call shape [`llhttp__internal_init`](../net.lm2#L19090):**

```lm2
net\http\llhttp\llhttp__internal_init(input_s)
```

**C implementation:** [llhttp.c:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fllhttp.c&lang=en#line-1214)

Source: [llhttp.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-42) · [LMX adapter: net.lm2:19084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19084)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:42 (llhttp: llhttp__internal_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-42) · [LMX adapter: net.lm2:19084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19084)


<a id="method-capi_9dd697bdc2b0af17"></a>
## `llhttp_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `llhttp_type_t` | Whether the parser processes HTTP requests, responses, or detects either message kind. † |

**LMX result type:** `@llhttp_t`.

```c
LLHTTP_EXPORT llhttp_t * llhttp_alloc ( llhttp_type_t type )
```

**Native result:** `llhttp_t *`.

**Call shape [`llhttp_alloc`](../net.lm2#L18870):**

```lm2
net\http\llhttp\llhttp_alloc(input_type)
```

**C implementation:** [api.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-71)

Source: [llhttp.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-629) · [LMX adapter: net.lm2:18865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18865)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:629 (llhttp: llhttp_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-629) · [LMX adapter: net.lm2:18865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18865)


<a id="method-capi_e06e464571eb92f6"></a>
## `llhttp_errno_name`

Returns textual name of error code

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `llhttp_errno_t` | Parser error enumeration whose diagnostic name is requested. † |

**LMX result type:** `const: @char`.

```c
LLHTTP_EXPORT const char * llhttp_errno_name ( llhttp_errno_t err )
```

**Native result:** `const char *`.

**Call shape [`llhttp_errno_name`](../net.lm2#L18778):**

```lm2
net\http\llhttp\llhttp_errno_name(input_err)
```

**C implementation:** [api.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-208)

Source: [llhttp.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-757) · [LMX adapter: net.lm2:18772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18772) · [llhttp.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-759) · [LMX adapter: net.lm2:18772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18772) · [llhttp.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-757) · [LMX adapter: net.lm2:18772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18772)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:759 (llhttp: llhttp_errno_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-759) · [LMX adapter: net.lm2:18772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18772)


<a id="method-capi_44faeddefb6da093"></a>
## `llhttp_execute`

Parse full or partial request/response, invoking user callbacks along the way.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `data` | `const: @char` | Next chunk of raw HTTP message bytes to parse. † |
| `len` | `size_t` | Length of the supplied HTTP input chunk in bytes. † |

**LMX result type:** `llhttp_errno_t`.

```c
LLHTTP_EXPORT llhttp_errno_t llhttp_execute ( llhttp_t * parser , const char * data , size_t len )
```

**Native result:** `llhttp_errno_t`.

**Call shape [`llhttp_execute`](../net.lm2#L18914):**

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

**C implementation:** [api.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-125)

Source: [llhttp.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-662) · [LMX adapter: net.lm2:18903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18903) · [llhttp.h:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-679) · [LMX adapter: net.lm2:18903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18903) · [llhttp.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-662) · [LMX adapter: net.lm2:18903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18903)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:679 (llhttp: llhttp_execute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-679) · [LMX adapter: net.lm2:18903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18903)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-request-in-pieces.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-request-in-pieces.lm3&lang=en&ref=main#line-1)


<a id="method-capi_9dded0483d0a4c93"></a>
## `llhttp_finish`

This method should be called when the other side has no further bytes to send (e.g. shutdown of readable side of the TCP connection.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `llhttp_errno_t`.

```c
LLHTTP_EXPORT llhttp_errno_t llhttp_finish ( llhttp_t * parser )
```

**Native result:** `llhttp_errno_t`.

**Call shape [`llhttp_finish`](../net.lm2#L19124):**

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

**C implementation:** [api.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-135)

Source: [llhttp.h:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-681) · [LMX adapter: net.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19116) · [llhttp.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-690) · [LMX adapter: net.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19116) · [llhttp.h:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-681) · [LMX adapter: net.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19116)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:690 (llhttp: llhttp_finish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-690) · [LMX adapter: net.lm2:19116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19116)


<a id="method-capi_1a45d9420e948f62"></a>
## `llhttp_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

```c
LLHTTP_EXPORT void llhttp_free ( llhttp_t * parser )
```

**Native result:** `void`.

**Call shape [`llhttp_free`](../net.lm2#L19168):**

```lm2
net\http\llhttp\llhttp_free(input_parser)
```

**C implementation:** [api.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-77)

Source: [llhttp.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-632) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:632 (llhttp: llhttp_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-632) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)


<a id="method-capi_8c3ca10bcbee7957"></a>
## `llhttp_get_errno`

Returns the latest return error

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `const: @llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `llhttp_errno_t`.

```c
LLHTTP_EXPORT llhttp_errno_t llhttp_get_errno ( const llhttp_t * parser )
```

**Native result:** `llhttp_errno_t`.

**Call shape [`llhttp_get_errno`](../net.lm2#L19079):**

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

**C implementation:** [api.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-188)

Source: [llhttp.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-729) · [LMX adapter: net.lm2:19072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19072) · [llhttp.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-731) · [LMX adapter: net.lm2:19072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19072) · [llhttp.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-729) · [LMX adapter: net.lm2:19072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19072)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:731 (llhttp: llhttp_get_errno)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-731) · [LMX adapter: net.lm2:19072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19072)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-invalid-length.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-invalid-length.lm3&lang=en&ref=main#line-1)


<a id="method-capi_2652da1b85bbb3c2"></a>
## `llhttp_get_error_pos`

Returns the pointer to the last parsed byte before the returned error. The pointer is relative to the `data` argument of `llhttp_execute()`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `const: @llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `const: @char`.

```c
LLHTTP_EXPORT const char * llhttp_get_error_pos ( const llhttp_t * parser )
```

**Native result:** `const char *`.

**Call shape [`llhttp_get_error_pos`](../net.lm2#L19042):**

```lm2
net\http\llhttp\llhttp_get_error_pos(input_parser)
```

<details>
<summary>Details from the library documentation</summary>

Note: this method might be useful for counting the number of parsed bytes.

</details>

**C implementation:** [api.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-203)

Source: [llhttp.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-749) · [LMX adapter: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19034) · [llhttp.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-755) · [LMX adapter: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19034) · [llhttp.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-749) · [LMX adapter: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19034)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:755 (llhttp: llhttp_get_error_pos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-755) · [LMX adapter: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19034)


<a id="method-capi_33af83e51fa6f6e4"></a>
## `llhttp_get_error_reason`

Returns the verbal explanation of the latest returned error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `const: @llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `const: @char`.

```c
LLHTTP_EXPORT const char * llhttp_get_error_reason ( const llhttp_t * parser )
```

**Native result:** `const char *`.

**Call shape [`llhttp_get_error_reason`](../net.lm2#L19049):**

```lm2
net\http\llhttp\llhttp_get_error_reason(input_parser)
```

<details>
<summary>Details from the library documentation</summary>

Note: User callback should set error reason when returning the error. See
`llhttp_set_error_reason()` for details.

</details>

**C implementation:** [api.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-193)

Source: [llhttp.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-733) · [LMX adapter: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19034) · [llhttp.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-739) · [LMX adapter: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19034) · [llhttp.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-733) · [LMX adapter: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19034)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:739 (llhttp: llhttp_get_error_reason)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-739) · [LMX adapter: net.lm2:19034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19034)


<a id="method-capi_1a66d89f3f5099e5"></a>
## `llhttp_get_http_major`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `uint8_t`.

```c
LLHTTP_EXPORT uint8_t llhttp_get_http_major ( llhttp_t * parser )
```

**Native result:** `uint8_t`.

**Call shape [`llhttp_get_http_major`](../net.lm2#L19134):**

```lm2
net\http\llhttp\llhttp_get_http_major(input_parser)
```

**C implementation:** [api.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-89)

Source: [llhttp.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-638) · [LMX adapter: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:638 (llhttp: llhttp_get_http_major)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-638) · [LMX adapter: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)


<a id="method-capi_661b494a129065eb"></a>
## `llhttp_get_http_minor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `uint8_t`.

```c
LLHTTP_EXPORT uint8_t llhttp_get_http_minor ( llhttp_t * parser )
```

**Native result:** `uint8_t`.

**Call shape [`llhttp_get_http_minor`](../net.lm2#L19140):**

```lm2
net\http\llhttp\llhttp_get_http_minor(input_parser)
```

**C implementation:** [api.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-93)

Source: [llhttp.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-641) · [LMX adapter: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:641 (llhttp: llhttp_get_http_minor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-641) · [LMX adapter: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)


<a id="method-capi_1dc35ecb7ae23818"></a>
## `llhttp_get_method`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `uint8_t`.

```c
LLHTTP_EXPORT uint8_t llhttp_get_method ( llhttp_t * parser )
```

**Native result:** `uint8_t`.

**Call shape [`llhttp_get_method`](../net.lm2#L19146):**

```lm2
net\http\llhttp\llhttp_get_method(input_parser)
```

**C implementation:** [api.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-97)

Source: [llhttp.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-644) · [LMX adapter: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:644 (llhttp: llhttp_get_method)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-644) · [LMX adapter: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)


<a id="method-capi_64ca20ce939906db"></a>
## `llhttp_get_status_code`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `int`.

```c
LLHTTP_EXPORT int llhttp_get_status_code ( llhttp_t * parser )
```

**Native result:** `int`.

**Call shape [`llhttp_get_status_code`](../net.lm2#L19112):**

```lm2
net\http\llhttp\llhttp_get_status_code(input_parser)
```

**C implementation:** [api.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-101)

Source: [llhttp.h:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-647) · [LMX adapter: net.lm2:19106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19106)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:647 (llhttp: llhttp_get_status_code)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-647) · [LMX adapter: net.lm2:19106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19106)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-chunked-response.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fhttp-chunked-response.lm3&lang=en&ref=main#line-1)


<a id="method-capi_a7b3dc8ff7a08572"></a>
## `llhttp_get_type`

Some getters required to get stuff from the parser

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `uint8_t`.

```c
LLHTTP_EXPORT uint8_t llhttp_get_type ( llhttp_t * parser )
```

**Native result:** `uint8_t`.

**Call shape [`llhttp_get_type`](../net.lm2#L19153):**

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

**C implementation:** [api.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-85)

Source: [api.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-83) · [llhttp.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-635) · [LMX adapter: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128) · [api.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-83)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:635 (llhttp: llhttp_get_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-635) · [LMX adapter: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)


<a id="method-capi_1ba55d8ab6952440"></a>
## `llhttp_get_upgrade`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `uint8_t`.

```c
LLHTTP_EXPORT uint8_t llhttp_get_upgrade ( llhttp_t * parser )
```

**Native result:** `uint8_t`.

**Call shape [`llhttp_get_upgrade`](../net.lm2#L19159):**

```lm2
net\http\llhttp\llhttp_get_upgrade(input_parser)
```

**C implementation:** [api.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-105)

Source: [llhttp.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-650) · [LMX adapter: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:650 (llhttp: llhttp_get_upgrade)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-650) · [LMX adapter: net.lm2:19128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19128)


<a id="method-capi_81f11b0f8196b67b"></a>
## `llhttp_init`

Initialize the parser with specific type and user settings.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `type` | `llhttp_type_t` | Whether the parser processes HTTP requests, responses, or detects either message kind. † |
| `settings` | `const: @llhttp_settings_t` | Callback table for HTTP message boundaries, URLs, headers, body chunks and completion. † |

```c
LLHTTP_EXPORT void llhttp_init ( llhttp_t * parser , llhttp_type_t type , const llhttp_settings_t * settings )
```

**Native result:** `void`.

**Call shape [`llhttp_init`](../net.lm2#L19029):**

```lm2
net\http\llhttp\llhttp_init(input_parser input_type input_settings)
```

<details>
<summary>Details from the library documentation</summary>

NOTE: lifetime of `settings` has to be at least the same as the lifetime of
the `parser` here. In practice, `settings` has to be either a static
variable or be allocated with `malloc`, `new`, etc.

</details>

**C implementation:** [api.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-33)

Source: [llhttp.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-618) · [LMX adapter: net.lm2:19018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19018) · [llhttp.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-625) · [LMX adapter: net.lm2:19018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19018) · [llhttp.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-618) · [LMX adapter: net.lm2:19018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19018)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:625 (llhttp: llhttp_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-625) · [LMX adapter: net.lm2:19018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19018)


<a id="method-capi_f7713a0b53f9415e"></a>
## `llhttp_message_needs_eof`

Returns `1` if the incoming message is parsed until the last byte, and has to be completed by calling `llhttp_finish()` on EOF

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `const: @llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `int`.

```c
LLHTTP_EXPORT int llhttp_message_needs_eof ( const llhttp_t * parser )
```

**Native result:** `int`.

**Call shape [`llhttp_message_needs_eof`](../net.lm2#L19061):**

```lm2
net\http\llhttp\llhttp_message_needs_eof(input_parser)
```

**C implementation:** [http.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fhttp.c&lang=en#line-129)

Source: [llhttp.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-692) · [LMX adapter: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053) · [llhttp.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-696) · [LMX adapter: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053) · [llhttp.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-692) · [LMX adapter: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:696 (llhttp: llhttp_message_needs_eof)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-696) · [LMX adapter: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053)


<a id="method-capi_ce7f75bb3e5c46ef"></a>
## `llhttp_method_name`

Returns textual name of HTTP method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `method` | `llhttp_method_t` | HTTP method enumeration whose textual name is requested. † |

**LMX result type:** `const: @char`.

```c
LLHTTP_EXPORT const char * llhttp_method_name ( llhttp_method_t method )
```

**Native result:** `const char *`.

**Call shape [`llhttp_method_name`](../net.lm2#L18801):**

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

**C implementation:** [api.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-218)

Source: [llhttp.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-761) · [LMX adapter: net.lm2:18795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18795) · [llhttp.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-763) · [LMX adapter: net.lm2:18795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18795) · [llhttp.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-761) · [LMX adapter: net.lm2:18795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18795)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:763 (llhttp: llhttp_method_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-763) · [LMX adapter: net.lm2:18795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18795)


<a id="method-capi_9244f9399ac426ee"></a>
## `llhttp_pause`

Make further calls of `llhttp_execute()` return `HPE_PAUSED` and set appropriate error reason.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

```c
LLHTTP_EXPORT void llhttp_pause ( llhttp_t * parser )
```

**Native result:** `void`.

**Call shape [`llhttp_pause`](../net.lm2#L19175):**

```lm2
net\http\llhttp\llhttp_pause(input_parser)
```

<details>
<summary>Details from the library documentation</summary>

Important: do not call this from user callbacks! User callbacks must return
`HPE_PAUSED` if pausing is required.

</details>

**C implementation:** [api.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-160)

Source: [llhttp.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-704) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163) · [llhttp.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-711) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163) · [llhttp.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-704) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:711 (llhttp: llhttp_pause)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-711) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)


<a id="method-capi_131c4ec415023bfc"></a>
## `llhttp_reset`

Reset an already initialized parser back to the start state, preserving the existing parser type, callback settings, user data, and lenient flags.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

```c
LLHTTP_EXPORT void llhttp_reset ( llhttp_t * parser )
```

**Native result:** `void`.

**Call shape [`llhttp_reset`](../net.lm2#L19183):**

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

**C implementation:** [api.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-110)

Source: [llhttp.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-652) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163) · [llhttp.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-656) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163) · [llhttp.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-652) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:656 (llhttp: llhttp_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-656) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)


<a id="method-capi_e73446591ec4684b"></a>
## `llhttp_resume`

Might be called to resume the execution after the pause in user's callback. See `llhttp_execute()` above for details.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

```c
LLHTTP_EXPORT void llhttp_resume ( llhttp_t * parser )
```

**Native result:** `void`.

**Call shape [`llhttp_resume`](../net.lm2#L19191):**

```lm2
net\http\llhttp\llhttp_resume(input_parser)
```

<details>
<summary>Details from the library documentation</summary>

Call this only if `llhttp_execute()` returns `HPE_PAUSED`.

</details>

**C implementation:** [api.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-170)

Source: [llhttp.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-713) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163) · [llhttp.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-719) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163) · [llhttp.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-713) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:719 (llhttp: llhttp_resume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-719) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)


<a id="method-capi_da432670d3a41cd0"></a>
## `llhttp_resume_after_upgrade`

Might be called to resume the execution after the pause in user's callback. See `llhttp_execute()` above for details.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

```c
LLHTTP_EXPORT void llhttp_resume_after_upgrade ( llhttp_t * parser )
```

**Native result:** `void`.

**Call shape [`llhttp_resume_after_upgrade`](../net.lm2#L19199):**

```lm2
net\http\llhttp\llhttp_resume_after_upgrade(input_parser)
```

<details>
<summary>Details from the library documentation</summary>

Call this only if `llhttp_execute()` returns `HPE_PAUSED_UPGRADE`

</details>

**C implementation:** [api.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-179)

Source: [llhttp.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-721) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163) · [llhttp.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-727) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163) · [llhttp.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-721) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:727 (llhttp: llhttp_resume_after_upgrade)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-727) · [LMX adapter: net.lm2:19163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19163)


<a id="method-capi_0bae8ba3bb81dc31"></a>
## `llhttp_set_error_reason`

Assign verbal description to the returned error. Must be called in user callbacks right before returning the errno.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `reason` | `const: @char` | Diagnostic text associated with the parser error or user-requested pause. † |

```c
LLHTTP_EXPORT void llhttp_set_error_reason ( llhttp_t * parser , const char * reason )
```

**Native result:** `void`.

**Call shape [`llhttp_set_error_reason`](../net.lm2#L18898):**

```lm2
net\http\llhttp\llhttp_set_error_reason(input_parser input_reason)
```

<details>
<summary>Details from the library documentation</summary>

Note: `HPE_USER` error code might be useful in user callbacks.

</details>

**C implementation:** [api.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-198)

Source: [llhttp.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-741) · [LMX adapter: net.lm2:18889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18889) · [llhttp.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-747) · [LMX adapter: net.lm2:18889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18889) · [llhttp.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-741) · [LMX adapter: net.lm2:18889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18889)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:747 (llhttp: llhttp_set_error_reason)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-747) · [LMX adapter: net.lm2:18889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18889)


<a id="method-capi_cc46b76c10d86535"></a>
## `llhttp_set_lenient_chunked_length`

Enables/disables lenient handling of conflicting `Transfer-Encoding` and `Content-Length` headers (disabled by default).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for chunked length; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_chunked_length ( llhttp_t * parser , int enabled )
```

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_chunked_length`](../net.lm2#L18928):**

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

**C implementation:** [api.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-246)

Source: [llhttp.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-783) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-795) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-783) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:795 (llhttp: llhttp_set_lenient_chunked_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-795) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)


<a id="method-capi_ee52d82ef39b5ba7"></a>
## `llhttp_set_lenient_data_after_close`

Enables/disables lenient handling of additional data received after a message ends and keep-alive is disabled.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for data after close; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_data_after_close ( llhttp_t * parser , int enabled )
```

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_data_after_close`](../net.lm2#L18936):**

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

**C implementation:** [api.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-279)

Source: [llhttp.h:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-840) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-851) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-840) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:851 (llhttp: llhttp_set_lenient_data_after_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-851) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)


<a id="method-capi_2f65aff226b70296"></a>
## `llhttp_set_lenient_header_value_relaxed`

Enables/disables relaxed handling of unusual characters in header values.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for header value relaxed; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_header_value_relaxed ( llhttp_t * parser , int enabled )
```

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_header_value_relaxed`](../net.lm2#L18945):**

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

**C implementation:** [api.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-319)

Source: [llhttp.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-902) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-917) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-902) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:917 (llhttp: llhttp_set_lenient_header_value_relaxed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-917) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)


<a id="method-capi_a16a82699c0d314d"></a>
## `llhttp_set_lenient_headers`

Enables/disables lenient header value parsing (disabled by default).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for headers; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_headers ( llhttp_t * parser , int enabled )
```

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_headers`](../net.lm2#L18953):**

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

**C implementation:** [api.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-237)

Source: [llhttp.h:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-769) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-780) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-769) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:780 (llhttp: llhttp_set_lenient_headers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-780) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)


<a id="method-capi_20ccef48c479b0ae"></a>
## `llhttp_set_lenient_keep_alive`

Enables/disables lenient handling of `Connection: close` and HTTP/1.0 requests responses.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for keep alive; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_keep_alive ( llhttp_t * parser , int enabled )
```

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_keep_alive`](../net.lm2#L18961):**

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

**C implementation:** [api.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-255)

Source: [llhttp.h:798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-798) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-811) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-798) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:811 (llhttp: llhttp_set_lenient_keep_alive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-811) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)


<a id="method-capi_e62e46677a3b5632"></a>
## `llhttp_set_lenient_optional_cr_before_lf`

Enables/disables lenient handling of line separators.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for optional cr before lf; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_optional_cr_before_lf ( llhttp_t * parser , int enabled )
```

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_optional_cr_before_lf`](../net.lm2#L18970):**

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

**C implementation:** [api.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-303)

Source: [llhttp.h:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-865) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-876) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-865) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:876 (llhttp: llhttp_set_lenient_optional_cr_before_lf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-876) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)


<a id="method-capi_90ba1eeeada926c5"></a>
## `llhttp_set_lenient_optional_crlf_after_chunk`

Enables/disables lenient handling of chunks not separated via CRLF.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for optional crlf after chunk; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_optional_crlf_after_chunk ( llhttp_t * parser , int enabled )
```

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_optional_crlf_after_chunk`](../net.lm2#L18979):**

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

**C implementation:** [api.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-295)

Source: [llhttp.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-878) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-888) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-878) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:888 (llhttp: llhttp_set_lenient_optional_crlf_after_chunk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-888) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)


<a id="method-capi_511bdfd169943041"></a>
## `llhttp_set_lenient_optional_lf_after_cr`

Enables/disables lenient handling of incomplete CRLF sequences.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for optional lf after cr; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_optional_lf_after_cr ( llhttp_t * parser , int enabled )
```

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_optional_lf_after_cr`](../net.lm2#L18988):**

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

**C implementation:** [api.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-287)

Source: [llhttp.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-853) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-863) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-853) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:863 (llhttp: llhttp_set_lenient_optional_lf_after_cr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-863) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)


<a id="method-capi_f59ed200d23fba79"></a>
## `llhttp_set_lenient_spaces_after_chunk_size`

Enables/disables lenient handling of spaces after chunk size.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for spaces after chunk size; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_spaces_after_chunk_size ( llhttp_t * parser , int enabled )
```

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_spaces_after_chunk_size`](../net.lm2#L18997):**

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

**C implementation:** [api.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-311)

Source: [llhttp.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-890) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-900) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-890) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:900 (llhttp: llhttp_set_lenient_spaces_after_chunk_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-900) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)


<a id="method-capi_fcf723fd88c9d9c8"></a>
## `llhttp_set_lenient_transfer_encoding`

Enables/disables lenient handling of `Transfer-Encoding` header.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for transfer encoding; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_transfer_encoding ( llhttp_t * parser , int enabled )
```

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_transfer_encoding`](../net.lm2#L19005):**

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

**C implementation:** [api.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-263)

Source: [llhttp.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-813) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-826) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-813) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:826 (llhttp: llhttp_set_lenient_transfer_encoding)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-826) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)


<a id="method-capi_7b71ad9fa2ab275f"></a>
## `llhttp_set_lenient_version`

Enables/disables lenient handling of HTTP version.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for version; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_version ( llhttp_t * parser , int enabled )
```

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_version`](../net.lm2#L19013):**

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

**C implementation:** [api.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-271)

Source: [llhttp.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-828) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-838) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919) · [llhttp.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-828) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:838 (llhttp: llhttp_set_lenient_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-838) · [LMX adapter: net.lm2:18919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18919)


<a id="method-capi_0d0f1e482e7441f8"></a>
## `llhttp_settings_init`

Initialize the settings object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `settings` | `@llhttp_settings_t` | Callback table for HTTP message boundaries, URLs, headers, body chunks and completion. † |

```c
LLHTTP_EXPORT void llhttp_settings_init ( llhttp_settings_t * settings )
```

**Native result:** `void`.

**Call shape [`llhttp_settings_init`](../net.lm2#L19101):**

```lm2
net\http\llhttp\llhttp_settings_init(input_settings)
```

**C implementation:** [api.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-130)

Source: [llhttp.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-658) · [LMX adapter: net.lm2:19095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19095) · [llhttp.h:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-660) · [LMX adapter: net.lm2:19095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19095) · [llhttp.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-658) · [LMX adapter: net.lm2:19095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19095)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:660 (llhttp: llhttp_settings_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-660) · [LMX adapter: net.lm2:19095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19095)


<a id="method-capi_340745d72b699f0f"></a>
## `llhttp_should_keep_alive`

Returns `1` if there might be any other messages following the last that was successfully parsed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `const: @llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `int`.

```c
LLHTTP_EXPORT int llhttp_should_keep_alive ( const llhttp_t * parser )
```

**Native result:** `int`.

**Call shape [`llhttp_should_keep_alive`](../net.lm2#L19068):**

```lm2
net\http\llhttp\llhttp_should_keep_alive(input_parser)
```

**C implementation:** [http.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fhttp.c&lang=en#line-156)

Source: [llhttp.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-698) · [LMX adapter: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053) · [llhttp.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-702) · [LMX adapter: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053) · [llhttp.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-698) · [LMX adapter: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:702 (llhttp: llhttp_should_keep_alive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-702) · [LMX adapter: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053)


<a id="method-capi_5d02424bac4b456d"></a>
## `llhttp_status_name`

Returns textual name of HTTP status

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `status` | `llhttp_status_t` | HTTP status-code enumeration whose textual name is requested. † |

**LMX result type:** `const: @char`.

```c
LLHTTP_EXPORT const char * llhttp_status_name ( llhttp_status_t status )
```

**Native result:** `const char *`.

**Call shape [`llhttp_status_name`](../net.lm2#L18836):**

```lm2
net\http\llhttp\llhttp_status_name(input_status)
```

**C implementation:** [api.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-227)

Source: [llhttp.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-765) · [LMX adapter: net.lm2:18830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18830) · [llhttp.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-767) · [LMX adapter: net.lm2:18830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18830) · [llhttp.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-765) · [LMX adapter: net.lm2:18830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18830)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [C source: llhttp.h:767 (llhttp: llhttp_status_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Finclude%2Fllhttp.h&lang=en#line-767) · [LMX adapter: net.lm2:18830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18830)
