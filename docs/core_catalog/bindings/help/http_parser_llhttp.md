# http_parser:llhttp — method reference

Pinned source version: `9.4.4`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_f5f553635dd4a66a"></a>
## `llhttp__internal_execute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@llhttp__internal_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `p` | `const_char_ptr` | Beginning/current position of the input byte span consumed by the generated HTTP parser. † |
| `endp` | `const_char_ptr` | One-past-the-end pointer delimiting the available HTTP input span. † |

**LMX result type:** `int`.

```c
int llhttp__internal_execute ( llhttp__internal_t * s , const char * p , const char * endp )
```

**Native result:** `int`.

**Call shape [`llhttp__internal_execute`](../net.lm2#L18427):**

```lm2
net\http\llhttp\llhttp__internal_execute(input_s input_p input_endp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [llhttp.c:10162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fllhttp.c&lang=en#line-10162)

Source: [llhttp.h:43](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L43)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp__internal_execute](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L43)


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

**Call shape [`llhttp__internal_init`](../net.lm2#L18607):**

```lm2
net\http\llhttp\llhttp__internal_init(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [llhttp.c:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fllhttp.c&lang=en#line-1214)

Source: [llhttp.h:42](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L42)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp__internal_init](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L42)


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

**Call shape [`llhttp_alloc`](../net.lm2#L18413):**

```lm2
net\http\llhttp\llhttp_alloc(input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-71)

Source: [llhttp.h:629](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L629)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_alloc](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L629)


<a id="method-capi_e06e464571eb92f6"></a>
## `llhttp_errno_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `llhttp_errno_t` | Parser error enumeration whose diagnostic name is requested. † |

**LMX result type:** `const_char_ptr`.

```c
LLHTTP_EXPORT const char * llhttp_errno_name ( llhttp_errno_t err )
```

Returns textual name of error code

**Native result:** `const char *`.

**Call shape [`llhttp_errno_name`](../net.lm2#L18331):**

```lm2
net\http\llhttp\llhttp_errno_name(input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-208)

Source: [llhttp.h:757](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L757) · [llhttp.h:759](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L759) · [llhttp.h:757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L757)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_errno_name](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L759)


<a id="method-capi_44faeddefb6da093"></a>
## `llhttp_execute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `data` | `const_char_ptr` | Next chunk of raw HTTP message bytes to parse. † |
| `len` | `size_t` | Length of the supplied HTTP input chunk in bytes. † |

**LMX result type:** `llhttp_errno_t`.

```c
LLHTTP_EXPORT llhttp_errno_t llhttp_execute ( llhttp_t * parser , const char * data , size_t len )
```

Parse full or partial request/response, invoking user callbacks along the way.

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

**Native result:** `llhttp_errno_t`.

**Call shape [`llhttp_execute`](../net.lm2#L18455):**

```lm2
net\http\llhttp\llhttp_execute(input_parser input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-125)

Source: [llhttp.h:662](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L662) · [llhttp.h:679](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L679) · [llhttp.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L662)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_execute](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L679)


<a id="method-capi_9dded0483d0a4c93"></a>
## `llhttp_finish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `llhttp_errno_t`.

```c
LLHTTP_EXPORT llhttp_errno_t llhttp_finish ( llhttp_t * parser )
```

This method should be called when the other side has no further bytes to send (e.g. shutdown of readable side of the TCP connection.)

Requests without `Content-Length` and other messages might require treating
all incoming bytes as the part of the body, up to the last byte of the
connection. This method will invoke `on_message_complete()` callback if the
request was terminated safely. Otherwise a error code would be returned.

**Native result:** `llhttp_errno_t`.

**Call shape [`llhttp_finish`](../net.lm2#L18638):**

```lm2
net\http\llhttp\llhttp_finish(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-135)

Source: [llhttp.h:681](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L681) · [llhttp.h:690](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L690) · [llhttp.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L681)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_finish](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L690)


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

**Call shape [`llhttp_free`](../net.lm2#L18676):**

```lm2
net\http\llhttp\llhttp_free(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-77)

Source: [llhttp.h:632](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L632)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_free](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L632)


<a id="method-capi_8c3ca10bcbee7957"></a>
## `llhttp_get_errno`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@const_llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `llhttp_errno_t`.

```c
LLHTTP_EXPORT llhttp_errno_t llhttp_get_errno ( const llhttp_t * parser )
```

Returns the latest return error

**Native result:** `llhttp_errno_t`.

**Call shape [`llhttp_get_errno`](../net.lm2#L18597):**

```lm2
net\http\llhttp\llhttp_get_errno(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-188)

Source: [llhttp.h:729](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L729) · [llhttp.h:731](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L731) · [llhttp.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L729)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_get_errno](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L731)


<a id="method-capi_2652da1b85bbb3c2"></a>
## `llhttp_get_error_pos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@const_llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `const_char_ptr`.

```c
LLHTTP_EXPORT const char * llhttp_get_error_pos ( const llhttp_t * parser )
```

Returns the pointer to the last parsed byte before the returned error. The pointer is relative to the `data` argument of `llhttp_execute()`.

Note: this method might be useful for counting the number of parsed bytes.

**Native result:** `const char *`.

**Call shape [`llhttp_get_error_pos`](../net.lm2#L18564):**

```lm2
net\http\llhttp\llhttp_get_error_pos(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-203)

Source: [llhttp.h:749](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L749) · [llhttp.h:755](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L755) · [llhttp.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L749)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_get_error_pos](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L755)


<a id="method-capi_33af83e51fa6f6e4"></a>
## `llhttp_get_error_reason`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@const_llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `const_char_ptr`.

```c
LLHTTP_EXPORT const char * llhttp_get_error_reason ( const llhttp_t * parser )
```

Returns the verbal explanation of the latest returned error.

Note: User callback should set error reason when returning the error. See
`llhttp_set_error_reason()` for details.

**Native result:** `const char *`.

**Call shape [`llhttp_get_error_reason`](../net.lm2#L18570):**

```lm2
net\http\llhttp\llhttp_get_error_reason(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-193)

Source: [llhttp.h:733](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L733) · [llhttp.h:739](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L739) · [llhttp.h:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L733)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_get_error_reason](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L739)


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

**Call shape [`llhttp_get_http_major`](../net.lm2#L18647):**

```lm2
net\http\llhttp\llhttp_get_http_major(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-89)

Source: [llhttp.h:638](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L638)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_get_http_major](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L638)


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

**Call shape [`llhttp_get_http_minor`](../net.lm2#L18652):**

```lm2
net\http\llhttp\llhttp_get_http_minor(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-93)

Source: [llhttp.h:641](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L641)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_get_http_minor](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L641)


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

**Call shape [`llhttp_get_method`](../net.lm2#L18657):**

```lm2
net\http\llhttp\llhttp_get_method(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-97)

Source: [llhttp.h:644](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L644)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_get_method](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L644)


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

**Call shape [`llhttp_get_status_code`](../net.lm2#L18627):**

```lm2
net\http\llhttp\llhttp_get_status_code(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-101)

Source: [llhttp.h:647](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L647)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_get_status_code](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L647)


<a id="method-capi_a7b3dc8ff7a08572"></a>
## `llhttp_get_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `uint8_t`.

```c
LLHTTP_EXPORT uint8_t llhttp_get_type ( llhttp_t * parser )
```

Some getters required to get stuff from the parser

**Native result:** `uint8_t`.

**Call shape [`llhttp_get_type`](../net.lm2#L18663):**

```lm2
net\http\llhttp\llhttp_get_type(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-85)

Source: [api.c:83](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/src/api.c#L83) · [llhttp.h:635](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L635) · [api.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/src/api.c#L83)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_get_type](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L635)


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

**Call shape [`llhttp_get_upgrade`](../net.lm2#L18668):**

```lm2
net\http\llhttp\llhttp_get_upgrade(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-105)

Source: [llhttp.h:650](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L650)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_get_upgrade](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L650)


<a id="method-capi_81f11b0f8196b67b"></a>
## `llhttp_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `type` | `llhttp_type_t` | Whether the parser processes HTTP requests, responses, or detects either message kind. † |
| `settings` | `@const_llhttp_settings_t` | Callback table for HTTP message boundaries, URLs, headers, body chunks and completion. † |

```c
LLHTTP_EXPORT void llhttp_init ( llhttp_t * parser , llhttp_type_t type , const llhttp_settings_t * settings )
```

Initialize the parser with specific type and user settings.

NOTE: lifetime of `settings` has to be at least the same as the lifetime of
the `parser` here. In practice, `settings` has to be either a static
variable or be allocated with `malloc`, `new`, etc.

**Native result:** `void`.

**Call shape [`llhttp_init`](../net.lm2#L18552):**

```lm2
net\http\llhttp\llhttp_init(input_parser input_type input_settings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-33)

Source: [llhttp.h:618](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L618) · [llhttp.h:625](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L625) · [llhttp.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L618)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_init](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L625)


<a id="method-capi_f7713a0b53f9415e"></a>
## `llhttp_message_needs_eof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@const_llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `int`.

```c
LLHTTP_EXPORT int llhttp_message_needs_eof ( const llhttp_t * parser )
```

Returns `1` if the incoming message is parsed until the last byte, and has to be completed by calling `llhttp_finish()` on EOF

**Native result:** `int`.

**Call shape [`llhttp_message_needs_eof`](../net.lm2#L18581):**

```lm2
net\http\llhttp\llhttp_message_needs_eof(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [http.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fhttp.c&lang=en#line-129)

Source: [llhttp.h:692](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L692) · [llhttp.h:696](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L696) · [llhttp.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L692)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_message_needs_eof](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L696)


<a id="method-capi_ce7f75bb3e5c46ef"></a>
## `llhttp_method_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `method` | `llhttp_method_t` | HTTP method enumeration whose textual name is requested. † |

**LMX result type:** `const_char_ptr`.

```c
LLHTTP_EXPORT const char * llhttp_method_name ( llhttp_method_t method )
```

Returns textual name of HTTP method

**Native result:** `const char *`.

**Call shape [`llhttp_method_name`](../net.lm2#L18352):**

```lm2
net\http\llhttp\llhttp_method_name(input_method)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-218)

Source: [llhttp.h:761](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L761) · [llhttp.h:763](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L763) · [llhttp.h:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L761)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_method_name](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L763)


<a id="method-capi_9244f9399ac426ee"></a>
## `llhttp_pause`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

```c
LLHTTP_EXPORT void llhttp_pause ( llhttp_t * parser )
```

Make further calls of `llhttp_execute()` return `HPE_PAUSED` and set appropriate error reason.

Important: do not call this from user callbacks! User callbacks must return
`HPE_PAUSED` if pausing is required.

**Native result:** `void`.

**Call shape [`llhttp_pause`](../net.lm2#L18682):**

```lm2
net\http\llhttp\llhttp_pause(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-160)

Source: [llhttp.h:704](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L704) · [llhttp.h:711](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L711) · [llhttp.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L704)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_pause](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L711)


<a id="method-capi_131c4ec415023bfc"></a>
## `llhttp_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

```c
LLHTTP_EXPORT void llhttp_reset ( llhttp_t * parser )
```

Reset an already initialized parser back to the start state, preserving the existing parser type, callback settings, user data, and lenient flags.

**Native result:** `void`.

**Call shape [`llhttp_reset`](../net.lm2#L18689):**

```lm2
net\http\llhttp\llhttp_reset(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-110)

Source: [llhttp.h:652](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L652) · [llhttp.h:656](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L656) · [llhttp.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L652)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_reset](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L656)


<a id="method-capi_e73446591ec4684b"></a>
## `llhttp_resume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

```c
LLHTTP_EXPORT void llhttp_resume ( llhttp_t * parser )
```

Might be called to resume the execution after the pause in user's callback. See `llhttp_execute()` above for details.

Call this only if `llhttp_execute()` returns `HPE_PAUSED`.

**Native result:** `void`.

**Call shape [`llhttp_resume`](../net.lm2#L18696):**

```lm2
net\http\llhttp\llhttp_resume(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-170)

Source: [llhttp.h:713](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L713) · [llhttp.h:719](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L719) · [llhttp.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L713)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_resume](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L719)


<a id="method-capi_da432670d3a41cd0"></a>
## `llhttp_resume_after_upgrade`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

```c
LLHTTP_EXPORT void llhttp_resume_after_upgrade ( llhttp_t * parser )
```

Might be called to resume the execution after the pause in user's callback. See `llhttp_execute()` above for details.

Call this only if `llhttp_execute()` returns `HPE_PAUSED_UPGRADE`

**Native result:** `void`.

**Call shape [`llhttp_resume_after_upgrade`](../net.lm2#L18703):**

```lm2
net\http\llhttp\llhttp_resume_after_upgrade(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-179)

Source: [llhttp.h:721](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L721) · [llhttp.h:727](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L727) · [llhttp.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L721)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_resume_after_upgrade](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L727)


<a id="method-capi_0bae8ba3bb81dc31"></a>
## `llhttp_set_error_reason`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `reason` | `const_char_ptr` | Diagnostic text associated with the parser error or user-requested pause. † |

```c
LLHTTP_EXPORT void llhttp_set_error_reason ( llhttp_t * parser , const char * reason )
```

Assign verbal description to the returned error. Must be called in user callbacks right before returning the errno.

Note: `HPE_USER` error code might be useful in user callbacks.

**Native result:** `void`.

**Call shape [`llhttp_set_error_reason`](../net.lm2#L18440):**

```lm2
net\http\llhttp\llhttp_set_error_reason(input_parser input_reason)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-198)

Source: [llhttp.h:741](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L741) · [llhttp.h:747](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L747) · [llhttp.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L741)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_set_error_reason](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L747)


<a id="method-capi_cc46b76c10d86535"></a>
## `llhttp_set_lenient_chunked_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for chunked length; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_chunked_length ( llhttp_t * parser , int enabled )
```

Enables/disables lenient handling of conflicting `Transfer-Encoding` and `Content-Length` headers (disabled by default).

Normally `llhttp` would error when `Transfer-Encoding` is present in
conjunction with `Content-Length`. This error is important to prevent HTTP
request smuggling, but may be less desirable for small number of cases
involving legacy servers.

**Enabling this flag can pose a security issue since you will be exposed to
request smuggling attacks. USE WITH CAUTION!**

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_chunked_length`](../net.lm2#L18468):**

```lm2
net\http\llhttp\llhttp_set_lenient_chunked_length(input_parser input_enabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-246)

Source: [llhttp.h:783](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L783) · [llhttp.h:795](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L795) · [llhttp.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L783)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_set_lenient_chunked_length](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L795)


<a id="method-capi_ee52d82ef39b5ba7"></a>
## `llhttp_set_lenient_data_after_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for data after close; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_data_after_close ( llhttp_t * parser , int enabled )
```

Enables/disables lenient handling of additional data received after a message ends and keep-alive is disabled.

Normally `llhttp` would error when additional unexpected data is received if the message
contains the `Connection` header with `close` value.
With this flag the extra data will discarded without throwing an error.

**Enabling this flag can pose a security issue since you will be exposed to
poisoning attacks. USE WITH CAUTION!**

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_data_after_close`](../net.lm2#L18475):**

```lm2
net\http\llhttp\llhttp_set_lenient_data_after_close(input_parser input_enabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-279)

Source: [llhttp.h:840](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L840) · [llhttp.h:851](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L851) · [llhttp.h:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L840)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_set_lenient_data_after_close](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L851)


<a id="method-capi_2f65aff226b70296"></a>
## `llhttp_set_lenient_header_value_relaxed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for header value relaxed; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_header_value_relaxed ( llhttp_t * parser , int enabled )
```

Enables/disables relaxed handling of unusual characters in header values.

RFC 9110 describes NULL, CR and LF as 'dangerous' and says they MUST be
rejected, while other control characters are merely 'invalid' and discouraged,
and are explicitly allowed by other standards (e.g. WHATWG Fetch) and
in surprisingly common use on the web.

This flag enables these 'invalid but common' characters, aiming to
maximize compatibility without enabling any potentially dangerous scenarios.

Unlike `llhttp_set_lenient_headers()`, this does NOT enable any other
potentially unsafe behaviors (like accepting whitespace before colons
or after the start line).

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_header_value_relaxed`](../net.lm2#L18482):**

```lm2
net\http\llhttp\llhttp_set_lenient_header_value_relaxed(input_parser input_enabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-319)

Source: [llhttp.h:902](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L902) · [llhttp.h:917](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L917) · [llhttp.h:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L902)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_set_lenient_header_value_relaxed](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L917)


<a id="method-capi_a16a82699c0d314d"></a>
## `llhttp_set_lenient_headers`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for headers; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_headers ( llhttp_t * parser , int enabled )
```

Enables/disables lenient header value parsing (disabled by default).

Lenient parsing disables header value token checks, extending llhttp's
protocol support to highly non-compliant clients/server. No
`HPE_INVALID_HEADER_TOKEN` will be raised for incorrect header values when
lenient parsing is "on".

**Enabling this flag can pose a security issue since you will be exposed to
request smuggling attacks. USE WITH CAUTION!**

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_headers`](../net.lm2#L18489):**

```lm2
net\http\llhttp\llhttp_set_lenient_headers(input_parser input_enabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-237)

Source: [llhttp.h:769](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L769) · [llhttp.h:780](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L780) · [llhttp.h:769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L769)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_set_lenient_headers](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L780)


<a id="method-capi_20ccef48c479b0ae"></a>
## `llhttp_set_lenient_keep_alive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for keep alive; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_keep_alive ( llhttp_t * parser , int enabled )
```

Enables/disables lenient handling of `Connection: close` and HTTP/1.0 requests responses.

Normally `llhttp` would error on (in strict mode) or discard (in loose mode)
the HTTP request/response after the request/response with `Connection: close`
and `Content-Length`. This is important to prevent cache poisoning attacks,
but might interact badly with outdated and insecure clients. With this flag
the extra request/response will be parsed normally.

**Enabling this flag can pose a security issue since you will be exposed to
poisoning attacks. USE WITH CAUTION!**

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_keep_alive`](../net.lm2#L18496):**

```lm2
net\http\llhttp\llhttp_set_lenient_keep_alive(input_parser input_enabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-255)

Source: [llhttp.h:798](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L798) · [llhttp.h:811](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L811) · [llhttp.h:798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L798)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_set_lenient_keep_alive](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L811)


<a id="method-capi_e62e46677a3b5632"></a>
## `llhttp_set_lenient_optional_cr_before_lf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for optional cr before lf; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_optional_cr_before_lf ( llhttp_t * parser , int enabled )
```

Enables/disables lenient handling of line separators.

Normally `llhttp` would error when a LF is not preceded by CR when terminating the
request line, the status line, the headers, a chunk header or a chunk data.
With this flag only a LF is required to terminate such sections.

**Enabling this flag can pose a security issue since you will be exposed to
request smuggling attacks. USE WITH CAUTION!**

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_optional_cr_before_lf`](../net.lm2#L18503):**

```lm2
net\http\llhttp\llhttp_set_lenient_optional_cr_before_lf(input_parser input_enabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-303)

Source: [llhttp.h:865](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L865) · [llhttp.h:876](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L876) · [llhttp.h:865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L865)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_set_lenient_optional_cr_before_lf](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L876)


<a id="method-capi_90ba1eeeada926c5"></a>
## `llhttp_set_lenient_optional_crlf_after_chunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for optional crlf after chunk; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_optional_crlf_after_chunk ( llhttp_t * parser , int enabled )
```

Enables/disables lenient handling of chunks not separated via CRLF.

Normally `llhttp` would error when after a chunk data a CRLF is missing before
starting a new chunk.
With this flag the new chunk can start immediately after the previous one.

**Enabling this flag can pose a security issue since you will be exposed to
request smuggling attacks. USE WITH CAUTION!**

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_optional_crlf_after_chunk`](../net.lm2#L18510):**

```lm2
net\http\llhttp\llhttp_set_lenient_optional_crlf_after_chunk(input_parser input_enabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-295)

Source: [llhttp.h:878](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L878) · [llhttp.h:888](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L888) · [llhttp.h:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L878)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_set_lenient_optional_crlf_after_chunk](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L888)


<a id="method-capi_511bdfd169943041"></a>
## `llhttp_set_lenient_optional_lf_after_cr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for optional lf after cr; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_optional_lf_after_cr ( llhttp_t * parser , int enabled )
```

Enables/disables lenient handling of incomplete CRLF sequences.

Normally `llhttp` would error when a CR is not followed by LF when terminating the
request line, the status line, the headers or a chunk header.
With this flag only a CR is required to terminate such sections.

**Enabling this flag can pose a security issue since you will be exposed to
request smuggling attacks. USE WITH CAUTION!**

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_optional_lf_after_cr`](../net.lm2#L18517):**

```lm2
net\http\llhttp\llhttp_set_lenient_optional_lf_after_cr(input_parser input_enabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-287)

Source: [llhttp.h:853](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L853) · [llhttp.h:863](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L863) · [llhttp.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L853)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_set_lenient_optional_lf_after_cr](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L863)


<a id="method-capi_f59ed200d23fba79"></a>
## `llhttp_set_lenient_spaces_after_chunk_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for spaces after chunk size; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_spaces_after_chunk_size ( llhttp_t * parser , int enabled )
```

Enables/disables lenient handling of spaces after chunk size.

Normally `llhttp` would error when after a chunk size is followed by one or more
spaces are present instead of a CRLF or `;`.
With this flag this check is disabled.

**Enabling this flag can pose a security issue since you will be exposed to
request smuggling attacks. USE WITH CAUTION!**

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_spaces_after_chunk_size`](../net.lm2#L18524):**

```lm2
net\http\llhttp\llhttp_set_lenient_spaces_after_chunk_size(input_parser input_enabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-311)

Source: [llhttp.h:890](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L890) · [llhttp.h:900](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L900) · [llhttp.h:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L890)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_set_lenient_spaces_after_chunk_size](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L900)


<a id="method-capi_fcf723fd88c9d9c8"></a>
## `llhttp_set_lenient_transfer_encoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for transfer encoding; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_transfer_encoding ( llhttp_t * parser , int enabled )
```

Enables/disables lenient handling of `Transfer-Encoding` header.

Normally `llhttp` would error when a `Transfer-Encoding` has `chunked` value
and another value after it (either in a single header or in multiple
headers whose value are internally joined using `, `).
This is mandated by the spec to reliably determine request body size and thus
avoid request smuggling.
With this flag the extra value will be parsed normally.

**Enabling this flag can pose a security issue since you will be exposed to
request smuggling attacks. USE WITH CAUTION!**

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_transfer_encoding`](../net.lm2#L18531):**

```lm2
net\http\llhttp\llhttp_set_lenient_transfer_encoding(input_parser input_enabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-263)

Source: [llhttp.h:813](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L813) · [llhttp.h:826](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L826) · [llhttp.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L813)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_set_lenient_transfer_encoding](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L826)


<a id="method-capi_7b71ad9fa2ab275f"></a>
## `llhttp_set_lenient_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |
| `enabled` | `int` | Enables the parser leniency option for version; zero keeps that strict parsing check. † |

```c
LLHTTP_EXPORT void llhttp_set_lenient_version ( llhttp_t * parser , int enabled )
```

Enables/disables lenient handling of HTTP version.

Normally `llhttp` would error when the HTTP version in the request or status line
is not `0.9`, `1.0`, `1.1` or `2.0`.
With this flag the invalid value will be parsed normally.

**Enabling this flag can pose a security issue since you will allow unsupported
HTTP versions. USE WITH CAUTION!**

**Native result:** `void`.

**Call shape [`llhttp_set_lenient_version`](../net.lm2#L18538):**

```lm2
net\http\llhttp\llhttp_set_lenient_version(input_parser input_enabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-271)

Source: [llhttp.h:828](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L828) · [llhttp.h:838](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L838) · [llhttp.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L828)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_set_lenient_version](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L838)


<a id="method-capi_0d0f1e482e7441f8"></a>
## `llhttp_settings_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `settings` | `@llhttp_settings_t` | Callback table for HTTP message boundaries, URLs, headers, body chunks and completion. † |

```c
LLHTTP_EXPORT void llhttp_settings_init ( llhttp_settings_t * settings )
```

Initialize the settings object

**Native result:** `void`.

**Call shape [`llhttp_settings_init`](../net.lm2#L18617):**

```lm2
net\http\llhttp\llhttp_settings_init(input_settings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-130)

Source: [llhttp.h:658](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L658) · [llhttp.h:660](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L660) · [llhttp.h:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L658)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_settings_init](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L660)


<a id="method-capi_340745d72b699f0f"></a>
## `llhttp_should_keep_alive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@const_llhttp_t` | HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data. † |

**LMX result type:** `int`.

```c
LLHTTP_EXPORT int llhttp_should_keep_alive ( const llhttp_t * parser )
```

Returns `1` if there might be any other messages following the last that was successfully parsed.

**Native result:** `int`.

**Call shape [`llhttp_should_keep_alive`](../net.lm2#L18587):**

```lm2
net\http\llhttp\llhttp_should_keep_alive(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [http.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fhttp.c&lang=en#line-156)

Source: [llhttp.h:698](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L698) · [llhttp.h:702](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L702) · [llhttp.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L698)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_should_keep_alive](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L702)


<a id="method-capi_5d02424bac4b456d"></a>
## `llhttp_status_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `status` | `llhttp_status_t` | HTTP status-code enumeration whose textual name is requested. † |

**LMX result type:** `const_char_ptr`.

```c
LLHTTP_EXPORT const char * llhttp_status_name ( llhttp_status_t status )
```

Returns textual name of HTTP status

**Native result:** `const char *`.

**Call shape [`llhttp_status_name`](../net.lm2#L18383):**

```lm2
net\http\llhttp\llhttp_status_name(input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fllhttp%2Fsrc%2Fapi.c&lang=en#line-227)

Source: [llhttp.h:765](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L765) · [llhttp.h:767](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L767) · [llhttp.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L765)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Repository: llhttp: llhttp_status_name](https://github.com/nodejs/llhttp/blob/816485216511b86459b2e6478190e14c38c14891/include/llhttp.h#L767)
