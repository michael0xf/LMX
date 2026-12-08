# extras:quirc — method reference

Pinned source version: `v1.2`. License: ISC.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_03f6ef7bc55621cb"></a>
## `quirc_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@struct_quirc` | QR-code recognizer holding the image and detected-code state. † |
| `w` | `@int` | Optional result location for the current input-image width. † |
| `h` | `@int` | Optional result location for the current input-image height. † |

**LMX result type:** `@uint8_t`.

```c
uint8_t * quirc_begin ( struct quirc * q , int * w , int * h )
```

These functions are used to process images for QR-code recognition. quirc_begin() must first be called to obtain access to a buffer into which the input image should be placed. Optionally, the current width and height may be returned.

After filling the buffer, quirc_end() should be called to process
the image for QR-code recognition. The locations and content of each
code may be obtained using accessor functions described below.

**Native result:** `uint8_t *`.

**Call shape [`quirc_begin`](../image.lm2#L2183):**

```lm2
image\code\quirc\quirc_begin(input_q input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [identify.c:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=en#line-1090)

Source: [quirc.h:47](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L47) · [quirc.h:56](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L56) · [quirc.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L56)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_begin](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L56)


<a id="method-capi_ec93b02db9ed6c17"></a>
## `quirc_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@const_struct_quirc` | QR-code recognizer holding the image and detected-code state. † |

**LMX result type:** `int`.

```c
int quirc_count ( const struct quirc * q )
```

Return the number of QR-codes identified in the last processed image.

**Native result:** `int`.

**Call shape [`quirc_count`](../image.lm2#L2234):**

```lm2
image\code\quirc\quirc_count(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [quirc.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-143)

Source: [quirc.h:158](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L158) · [quirc.h:161](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L161) · [quirc.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L161)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_count](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L161)


<a id="method-capi_e61edb7fe7deb593"></a>
## `quirc_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `@const_struct_quirc_code` | Detected QR grid to decode. † |
| `data` | `@struct_quirc_data` | Result structure receiving decoded QR data and symbol metadata. † |

**LMX result type:** `quirc_decode_error_t`.

```c
quirc_decode_error_t quirc_decode ( const struct quirc_code * code , struct quirc_data * data )
```

Decode a QR-code, returning the payload data.

**Native result:** `quirc_decode_error_t`.

**Call shape [`quirc_decode`](../image.lm2#L2137):**

```lm2
image\code\quirc\quirc_decode(input_code input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decode.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fdecode.c&lang=en#line-883)

Source: [quirc.h:167](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L167) · [quirc.h:168](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L168) · [quirc.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L168)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_decode](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L168)


<a id="method-capi_4138438764bdc40f"></a>
## `quirc_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@struct_quirc` | QR-code recognizer holding the image and detected-code state. † |

```c
void quirc_destroy ( struct quirc * q )
```

Destroy a QR-code recognizer.

**Native result:** `void`.

**Call shape [`quirc_destroy`](../image.lm2#L2244):**

```lm2
image\code\quirc\quirc_destroy(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [quirc.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-37)

Source: [quirc.h:36](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L36) · [quirc.h:37](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L37) · [quirc.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L37)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_destroy](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L37)


<a id="method-capi_8de134e55c0f39b8"></a>
## `quirc_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@struct_quirc` | QR-code recognizer holding the image and detected-code state. † |

```c
void quirc_end ( struct quirc * q )
```

**Native result:** `void`.

**Call shape [`quirc_end`](../image.lm2#L2249):**

```lm2
image\code\quirc\quirc_end(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [identify.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=en#line-1104)

Source: [quirc.h:57](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L57) · [quirc.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L57)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_end](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L57)


<a id="method-capi_924cbcce0b44151b"></a>
## `quirc_extract`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@const_struct_quirc` | QR-code recognizer holding the image and detected-code state. † |
| `index` | `int` | Index of the detected QR code to extract. † |
| `code` | `@struct_quirc_code` | Result structure receiving the detected QR grid and corner coordinates. † |

```c
void quirc_extract ( const struct quirc * q , int index , struct quirc_code * code )
```

Extract the QR-code specified by the given index.

**Native result:** `void`.

**Call shape [`quirc_extract`](../image.lm2#L2151):**

```lm2
image\code\quirc\quirc_extract(input_q input_index input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [identify.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=en#line-1118)

Source: [quirc.h:163](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L163) · [quirc.h:164](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L164) · [quirc.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L164)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_extract](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L164)


<a id="method-capi_8965102ceee75c04"></a>
## `quirc_flip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `@struct_quirc_code` | Detected QR grid to mirror in place before decoding. † |

```c
void quirc_flip ( struct quirc_code * code )
```

Flip a QR-code according to optional mirror feature of ISO 18004:2015

**Native result:** `void`.

**Call shape [`quirc_flip`](../image.lm2#L2259):**

```lm2
image\code\quirc\quirc_flip(input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decode.c:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fdecode.c&lang=en#line-935)

Source: [quirc.h:171](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L171) · [quirc.h:172](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L172) · [quirc.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L172)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_flip](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L172)


<a id="method-capi_10f25b8a0ab13248"></a>
## `quirc_new`

### Arguments

No arguments.

**LMX result type:** `@struct_quirc`.

```c
struct quirc * quirc_new ( void )
```

Construct a new QR-code recognizer. This function will return NULL if sufficient memory could not be allocated.

**Native result:** `struct quirc *`.

**Call shape [`quirc_new`](../image.lm2#L2202):**

```lm2
image\code\quirc\quirc_new()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [quirc.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-26)

Source: [quirc.h:31](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L31) · [quirc.h:34](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L34)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_new](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L34)


<a id="method-capi_b1a990fe277e9878"></a>
## `quirc_resize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@struct_quirc` | QR-code recognizer holding the image and detected-code state. † |
| `w` | `int` | New input-image width for the recognizer. † |
| `h` | `int` | New input-image height for the recognizer. † |

**LMX result type:** `int`.

```c
int quirc_resize ( struct quirc * q , int w , int h )
```

Resize the QR-code recognizer. The size of an image must be specified before codes can be analyzed.

This function returns 0 on success, or -1 if sufficient memory could
not be allocated.

**Native result:** `int`.

**Call shape [`quirc_resize`](../image.lm2#L2166):**

```lm2
image\code\quirc\quirc_resize(input_q input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [quirc.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-48)

Source: [quirc.h:39](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L39) · [quirc.h:45](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L45) · [quirc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L45)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_resize](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L45)


<a id="method-capi_b0acb2607813b0a1"></a>
## `quirc_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `quirc_decode_error_t` | QR decoding error code to describe. † |

**LMX result type:** `const_char_ptr`.

```c
const char * quirc_strerror ( quirc_decode_error_t err )
```

Return a string error message for an error code.

**Native result:** `const char *`.

**Call shape [`quirc_strerror`](../image.lm2#L2223):**

```lm2
image\code\quirc\quirc_strerror(input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [quirc.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-159)

Source: [quirc.h:77](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L77) · [quirc.h:78](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L78) · [quirc.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L78)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_strerror](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L78)


<a id="method-capi_8f7438bdf0f21bf5"></a>
## `quirc_version`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
const char * quirc_version ( void )
```

Obtain the library version string.

**Native result:** `const char *`.

**Call shape [`quirc_version`](../image.lm2#L2193):**

```lm2
image\code\quirc\quirc_version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [quirc.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-21)

Source: [quirc.h:28](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L28) · [quirc.h:29](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L29)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_version](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L29)
