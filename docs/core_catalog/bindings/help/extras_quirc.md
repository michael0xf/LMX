# extras:quirc — method reference

Pinned source version: `v1.2`. License: ISC.

<a id="example"></a>
## LMX example · `quirc_count`

Set all pixels of a 32 × 32 image to white (255) and finish detection with `quirc_end`. Check whether there is anything to decode.

```lm2
FoundQr:
    @image\code\quirc\const_struct_quirc: decoder
    return: int
    run:
        int: count image\code\quirc\quirc_count(decoder)
        return: count > 0
```

The image contains zero codes. There is no item at index 0 to extract.

[`quirc_count`](#method-capi_ec93b02db9ed6c17)

## Practical examples

- [Read a QR code from an in-memory image](#scenario-more_systems_quirc_read_code)

## Function examples

[`quirc_version`](#worked-capi_8f7438bdf0f21bf5)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_03f6ef7bc55621cb"></a>
## `quirc_begin`

These functions are used to process images for QR-code recognition. quirc_begin() must first be called to obtain access to a buffer into which the input image should be placed. Optionally, the current width and height may be returned.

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

**Native result:** `uint8_t *`.

**Call shape [`quirc_begin`](../image.lm2#L2183):**

```lm2
image\code\quirc\quirc_begin(input_q input_w input_h)
```

<details>
<summary>Details from the library documentation</summary>

After filling the buffer, quirc_end() should be called to process
the image for QR-code recognition. The locations and content of each
code may be obtained using accessor functions described below.

</details>

**C implementation:** [identify.c:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=en#line-1090)

Source: [quirc.h:47](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L47) · [quirc.h:56](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L56) · [quirc.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L56)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_begin](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L56)


<a id="method-capi_ec93b02db9ed6c17"></a>
## `quirc_count`

Return the number of QR-codes identified in the last processed image.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@const_struct_quirc` | QR-code recognizer holding the image and detected-code state. † |

**LMX result type:** `int`.

```c
int quirc_count ( const struct quirc * q )
```

**Native result:** `int`.

**Call shape [`quirc_count`](../image.lm2#L2234):**

```lm2
image\code\quirc\quirc_count(input_q)
```

**C implementation:** [quirc.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-143)

Source: [quirc.h:158](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L158) · [quirc.h:161](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L161) · [quirc.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L161)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_count](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L161)


<a id="method-capi_e61edb7fe7deb593"></a>
## `quirc_decode`

Decode a QR-code, returning the payload data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `@const_struct_quirc_code` | Detected QR grid to decode. † |
| `data` | `@struct_quirc_data` | Result structure receiving decoded QR data and symbol metadata. † |

**LMX result type:** `quirc_decode_error_t`.

```c
quirc_decode_error_t quirc_decode ( const struct quirc_code * code , struct quirc_data * data )
```

**Native result:** `quirc_decode_error_t`.

**Call shape [`quirc_decode`](../image.lm2#L2137):**

```lm2
image\code\quirc\quirc_decode(input_code input_data)
```

**C implementation:** [decode.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fdecode.c&lang=en#line-883)

Source: [quirc.h:167](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L167) · [quirc.h:168](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L168) · [quirc.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L168)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_decode](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L168)


<a id="method-capi_4138438764bdc40f"></a>
## `quirc_destroy`

Destroy a QR-code recognizer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@struct_quirc` | QR-code recognizer holding the image and detected-code state. † |

```c
void quirc_destroy ( struct quirc * q )
```

**Native result:** `void`.

**Call shape [`quirc_destroy`](../image.lm2#L2244):**

```lm2
image\code\quirc\quirc_destroy(input_q)
```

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

**C implementation:** [identify.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=en#line-1104)

Source: [quirc.h:57](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L57) · [quirc.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L57)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_end](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L57)


<a id="method-capi_924cbcce0b44151b"></a>
## `quirc_extract`

Extract the QR-code specified by the given index.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@const_struct_quirc` | QR-code recognizer holding the image and detected-code state. † |
| `index` | `int` | Index of the detected QR code to extract. † |
| `code` | `@struct_quirc_code` | Result structure receiving the detected QR grid and corner coordinates. † |

```c
void quirc_extract ( const struct quirc * q , int index , struct quirc_code * code )
```

**Native result:** `void`.

**Call shape [`quirc_extract`](../image.lm2#L2151):**

```lm2
image\code\quirc\quirc_extract(input_q input_index input_code)
```

**C implementation:** [identify.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=en#line-1118)

Source: [quirc.h:163](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L163) · [quirc.h:164](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L164) · [quirc.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L164)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_extract](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L164)


<a id="method-capi_8965102ceee75c04"></a>
## `quirc_flip`

Flip a QR-code according to optional mirror feature of ISO 18004:2015

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `@struct_quirc_code` | Detected QR grid to mirror in place before decoding. † |

```c
void quirc_flip ( struct quirc_code * code )
```

**Native result:** `void`.

**Call shape [`quirc_flip`](../image.lm2#L2259):**

```lm2
image\code\quirc\quirc_flip(input_code)
```

**C implementation:** [decode.c:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fdecode.c&lang=en#line-935)

Source: [quirc.h:171](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L171) · [quirc.h:172](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L172) · [quirc.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L172)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_flip](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L172)


<a id="method-capi_10f25b8a0ab13248"></a>
## `quirc_new`

Construct a new QR-code recognizer. This function will return NULL if sufficient memory could not be allocated.

### Arguments

No arguments.

**LMX result type:** `@struct_quirc`.

```c
struct quirc * quirc_new ( void )
```

**Native result:** `struct quirc *`.

**Call shape [`quirc_new`](../image.lm2#L2202):**

```lm2
image\code\quirc\quirc_new()
```

**C implementation:** [quirc.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-26)

Source: [quirc.h:31](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L31) · [quirc.h:34](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L34)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_new](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L34)

<a id="scenario-more_systems_quirc_read_code"></a>
**Read a QR code from an in-memory image**

Build a QR code for “LMX” and draw black squares with a white border. quirc receives an ordinary greyscale image with one byte per pixel.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/extras_quirc.lm2"
include: "../bindings/extensions/qrcodegen.lm2"

MoreSystemsQuircReadCode:
    return: int
    run:
        @image\code\quirc\struct_quirc: reader image\code\quirc\quirc_new()
        Standard\assert(reader != 0)
        [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uchar: temporary
        [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uchar: qr
        Standard\assert(image\code\qrcodegen\qrcodegen_encodeText("LMX" @temporary[0] @qr[0] QrcodeNative\qrcodegen_Ecc_LOW() 1 1 QrcodeNative\qrcodegen_Mask_0() 0))
        int: modules image\code\qrcodegen\qrcodegen_getSize(@qr[0])
        int: side (modules + 8) * 4
        Standard\assert(image\code\quirc\quirc_resize(reader side side) = 0)
        int: width 0
        int: height 0
        @uchar: pixels image\code\quirc\quirc_begin(reader @width @height)
        Standard\assert(pixels != 0 && width = side && height = side)
        Standard\memset(pixels 255 side * side)
        int: y 0
        while: y < modules
            int: x 0
            while: x < modules
                if: image\code\qrcodegen\qrcodegen_getModule(@qr[0] x y)
                    int: dy 0
                    while: dy < 4
                        int: dx 0
                        while: dx < 4
                            pixels[((y + 4) * 4 + dy) * side + (x + 4) * 4 + dx] := 0
                            dx += 1
                        dy += 1
                x += 1
            y += 1
        image\code\quirc\quirc_end(reader)
        Standard\assert(image\code\quirc\quirc_count(reader) = 1)
        image\code\quirc\struct_quirc_code: code
        image\code\quirc\struct_quirc_data: data
        image\code\quirc\quirc_extract(reader 0 @code)
        Standard\assert(image\code\quirc\quirc_decode(@code @data) = QuircNative\QUIRC_SUCCESS())
        Standard\assert(data\payload_len = 3 && Standard\memcmp(data\payload "LMX" 3) = 0)
        image\code\quirc\quirc_destroy(reader)
        Standard\puts("QR decoded text = LMX")
        return: 0
```

The detector finds one QR code and decoding returns the three original bytes LMX. A 4 × 4 scale makes each module clear.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_quirc_read_code.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_quirc_read_code.lm3&lang=en&ref=main#line-1)


<a id="method-capi_b1a990fe277e9878"></a>
## `quirc_resize`

Resize the QR-code recognizer. The size of an image must be specified before codes can be analyzed.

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

**Native result:** `int`.

**Call shape [`quirc_resize`](../image.lm2#L2166):**

```lm2
image\code\quirc\quirc_resize(input_q input_w input_h)
```

<details>
<summary>Details from the library documentation</summary>

This function returns 0 on success, or -1 if sufficient memory could
not be allocated.

</details>

**C implementation:** [quirc.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-48)

Source: [quirc.h:39](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L39) · [quirc.h:45](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L45) · [quirc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L45)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_resize](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L45)


<a id="method-capi_b0acb2607813b0a1"></a>
## `quirc_strerror`

Return a string error message for an error code.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `quirc_decode_error_t` | QR decoding error code to describe. † |

**LMX result type:** `const_char_ptr`.

```c
const char * quirc_strerror ( quirc_decode_error_t err )
```

**Native result:** `const char *`.

**Call shape [`quirc_strerror`](../image.lm2#L2223):**

```lm2
image\code\quirc\quirc_strerror(input_err)
```

**C implementation:** [quirc.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-159)

Source: [quirc.h:77](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L77) · [quirc.h:78](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L78) · [quirc.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L78)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_strerror](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L78)


<a id="method-capi_8f7438bdf0f21bf5"></a>
## `quirc_version`

Obtain the library version string.

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
const char * quirc_version ( void )
```

**Native result:** `const char *`.

**Call shape [`quirc_version`](../image.lm2#L2193):**

```lm2
image\code\quirc\quirc_version()
```

<a id="worked-capi_8f7438bdf0f21bf5"></a>
**LMX example · `quirc_version`**

Save the address returned by `quirc_version` and check it before accessing the data.

```lm2
const_char_ptr: address image\code\quirc\quirc_version()
int: hasAddress address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [quirc.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-21)

Source: [quirc.h:28](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L28) · [quirc.h:29](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L29)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_version](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L29)
