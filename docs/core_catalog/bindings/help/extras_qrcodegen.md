# extras:qrcodegen — method reference

Pinned source version: `v1.8.0`. License: MIT.

<a id="example"></a>
## LMX example · `qrcodegen_isNumeric`

Check whether the C string `123456` fits the compact numeric mode of a QR code.

```lm2
NumericQr:
    const: @char: text
    return: native_bool
    run:
        return: image\code\qrcodegen\qrcodegen_isNumeric(text)
```

All six characters are digits, so the result is true. Adding a letter would require another mode.

[`qrcodegen_isNumeric`](#method-capi_4768e115539dce6b)

## Practical examples

- [Choose a QR size for binary data](#scenario-qr-binary-capacity)
- [Turn short text into a QR module grid](#scenario-qr-text-grid)

## Function examples

[`qrcodegen_getSize`](#worked-capi_be22a293de9daf6d) · [`qrcodegen_makeNumeric`](#worked-capi_d61d105219a1b755)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_32335b1553244aae"></a>
## `qrcodegen_calcSegmentBufferSize`

Returns the number of bytes (uint8_t) needed for the data buffer of a segment containing the given number of characters using the given mode.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mode` | `enum_qrcodegen_Mode` | QR data mode for the proposed segment. † |
| `numChars` | `size_t` | Number of segment characters; in byte mode this is the number of bytes, and in ECI mode it is zero. † |

**LMX result type:** `size_t`.

```c
size_t qrcodegen_calcSegmentBufferSize ( enum qrcodegen_Mode mode , size_t numChars )
```

**Native result:** `size_t`.

**Upstream usage excerpt:**

```c
	if (ok)
		printQr(qrcode);
	free(concat);
}
{
	uint8_t *segBuf0 = malloc(qrcodegen_calcSegmentBufferSize(qrcodegen_Mode_ALPHANUMERIC, strlen(silver0)) * sizeof(uint8_t));
	uint8_t *segBuf1 = malloc(qrcodegen_calcSegmentBufferSize(qrcodegen_Mode_NUMERIC, strlen(silver1)) * sizeof(uint8_t));
	if (segBuf0 == NULL || segBuf1 == NULL) {
		perror("malloc");
		exit(EXIT_FAILURE);
	}
	struct qrcodegen_Segment segs[] = {
		qrcodegen_makeAlphanumeric(silver0, segBuf0),
```

The input texts are embedded in the code. Results go to standard output. Example license — MIT.

**Call shape [`qrcodegen_calcSegmentBufferSize`](../image.lm2#L2004):**

```lm2
image\code\qrcodegen\qrcodegen_calcSegmentBufferSize(input_mode input_numChars)
```

<details>
<summary>Details from the library documentation</summary>

Returns the number of bytes (uint8_t) needed for the data buffer of a segment containing the given number of characters using the given mode.

Notes: - Returns SIZE_MAX on failure, i.e. numChars > INT16_MAX or the internal calculation of the number of needed bits exceeds INT16_MAX (i.e. 32767). - Otherwise, all valid results are in the range [0, ceil(INT16_MAX / 8)], i.e. at most 4096. - It is okay for the user to allocate more bytes for the buffer than needed. - For byte mode, numChars measures the number of bytes, not Unicode code points. - For ECI mode, numChars must be 0, and the worst-case number of bytes is returned. An actual ECI segment can have shorter data. For non-ECI modes, the result is exact.

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-832)

Source: [qrcodegen.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-831) · [qrcodegen.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-321) · [LMX adapter: image.lm2:1992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1992) · [qrcodegen.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-332) · [LMX adapter: image.lm2:1992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1992) · [qrcodegen-demo.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=en#line-144) · [qrcodegen.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-332) · [LMX adapter: image.lm2:1992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1992)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:332 (qrcodegen: qrcodegen_calcSegmentBufferSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-332) · [LMX adapter: image.lm2:1992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1992)


<a id="method-capi_65187046eaffcf92"></a>
## `qrcodegen_encodeBinary`

Encodes the given binary data to a QR Code, returning true if successful. If the data is too long to fit in any version in the given range at the given ECC level, then false is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dataAndTemp` | `@[]uint8_t` | Input binary data buffer, subsequently reused as working storage by the encoder. † |
| `dataLen` | `size_t` | Number of input bytes in dataAndTemp. † |
| `qrcode` | `@[]uint8_t` | Output buffer for the encoded QR symbol, including the module grid. † |
| `ecl` | `enum_qrcodegen_Ecc` | Requested minimum QR error-correction level. † |
| `minVersion` | `int` | Smallest permitted QR version for the generated symbol. † |
| `maxVersion` | `int` | Largest permitted QR version for the generated symbol. † |
| `mask` | `enum_qrcodegen_Mask` | QR masking pattern, or qrcodegen_Mask_AUTO to select it automatically. † |
| `boostEcl` | `native_bool` | Whether to increase the error-correction level when the chosen QR version can accommodate it. † |

**LMX result type:** `native_bool`.

```c
bool qrcodegen_encodeBinary ( uint8_t dataAndTemp [ ] , size_t dataLen , uint8_t qrcode [ ] , enum qrcodegen_Ecc ecl , int minVersion , int maxVersion , enum qrcodegen_Mask mask , bool boostEcl )
```

**Native result:** `bool`.

**Call shape [`qrcodegen_encodeBinary`](../image.lm2#L2043):**

```lm2
image\code\qrcodegen\qrcodegen_encodeBinary(input_dataAndTemp input_dataLen input_qrcode input_ecl input_minVersion input_maxVersion input_mask input_boostEcl)
```

<details>
<summary>Details from the library documentation</summary>

Requires 1 <= minVersion <= maxVersion <= 40.

The smallest possible QR Code version within the given range is automatically
chosen for the output. Iff boostEcl is true, then the ECC level of the result
may be higher than the ecl argument if it can be done without increasing the
version. The mask is either between qrcodegen_Mask_0 to 7 to force that mask, or
qrcodegen_Mask_AUTO to automatically choose an appropriate mask (which may be slow).

About the arrays, letting len = qrcodegen_BUFFER_LEN_FOR_VERSION(maxVersion):
- Before calling the function:
- The array ranges dataAndTemp[0 : len] and qrcode[0 : len] must allow
reading and writing; hence each array must have a length of at least len.
- The two ranges must not overlap (aliasing).
- The input array range dataAndTemp[0 : dataLen] should normally be
valid UTF-8 text, but is not required by the QR Code standard.
- The initial state of dataAndTemp[dataLen : len] and qrcode[0 : len]
can be uninitialized because the function always writes before reading.
- After the function returns:
- Both ranges have no guarantee on which elements are initialized and what values are stored.
- dataAndTemp contains no useful data and should be treated as entirely uninitialized.
- If successful, qrcode can be passed into qrcodegen_getSize() and qrcodegen_getModule().

If successful, the resulting QR Code will use byte mode to encode the data.

In the most optimistic case, a QR Code at version 40 with low ECC can hold any byte
sequence up to length 2953. This is the hard upper limit of the QR Code standard.

Please consult the QR Code specification for information on
data capacities per version, ECC level, and text encoding mode.

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-167)

Source: [qrcodegen.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-166) · [qrcodegen.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-191) · [LMX adapter: image.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2023) · [qrcodegen.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-226) · [LMX adapter: image.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2023) · [qrcodegen.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-226) · [LMX adapter: image.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2023)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:226 (qrcodegen: qrcodegen_encodeBinary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-226) · [LMX adapter: image.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2023)

<a id="scenario-qr-binary-capacity"></a>
**Choose a QR size for binary data**

Prepare 40 binary bytes, including zero. First allow only QR version 1, then allow versions up to 4.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/image.lm2"
include: "../bindings/extensions/qrcodegen.lm2"

QrBinaryCapacity:
    return: int
    run:
        [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uint8_t: data
        [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uint8_t: code
        int: i := 0
        while: i < 40
            data[i] := (i * 7) & 255
            i += 1
        if: image\code\qrcodegen_encodeBinary(@data[0] 40 @code[0] QrcodeNative\qrcodegen_Ecc_MEDIUM() 1 1 QrcodeNative\qrcodegen_Mask_1() 0) != 0
            return: 1
        i := 0
        while: i < 40
            data[i] := (i * 7) & 255
            i += 1
        if: image\code\qrcodegen_encodeBinary(@data[0] 40 @code[0] QrcodeNative\qrcodegen_Ecc_MEDIUM() 1 4 QrcodeNative\qrcodegen_Mask_1() 0) = 0
            return: 1
        if: image\code\qrcodegen_getSize(@code[0]) != 29
            return: 1
        if: image\code\qrcodegen_getModule(@code[0] 28 0) = 0 || image\code\qrcodegen_getModule(@code[0] 27 1) != 0
            return: 1
        Standard\puts("qr-binary-capacity: ok")
        return: 0
```

The first attempt has insufficient capacity. The second selects version 3 with a 29-by-29 grid; the initial zero does not terminate a binary message.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-binary-capacity.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-binary-capacity.lm3&lang=en&ref=main#line-1)


<a id="method-capi_d3a76b5635b38a20"></a>
## `qrcodegen_encodeSegments`

Encodes the given segments to a QR Code, returning true if successful. If the data is too long to fit in any version at the given ECC level, then false is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `segs` | `const: @[]struct_qrcodegen_Segment` | Ordered QR data segments to encode. † |
| `len` | `size_t` | Number of QR data segments in segs. † |
| `ecl` | `enum_qrcodegen_Ecc` | Requested minimum QR error-correction level. † |
| `tempBuffer` | `@[]uint8_t` | Scratch buffer used while constructing the QR symbol. † |
| `qrcode` | `@[]uint8_t` | Output buffer for the encoded QR symbol, including the module grid. † |

**LMX result type:** `native_bool`.

```c
bool qrcodegen_encodeSegments ( const struct qrcodegen_Segment segs [ ] , size_t len , enum qrcodegen_Ecc ecl , uint8_t tempBuffer [ ] , uint8_t qrcode [ ] )
```

**Native result:** `bool`.

**Upstream usage excerpt:**

```c
		}
		struct qrcodegen_Segment segs[] = {
			qrcodegen_makeAlphanumeric(silver0, segBuf0),
			qrcodegen_makeNumeric(silver1, segBuf1),
		};
		ok = qrcodegen_encodeSegments(segs, sizeof(segs) / sizeof(segs[0]), qrcodegen_Ecc_LOW, tempBuffer, qrcode);
		free(segBuf0);
		free(segBuf1);
		if (ok)
			printQr(qrcode);
	}
}

```

The input texts are embedded in the code. Results go to standard output. Example license — MIT.

**Call shape [`qrcodegen_encodeSegments`](../image.lm2#L1955):**

```lm2
image\code\qrcodegen\qrcodegen_encodeSegments(input_segs input_len input_ecl input_tempBuffer input_qrcode)
```

<details>
<summary>Details from the library documentation</summary>

The smallest possible QR Code version is automatically chosen for
the output. The ECC level of the result may be higher than the
ecl argument if it can be done without increasing the version.

About the byte arrays, letting len = qrcodegen_BUFFER_LEN_FOR_VERSION(qrcodegen_VERSION_MAX):
- Before calling the function:
- The array ranges tempBuffer[0 : len] and qrcode[0 : len] must allow
reading and writing; hence each array must have a length of at least len.
- The two ranges must not overlap (aliasing).
- The initial state of both ranges can be uninitialized
because the function always writes before reading.
- The input array segs can contain segments whose data buffers overlap with tempBuffer.
- After the function returns:
- Both ranges have no guarantee on which elements are initialized and what values are stored.
- tempBuffer contains no useful data and should be treated as entirely uninitialized.
- Any segment whose data buffer overlaps with tempBuffer[0 : len]
must be treated as having invalid values in that array.
- If successful, qrcode can be passed into qrcodegen_getSize() and qrcodegen_getModule().

Please consult the QR Code specification for information on
data capacities per version, ECC level, and text encoding mode.

This function allows the user to create a custom sequence of segments that switches
between modes (such as alphanumeric and byte) to encode text in less space.
This is a low-level API; the high-level API is qrcodegen_encodeText() and qrcodegen_encodeBinary().

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-196)

Source: [qrcodegen.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-195) · [qrcodegen.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-232) · [LMX adapter: image.lm2:1941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1941) · [qrcodegen.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-263) · [LMX adapter: image.lm2:1941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1941) · [qrcodegen-demo.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=en#line-154) · [qrcodegen.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-263) · [LMX adapter: image.lm2:1941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1941)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:263 (qrcodegen: qrcodegen_encodeSegments)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-263) · [LMX adapter: image.lm2:1941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1941)


<a id="method-capi_7f218d1787f90060"></a>
## `qrcodegen_encodeSegmentsAdvanced`

Encodes the given segments to a QR Code, returning true if successful. If the data is too long to fit in any version in the given range at the given ECC level, then false is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `segs` | `const: @[]struct_qrcodegen_Segment` | Ordered QR data segments to encode. † |
| `len` | `size_t` | Number of QR data segments in segs. † |
| `ecl` | `enum_qrcodegen_Ecc` | Requested minimum QR error-correction level. † |
| `minVersion` | `int` | Smallest permitted QR version for the generated symbol. † |
| `maxVersion` | `int` | Largest permitted QR version for the generated symbol. † |
| `mask` | `enum_qrcodegen_Mask` | QR masking pattern, or qrcodegen_Mask_AUTO to select it automatically. † |
| `boostEcl` | `native_bool` | Whether to increase the error-correction level when the chosen QR version can accommodate it. † |
| `tempBuffer` | `@[]uint8_t` | Scratch buffer used while constructing the QR symbol. † |
| `qrcode` | `@[]uint8_t` | Output buffer for the encoded QR symbol, including the module grid. † |

**LMX result type:** `native_bool`.

```c
bool qrcodegen_encodeSegmentsAdvanced ( const struct qrcodegen_Segment segs [ ] , size_t len , enum qrcodegen_Ecc ecl , int minVersion , int maxVersion , enum qrcodegen_Mask mask , bool boostEcl , uint8_t tempBuffer [ ] , uint8_t qrcode [ ] )
```

**Native result:** `bool`.

**Call shape [`qrcodegen_encodeSegmentsAdvanced`](../image.lm2#L1936):**

```lm2
image\code\qrcodegen\qrcodegen_encodeSegmentsAdvanced(input_segs input_len input_ecl input_minVersion input_maxVersion input_mask input_boostEcl input_tempBuffer input_qrcode)
```

<details>
<summary>Details from the library documentation</summary>

Requires 1 <= minVersion <= maxVersion <= 40.

The smallest possible QR Code version within the given range is automatically
chosen for the output. Iff boostEcl is true, then the ECC level of the result
may be higher than the ecl argument if it can be done without increasing the
version. The mask is either between qrcodegen_Mask_0 to 7 to force that mask, or
qrcodegen_Mask_AUTO to automatically choose an appropriate mask (which may be slow).

About the byte arrays, letting len = qrcodegen_BUFFER_LEN_FOR_VERSION(qrcodegen_VERSION_MAX):
- Before calling the function:
- The array ranges tempBuffer[0 : len] and qrcode[0 : len] must allow
reading and writing; hence each array must have a length of at least len.
- The two ranges must not overlap (aliasing).
- The initial state of both ranges can be uninitialized
because the function always writes before reading.
- The input array segs can contain segments whose data buffers overlap with tempBuffer.
- After the function returns:
- Both ranges have no guarantee on which elements are initialized and what values are stored.
- tempBuffer contains no useful data and should be treated as entirely uninitialized.
- Any segment whose data buffer overlaps with tempBuffer[0 : len]
must be treated as having invalid values in that array.
- If successful, qrcode can be passed into qrcodegen_getSize() and qrcodegen_getModule().

Please consult the QR Code specification for information on
data capacities per version, ECC level, and text encoding mode.

This function allows the user to create a custom sequence of segments that switches
between modes (such as alphanumeric and byte) to encode text in less space.
This is a low-level API; the high-level API is qrcodegen_encodeText() and qrcodegen_encodeBinary().

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-204)

Source: [qrcodegen.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-203) · [qrcodegen.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-267) · [LMX adapter: image.lm2:1915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1915) · [qrcodegen.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-302) · [LMX adapter: image.lm2:1915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1915) · [qrcodegen.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-302) · [LMX adapter: image.lm2:1915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1915)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:302 (qrcodegen: qrcodegen_encodeSegmentsAdvanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-302) · [LMX adapter: image.lm2:1915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1915)


<a id="method-capi_8accdad006b01311"></a>
## `qrcodegen_encodeText`

Encodes the given text string to a QR Code, returning true if successful. If the data is too long to fit in any version in the given range at the given ECC level, then false is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const: @char` | Character data processed by this text operation. † |
| `tempBuffer` | `@[]uint8_t` | Scratch buffer used while constructing the QR symbol. † |
| `qrcode` | `@[]uint8_t` | Output buffer for the encoded QR symbol, including the module grid. † |
| `ecl` | `enum_qrcodegen_Ecc` | Requested minimum QR error-correction level. † |
| `minVersion` | `int` | Smallest permitted QR version for the generated symbol. † |
| `maxVersion` | `int` | Largest permitted QR version for the generated symbol. † |
| `mask` | `enum_qrcodegen_Mask` | QR masking pattern, or qrcodegen_Mask_AUTO to select it automatically. † |
| `boostEcl` | `native_bool` | Whether to increase the error-correction level when the chosen QR version can accommodate it. † |

**LMX result type:** `native_bool`.

```c
bool qrcodegen_encodeText ( const char * text , uint8_t tempBuffer [ ] , uint8_t qrcode [ ] , enum qrcodegen_Ecc ecl , int minVersion , int maxVersion , enum qrcodegen_Mask mask , bool boostEcl )
```

**Native result:** `bool`.

**Upstream usage excerpt:**

```c
	enum qrcodegen_Ecc errCorLvl = qrcodegen_Ecc_LOW;  // Error correction level

	// Make and print the QR Code symbol
	uint8_t qrcode[qrcodegen_BUFFER_LEN_MAX];
	uint8_t tempBuffer[qrcodegen_BUFFER_LEN_MAX];
	bool ok = qrcodegen_encodeText(text, tempBuffer, qrcode, errCorLvl,
		qrcodegen_VERSION_MIN, qrcodegen_VERSION_MAX, qrcodegen_Mask_AUTO, true);
	if (ok)
		printQr(qrcode);
}


// Creates a variety of QR Codes that exercise different features of the library, and prints each one to the console.
```

The input texts are embedded in the code. Results go to standard output. Example license — MIT.

**Call shape [`qrcodegen_encodeText`](../image.lm2#L1910):**

```lm2
image\code\qrcodegen\qrcodegen_encodeText(input_text input_tempBuffer input_qrcode input_ecl input_minVersion input_maxVersion input_mask input_boostEcl)
```

<details>
<summary>Details from the library documentation</summary>

The input text must be encoded in UTF-8 and contain no NULs.
Requires 1 <= minVersion <= maxVersion <= 40.

The smallest possible QR Code version within the given range is automatically
chosen for the output. Iff boostEcl is true, then the ECC level of the result
may be higher than the ecl argument if it can be done without increasing the
version. The mask is either between qrcodegen_Mask_0 to 7 to force that mask, or
qrcodegen_Mask_AUTO to automatically choose an appropriate mask (which may be slow).

About the arrays, letting len = qrcodegen_BUFFER_LEN_FOR_VERSION(maxVersion):
- Before calling the function:
- The array ranges tempBuffer[0 : len] and qrcode[0 : len] must allow
reading and writing; hence each array must have a length of at least len.
- The two ranges must not overlap (aliasing).
- The initial state of both ranges can be uninitialized
because the function always writes before reading.
- After the function returns:
- Both ranges have no guarantee on which elements are initialized and what values are stored.
- tempBuffer contains no useful data and should be treated as entirely uninitialized.
- If successful, qrcode can be passed into qrcodegen_getSize() and qrcodegen_getModule().

If successful, the resulting QR Code may use numeric,
alphanumeric, or byte mode to encode the text.

In the most optimistic case, a QR Code at version 40 with low ECC
can hold any UTF-8 string up to 2953 bytes, or any alphanumeric string
up to 4296 characters, or any digit string up to 7089 characters.
These numbers represent the hard upper limit of the QR Code standard.

Please consult the QR Code specification for information on
data capacities per version, ECC level, and text encoding mode.

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-129)

Source: [qrcodegen.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-128) · [qrcodegen.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-150) · [LMX adapter: image.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1891) · [qrcodegen.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-187) · [LMX adapter: image.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1891) · [qrcodegen-demo.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=en#line-64) · [qrcodegen.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-187) · [LMX adapter: image.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1891)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:187 (qrcodegen: qrcodegen_encodeText)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-187) · [LMX adapter: image.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1891)

<a id="scenario-qr-text-grid"></a>
**Turn short text into a QR module grid**

Encode HELLO WORLD as a version-1 QR code with medium error correction and a fixed mask, then read the grid with qrcodegen_getModule.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/image.lm2"
include: "../bindings/extensions/qrcodegen.lm2"

QrTextGrid:
    return: int
    run:
        []char: payload := "HELLO WORLD\0"
        [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uint8_t: work
        [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uint8_t: code
        if: image\code\qrcodegen_encodeText(@payload[0] @work[0] @code[0] QrcodeNative\qrcodegen_Ecc_MEDIUM() 1 1 QrcodeNative\qrcodegen_Mask_0() 0) = 0
            return: 1
        int: size := image\code\qrcodegen_getSize(@code[0])
        if: size != 21 || image\code\qrcodegen_getModule(@code[0] 0 0) = 0
            return: 1
        if: image\code\qrcodegen_getModule(@code[0] 1 1) != 0 || image\code\qrcodegen_getModule(@code[0] 3 3) = 0
            return: 1
        int:
            dark := 0
            y := 0
        while: y < size
            int: x := 0
            while: x < size
                dark += image\code\qrcodegen_getModule(@code[0] x y)
                x += 1
            y += 1
        if: dark <= 0 || dark >= size * size
            return: 1
        Standard\puts("qr-text-grid: ok")
        return: 0
```

The grid is 21 by 21. Checks distinguish the dark outer border, light gap and dark center of a corner finder pattern.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-text-grid.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-text-grid.lm3&lang=en&ref=main#line-1)


<a id="method-capi_a122e965b5e2274b"></a>
## `qrcodegen_getModule`

Returns the color of the module (pixel) at the given coordinates, which is false for light or true for dark. The top left corner has the coordinates (x=0, y=0). If the given coordinates are out of bounds, then false (light) is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `qrcode` | `const: @[]uint8_t` | Encoded QR symbol whose module grid is inspected. † |
| `x` | `int` | Horizontal module index in the QR grid. † |
| `y` | `int` | Vertical module index in the QR grid. † |

**LMX result type:** `native_bool`.

```c
bool qrcodegen_getModule ( const uint8_t qrcode [ ] , int x , int y )
```

**Native result:** `bool`.

**Upstream usage excerpt:**

```c
static void printQr(const uint8_t qrcode[]) {
	int size = qrcodegen_getSize(qrcode);
	int border = 4;
	for (int y = -border; y < size + border; y++) {
		for (int x = -border; x < size + border; x++) {
			fputs((qrcodegen_getModule(qrcode, x, y) ? "##" : "  "), stdout);
		}
		fputs("\n", stdout);
	}
	fputs("\n", stdout);
}
```

The input texts are embedded in the code. Results go to standard output. Example license — MIT.

**Call shape [`qrcodegen_getModule`](../image.lm2#L1971):**

```lm2
image\code\qrcodegen\qrcodegen_getModule(input_qrcode input_x input_y)
```

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-762)

Source: [qrcodegen.c:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-761) · [qrcodegen.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-375) · [LMX adapter: image.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1960) · [qrcodegen.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-380) · [LMX adapter: image.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1960) · [qrcodegen-demo.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=en#line-330) · [qrcodegen.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-380) · [LMX adapter: image.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1960)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:380 (qrcodegen: qrcodegen_getModule)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-380) · [LMX adapter: image.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1960)


<a id="method-capi_be22a293de9daf6d"></a>
## `qrcodegen_getSize`

Returns the side length of the given QR Code, assuming that encoding succeeded. The result is in the range [21, 177]. Note that the length of the array buffer is related to the side length - every 'uint8_t qrcode[]' must have length at least qrcodegen_BUFFER_LEN_FOR_VERSION(version), which equals ceil(size^2 / 8 + 1).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `qrcode` | `const: @[]uint8_t` | Encoded QR symbol whose module grid is inspected. † |

**LMX result type:** `int`.

```c
int qrcodegen_getSize ( const uint8_t qrcode [ ] )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c

/*---- Utilities ----*/

// Prints the given QR Code to the console.
static void printQr(const uint8_t qrcode[]) {
	int size = qrcodegen_getSize(qrcode);
	int border = 4;
	for (int y = -border; y < size + border; y++) {
		for (int x = -border; x < size + border; x++) {
			fputs((qrcodegen_getModule(qrcode, x, y) ? "##" : "  "), stdout);
		}
		fputs("\n", stdout);
	}
```

The input texts are embedded in the code. Results go to standard output. Example license — MIT.

**Call shape [`qrcodegen_getSize`](../image.lm2#L1824):**

```lm2
image\code\qrcodegen\qrcodegen_getSize(input_qrcode)
```

<a id="worked-capi_be22a293de9daf6d"></a>
**LMX example · `qrcodegen_getSize`**

Compare the result of `qrcodegen_getSize` with a threshold of 16, including the boundary.

```lm2
int:
    measured := image\code\qrcodegen\qrcodegen_getSize(qrcode)
    atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-752)

Source: [qrcodegen.c:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-751) · [qrcodegen.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-366) · [LMX adapter: image.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1816) · [qrcodegen.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-372) · [LMX adapter: image.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1816) · [qrcodegen-demo.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=en#line-326) · [qrcodegen.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-372) · [LMX adapter: image.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1816)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:372 (qrcodegen: qrcodegen_getSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-372) · [LMX adapter: image.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1816)


<a id="method-capi_afdcdccab64f388a"></a>
## `qrcodegen_isAlphanumeric`

Tests whether the given string can be encoded as a segment in alphanumeric mode. A string is encodable iff each character is in the following set: 0 to 9, A to Z (uppercase only), space, dollar, percent, asterisk, plus, hyphen, period, slash, colon.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
bool qrcodegen_isAlphanumeric ( const char * text )
```

**Native result:** `bool`.

**Call shape [`qrcodegen_isAlphanumeric`](../image.lm2#L1804):**

```lm2
image\code\qrcodegen\qrcodegen_isAlphanumeric(input_text)
```

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-821)

Source: [qrcodegen.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-820) · [qrcodegen.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-313) · [LMX adapter: image.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1796) · [qrcodegen.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-318) · [LMX adapter: image.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1796)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:318 (qrcodegen: qrcodegen_isAlphanumeric)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-318) · [LMX adapter: image.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1796)


<a id="method-capi_4768e115539dce6b"></a>
## `qrcodegen_isNumeric`

Tests whether the given string can be encoded as a segment in numeric mode. A string is encodable iff each character is in the range 0 to 9.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
bool qrcodegen_isNumeric ( const char * text )
```

**Native result:** `bool`.

**Call shape [`qrcodegen_isNumeric`](../image.lm2#L1811):**

```lm2
image\code\qrcodegen\qrcodegen_isNumeric(input_text)
```

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-810)

Source: [qrcodegen.c:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-809) · [qrcodegen.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-306) · [LMX adapter: image.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1796) · [qrcodegen.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-310) · [LMX adapter: image.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1796)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:310 (qrcodegen: qrcodegen_isNumeric)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-310) · [LMX adapter: image.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1796)


<a id="method-capi_b8f00c94c4a07583"></a>
## `qrcodegen_makeAlphanumeric`

Returns a segment representing the given text string encoded in alphanumeric mode. The characters allowed are: 0 to 9, A to Z (uppercase only), space, dollar, percent, asterisk, plus, hyphen, period, slash, colon.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const: @char` | Character data processed by this text operation. † |
| `buf` | `@[]uint8_t` | Storage for the encoded bit data of the constructed segment. † |

**LMX result type:** `struct_qrcodegen_Segment`.

```c
struct qrcodegen_Segment qrcodegen_makeAlphanumeric ( const char * text , uint8_t buf [ ] )
```

**Native result:** `struct qrcodegen_Segment`.

**Upstream usage excerpt:**

```c
if (segBuf0 == NULL || segBuf1 == NULL) {
	perror("malloc");
	exit(EXIT_FAILURE);
}
struct qrcodegen_Segment segs[] = {
	qrcodegen_makeAlphanumeric(silver0, segBuf0),
	qrcodegen_makeNumeric(silver1, segBuf1),
};
ok = qrcodegen_encodeSegments(segs, sizeof(segs) / sizeof(segs[0]), qrcodegen_Ecc_LOW, tempBuffer, qrcode);
free(segBuf0);
free(segBuf1);
if (ok)
	printQr(qrcode);
```

The input texts are embedded in the code. Results go to standard output. Example license — MIT.

**Call shape [`qrcodegen_makeAlphanumeric`](../image.lm2#L1886):**

```lm2
image\code\qrcodegen\qrcodegen_makeAlphanumeric(input_text input_buf)
```

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-925)

Source: [qrcodegen.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-924) · [qrcodegen.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-349) · [LMX adapter: image.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1877) · [qrcodegen.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-354) · [LMX adapter: image.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1877) · [qrcodegen-demo.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=en#line-151) · [qrcodegen.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-354) · [LMX adapter: image.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1877)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:354 (qrcodegen: qrcodegen_makeAlphanumeric)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-354) · [LMX adapter: image.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1877)


<a id="method-capi_0fd95e0845734005"></a>
## `qrcodegen_makeBytes`

Returns a segment representing the given binary data encoded in byte mode. All input byte arrays are acceptable. Any text string can be converted to UTF-8 bytes and encoded as a byte mode segment.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @[]uint8_t` | Input bytes for a QR byte-mode segment. † |
| `len` | `size_t` | Number of input bytes for the segment. † |
| `buf` | `@[]uint8_t` | Storage for the encoded bit data of the constructed segment. † |

**LMX result type:** `struct_qrcodegen_Segment`.

```c
struct qrcodegen_Segment qrcodegen_makeBytes ( const uint8_t data [ ] , size_t len , uint8_t buf [ ] )
```

**Native result:** `struct qrcodegen_Segment`.

**Upstream usage excerpt:**

```c
if (segBuf0 == NULL || segBuf1 == NULL || segBuf2 == NULL) {
	perror("malloc");
	exit(EXIT_FAILURE);
}
struct qrcodegen_Segment segs[] = {
	qrcodegen_makeBytes(bytes, strlen(golden0), segBuf0),
	qrcodegen_makeNumeric(golden1, segBuf1),
	qrcodegen_makeAlphanumeric(golden2, segBuf2),
};
free(bytes);
ok = qrcodegen_encodeSegments(segs, sizeof(segs) / sizeof(segs[0]), qrcodegen_Ecc_LOW, tempBuffer, qrcode);
free(segBuf0);
free(segBuf1);
```

The input texts are embedded in the code. Results go to standard output. Example license — MIT.

**Call shape [`qrcodegen_makeBytes`](../image.lm2#L1987):**

```lm2
image\code\qrcodegen\qrcodegen_makeBytes(input_data input_len input_buf)
```

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-876)

Source: [qrcodegen.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-875) · [qrcodegen.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-335) · [LMX adapter: image.lm2:1976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1976) · [qrcodegen.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-340) · [LMX adapter: image.lm2:1976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1976) · [qrcodegen-demo.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=en#line-200) · [qrcodegen.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-340) · [LMX adapter: image.lm2:1976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1976)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:340 (qrcodegen: qrcodegen_makeBytes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-340) · [LMX adapter: image.lm2:1976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1976)


<a id="method-capi_56f12dbc5a34ae1f"></a>
## `qrcodegen_makeEci`

Returns a segment representing an Extended Channel Interpretation (ECI) designator with the given assignment value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `assignVal` | `long` | Extended Channel Interpretation assignment number to encode. † |
| `buf` | `@[]uint8_t` | Storage for the encoded bit data of the constructed segment. † |

**LMX result type:** `struct_qrcodegen_Segment`.

```c
struct qrcodegen_Segment qrcodegen_makeEci ( long assignVal , uint8_t buf [ ] )
```

**Native result:** `struct qrcodegen_Segment`.

**Call shape [`qrcodegen_makeEci`](../image.lm2#L2018):**

```lm2
image\code\qrcodegen\qrcodegen_makeEci(input_assignVal input_buf)
```

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-959)

Source: [qrcodegen.c:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-958) · [qrcodegen.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-357) · [LMX adapter: image.lm2:2009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2009) · [qrcodegen.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-361) · [LMX adapter: image.lm2:2009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2009) · [qrcodegen.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-361) · [LMX adapter: image.lm2:2009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2009)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:361 (qrcodegen: qrcodegen_makeEci)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-361) · [LMX adapter: image.lm2:2009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2009)


<a id="method-capi_d61d105219a1b755"></a>
## `qrcodegen_makeNumeric`

Returns a segment representing the given string of decimal digits encoded in numeric mode.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `digits` | `const: @char` | Decimal digit string for a QR numeric-mode segment. † |
| `buf` | `@[]uint8_t` | Storage for the encoded bit data of the constructed segment. † |

**LMX result type:** `struct_qrcodegen_Segment`.

```c
struct qrcodegen_Segment qrcodegen_makeNumeric ( const char * digits , uint8_t buf [ ] )
```

**Native result:** `struct qrcodegen_Segment`.

**Upstream usage excerpt:**

```c
		perror("malloc");
		exit(EXIT_FAILURE);
	}
	struct qrcodegen_Segment segs[] = {
		qrcodegen_makeAlphanumeric(silver0, segBuf0),
		qrcodegen_makeNumeric(silver1, segBuf1),
	};
	ok = qrcodegen_encodeSegments(segs, sizeof(segs) / sizeof(segs[0]), qrcodegen_Ecc_LOW, tempBuffer, qrcode);
	free(segBuf0);
	free(segBuf1);
	if (ok)
		printQr(qrcode);
}
```

The input texts are embedded in the code. Results go to standard output. Example license — MIT.

**Call shape [`qrcodegen_makeNumeric`](../image.lm2#L1873):**

```lm2
image\code\qrcodegen\qrcodegen_makeNumeric(input_digits input_buf)
```

<a id="worked-capi_d61d105219a1b755"></a>
**LMX example · `qrcodegen_makeNumeric`**

Collect the inputs of `qrcodegen_makeNumeric` in one method description.

```lm2
ReadQrcodegenMakeNumeric:
    const: @char: digits
    @[]uint8_t: buf
    return: image\code\qrcodegen\struct_qrcodegen_Segment
    run:
        return: image\code\qrcodegen\qrcodegen_makeNumeric(digits buf)
```

Calling `run` yields a `struct_qrcodegen_Segment` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-891)

Source: [qrcodegen.c:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-890) · [qrcodegen.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-343) · [LMX adapter: image.lm2:1865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1865) · [qrcodegen.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-346) · [LMX adapter: image.lm2:1865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1865) · [qrcodegen-demo.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=en#line-152) · [qrcodegen.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-346) · [LMX adapter: image.lm2:1865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1865)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:346 (qrcodegen: qrcodegen_makeNumeric)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-346) · [LMX adapter: image.lm2:1865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1865)
