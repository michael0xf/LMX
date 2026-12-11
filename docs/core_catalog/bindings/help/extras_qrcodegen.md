# extras:qrcodegen — method reference

Pinned source version: `v1.8.0`. License: MIT.

<a id="example"></a>
## LMX example · `qrcodegen_isNumeric`

Check whether the C string `123456` fits the compact numeric mode of a QR code.

```lm2
NumericQr:
    const_char_ptr: text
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

**Call shape [`qrcodegen_calcSegmentBufferSize`](../image.lm2#L2028):**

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

Source: [qrcodegen.c:831](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L831) · [qrcodegen.h:321](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L321) · [qrcodegen.h:332](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L332) · [qrcodegen-demo.c:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/qrcodegen/c/qrcodegen-demo.c#L144) · [qrcodegen.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L332)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_calcSegmentBufferSize](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L332)


<a id="method-capi_65187046eaffcf92"></a>
## `qrcodegen_encodeBinary`

Encodes the given binary data to a QR Code, returning true if successful. If the data is too long to fit in any version in the given range at the given ECC level, then false is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dataAndTemp` | `uint8_t_array_parameter` | Input binary data buffer, subsequently reused as working storage by the encoder. † |
| `dataLen` | `size_t` | Number of input bytes in dataAndTemp. † |
| `qrcode` | `uint8_t_array_parameter` | Output buffer for the encoded QR symbol, including the module grid. † |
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

**Call shape [`qrcodegen_encodeBinary`](../image.lm2#L2068):**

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

Source: [qrcodegen.c:166](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L166) · [qrcodegen.h:191](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L191) · [qrcodegen.h:226](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L226) · [qrcodegen.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L226)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_encodeBinary](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L226)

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
        int: i 0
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
| `segs` | `const_struct_qrcodegen_Segment_array` | Ordered QR data segments to encode. † |
| `len` | `size_t` | Number of QR data segments in segs. † |
| `ecl` | `enum_qrcodegen_Ecc` | Requested minimum QR error-correction level. † |
| `tempBuffer` | `uint8_t_array_parameter` | Scratch buffer used while constructing the QR symbol. † |
| `qrcode` | `uint8_t_array_parameter` | Output buffer for the encoded QR symbol, including the module grid. † |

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

**Call shape [`qrcodegen_encodeSegments`](../image.lm2#L1979):**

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

Source: [qrcodegen.c:195](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L195) · [qrcodegen.h:232](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L232) · [qrcodegen.h:263](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L263) · [qrcodegen-demo.c:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/qrcodegen/c/qrcodegen-demo.c#L154) · [qrcodegen.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L263)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_encodeSegments](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L263)


<a id="method-capi_7f218d1787f90060"></a>
## `qrcodegen_encodeSegmentsAdvanced`

Encodes the given segments to a QR Code, returning true if successful. If the data is too long to fit in any version in the given range at the given ECC level, then false is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `segs` | `const_struct_qrcodegen_Segment_array` | Ordered QR data segments to encode. † |
| `len` | `size_t` | Number of QR data segments in segs. † |
| `ecl` | `enum_qrcodegen_Ecc` | Requested minimum QR error-correction level. † |
| `minVersion` | `int` | Smallest permitted QR version for the generated symbol. † |
| `maxVersion` | `int` | Largest permitted QR version for the generated symbol. † |
| `mask` | `enum_qrcodegen_Mask` | QR masking pattern, or qrcodegen_Mask_AUTO to select it automatically. † |
| `boostEcl` | `native_bool` | Whether to increase the error-correction level when the chosen QR version can accommodate it. † |
| `tempBuffer` | `uint8_t_array_parameter` | Scratch buffer used while constructing the QR symbol. † |
| `qrcode` | `uint8_t_array_parameter` | Output buffer for the encoded QR symbol, including the module grid. † |

**LMX result type:** `native_bool`.

```c
bool qrcodegen_encodeSegmentsAdvanced ( const struct qrcodegen_Segment segs [ ] , size_t len , enum qrcodegen_Ecc ecl , int minVersion , int maxVersion , enum qrcodegen_Mask mask , bool boostEcl , uint8_t tempBuffer [ ] , uint8_t qrcode [ ] )
```

**Native result:** `bool`.

**Call shape [`qrcodegen_encodeSegmentsAdvanced`](../image.lm2#L1959):**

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

Source: [qrcodegen.c:203](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L203) · [qrcodegen.h:267](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L267) · [qrcodegen.h:302](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L302) · [qrcodegen.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L302)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_encodeSegmentsAdvanced](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L302)


<a id="method-capi_8accdad006b01311"></a>
## `qrcodegen_encodeText`

Encodes the given text string to a QR Code, returning true if successful. If the data is too long to fit in any version in the given range at the given ECC level, then false is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const_char_ptr` | Character data processed by this text operation. † |
| `tempBuffer` | `uint8_t_array_parameter` | Scratch buffer used while constructing the QR symbol. † |
| `qrcode` | `uint8_t_array_parameter` | Output buffer for the encoded QR symbol, including the module grid. † |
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

**Call shape [`qrcodegen_encodeText`](../image.lm2#L1931):**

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

Source: [qrcodegen.c:128](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L128) · [qrcodegen.h:150](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L150) · [qrcodegen.h:187](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L187) · [qrcodegen-demo.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/qrcodegen/c/qrcodegen-demo.c#L64) · [qrcodegen.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L187)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_encodeText](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L187)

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
        []char: payload "HELLO WORLD\0"
        [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uint8_t: work
        [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uint8_t: code
        if: image\code\qrcodegen_encodeText(@payload[0] @work[0] @code[0] QrcodeNative\qrcodegen_Ecc_MEDIUM() 1 1 QrcodeNative\qrcodegen_Mask_0() 0) = 0
            return: 1
        int: size image\code\qrcodegen_getSize(@code[0])
        if: size != 21 || image\code\qrcodegen_getModule(@code[0] 0 0) = 0
            return: 1
        if: image\code\qrcodegen_getModule(@code[0] 1 1) != 0 || image\code\qrcodegen_getModule(@code[0] 3 3) = 0
            return: 1
        int: dark 0
        int: y 0
        while: y < size
            int: x 0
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
| `qrcode` | `const_uint8_t_array_parameter` | Encoded QR symbol whose module grid is inspected. † |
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

**Call shape [`qrcodegen_getModule`](../image.lm2#L1996):**

```lm2
image\code\qrcodegen\qrcodegen_getModule(input_qrcode input_x input_y)
```

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-762)

Source: [qrcodegen.c:761](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L761) · [qrcodegen.h:375](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L375) · [qrcodegen.h:380](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L380) · [qrcodegen-demo.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/qrcodegen/c/qrcodegen-demo.c#L330) · [qrcodegen.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L380)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_getModule](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L380)


<a id="method-capi_be22a293de9daf6d"></a>
## `qrcodegen_getSize`

Returns the side length of the given QR Code, assuming that encoding succeeded. The result is in the range [21, 177]. Note that the length of the array buffer is related to the side length - every 'uint8_t qrcode[]' must have length at least qrcodegen_BUFFER_LEN_FOR_VERSION(version), which equals ceil(size^2 / 8 + 1).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `qrcode` | `const_uint8_t_array_parameter` | Encoded QR symbol whose module grid is inspected. † |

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

**Call shape [`qrcodegen_getSize`](../image.lm2#L1849):**

```lm2
image\code\qrcodegen\qrcodegen_getSize(input_qrcode)
```

<a id="worked-capi_be22a293de9daf6d"></a>
**LMX example · `qrcodegen_getSize`**

Compare the result of `qrcodegen_getSize` with a threshold of 16, including the boundary.

```lm2
int: measured image\code\qrcodegen\qrcodegen_getSize(qrcode)
int: atLeast16 measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-752)

Source: [qrcodegen.c:751](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L751) · [qrcodegen.h:366](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L366) · [qrcodegen.h:372](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L372) · [qrcodegen-demo.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/qrcodegen/c/qrcodegen-demo.c#L326) · [qrcodegen.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L372)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_getSize](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L372)


<a id="method-capi_afdcdccab64f388a"></a>
## `qrcodegen_isAlphanumeric`

Tests whether the given string can be encoded as a segment in alphanumeric mode. A string is encodable iff each character is in the following set: 0 to 9, A to Z (uppercase only), space, dollar, percent, asterisk, plus, hyphen, period, slash, colon.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
bool qrcodegen_isAlphanumeric ( const char * text )
```

**Native result:** `bool`.

**Call shape [`qrcodegen_isAlphanumeric`](../image.lm2#L1819):**

```lm2
image\code\qrcodegen\qrcodegen_isAlphanumeric(input_text)
```

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-821)

Source: [qrcodegen.c:820](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L820) · [qrcodegen.h:313](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L313) · [qrcodegen.h:318](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L318)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_isAlphanumeric](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L318)


<a id="method-capi_4768e115539dce6b"></a>
## `qrcodegen_isNumeric`

Tests whether the given string can be encoded as a segment in numeric mode. A string is encodable iff each character is in the range 0 to 9.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
bool qrcodegen_isNumeric ( const char * text )
```

**Native result:** `bool`.

**Call shape [`qrcodegen_isNumeric`](../image.lm2#L1826):**

```lm2
image\code\qrcodegen\qrcodegen_isNumeric(input_text)
```

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-810)

Source: [qrcodegen.c:809](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L809) · [qrcodegen.h:306](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L306) · [qrcodegen.h:310](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L310)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_isNumeric](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L310)


<a id="method-capi_b8f00c94c4a07583"></a>
## `qrcodegen_makeAlphanumeric`

Returns a segment representing the given text string encoded in alphanumeric mode. The characters allowed are: 0 to 9, A to Z (uppercase only), space, dollar, percent, asterisk, plus, hyphen, period, slash, colon.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const_char_ptr` | Character data processed by this text operation. † |
| `buf` | `uint8_t_array_parameter` | Storage for the encoded bit data of the constructed segment. † |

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

**Call shape [`qrcodegen_makeAlphanumeric`](../image.lm2#L1905):**

```lm2
image\code\qrcodegen\qrcodegen_makeAlphanumeric(input_text input_buf)
```

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-925)

Source: [qrcodegen.c:924](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L924) · [qrcodegen.h:349](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L349) · [qrcodegen.h:354](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L354) · [qrcodegen-demo.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/qrcodegen/c/qrcodegen-demo.c#L151) · [qrcodegen.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L354)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_makeAlphanumeric](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L354)


<a id="method-capi_0fd95e0845734005"></a>
## `qrcodegen_makeBytes`

Returns a segment representing the given binary data encoded in byte mode. All input byte arrays are acceptable. Any text string can be converted to UTF-8 bytes and encoded as a byte mode segment.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uint8_t_array_parameter` | Input bytes for a QR byte-mode segment. † |
| `len` | `size_t` | Number of input bytes for the segment. † |
| `buf` | `uint8_t_array_parameter` | Storage for the encoded bit data of the constructed segment. † |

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

**Call shape [`qrcodegen_makeBytes`](../image.lm2#L2012):**

```lm2
image\code\qrcodegen\qrcodegen_makeBytes(input_data input_len input_buf)
```

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-876)

Source: [qrcodegen.c:875](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L875) · [qrcodegen.h:335](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L335) · [qrcodegen.h:340](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L340) · [qrcodegen-demo.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/qrcodegen/c/qrcodegen-demo.c#L200) · [qrcodegen.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L340)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_makeBytes](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L340)


<a id="method-capi_56f12dbc5a34ae1f"></a>
## `qrcodegen_makeEci`

Returns a segment representing an Extended Channel Interpretation (ECI) designator with the given assignment value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `assignVal` | `long` | Extended Channel Interpretation assignment number to encode. † |
| `buf` | `uint8_t_array_parameter` | Storage for the encoded bit data of the constructed segment. † |

**LMX result type:** `struct_qrcodegen_Segment`.

```c
struct qrcodegen_Segment qrcodegen_makeEci ( long assignVal , uint8_t buf [ ] )
```

**Native result:** `struct qrcodegen_Segment`.

**Call shape [`qrcodegen_makeEci`](../image.lm2#L2042):**

```lm2
image\code\qrcodegen\qrcodegen_makeEci(input_assignVal input_buf)
```

<details>
<summary>Details from the library documentation</summary>

Public function - see documentation comment in header file.

</details>

**C implementation:** [qrcodegen.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-959)

Source: [qrcodegen.c:958](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L958) · [qrcodegen.h:357](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L357) · [qrcodegen.h:361](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L361) · [qrcodegen.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L361)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_makeEci](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L361)


<a id="method-capi_d61d105219a1b755"></a>
## `qrcodegen_makeNumeric`

Returns a segment representing the given string of decimal digits encoded in numeric mode.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `digits` | `const_char_ptr` | Decimal digit string for a QR numeric-mode segment. † |
| `buf` | `uint8_t_array_parameter` | Storage for the encoded bit data of the constructed segment. † |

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

**Call shape [`qrcodegen_makeNumeric`](../image.lm2#L1892):**

```lm2
image\code\qrcodegen\qrcodegen_makeNumeric(input_digits input_buf)
```

<a id="worked-capi_d61d105219a1b755"></a>
**LMX example · `qrcodegen_makeNumeric`**

Collect the inputs of `qrcodegen_makeNumeric` in one method description.

```lm2
ReadQrcodegenMakeNumeric:
    const_char_ptr: digits
    uint8_t_array_parameter: buf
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

Source: [qrcodegen.c:890](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L890) · [qrcodegen.h:343](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L343) · [qrcodegen.h:346](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L346) · [qrcodegen-demo.c:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/qrcodegen/c/qrcodegen-demo.c#L152) · [qrcodegen.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/qrcodegen/c/qrcodegen.h#L346)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_makeNumeric](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L346)
