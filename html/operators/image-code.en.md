# QR codes

QR codes — the QR Code Generator and quirc libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\code`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| QR Code Generator | [Help](../../docs/core_catalog/bindings/extras_qrcodegen.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L1793) | Generate QR symbols with caller-managed work buffers and select compact segment modes. |
| quirc | [Help](../../docs/core_catalog/bindings/extras_quirc.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_quirc.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2084) | Detect and decode QR symbols from grayscale image buffers owned by a quirc decoder. |

## Contents

- [Graphical code generation](#purpose-encoding)
- [Code modules and geometry](#purpose-modules)
- [Data and options](#purpose-configuration)

<a id="purpose-encoding"></a>
## Graphical code generation

Build a QR symbol from text, bytes or prepared segments. Segments select the encoding modes; error-correction level and allowed versions constrain the result size.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf` | Individual QR-segment buffer. calcSegmentBufferSize(mode, numChars) calculates its required byte capacity. |
| `segs`, `len` | In encodeSegments, segs is the prepared segment array and len its segment count. In makeBytes, len is the input byte count. |
| `assignVal` | ECI assignment number selecting how subsequent QR data is interpreted. |
| `text`, `digits`, `data`, `dataLen` | Text, digits or payload bytes and their length. |
| `qrcode`, `tempBuffer`, `dataAndTemp` | Result array and encoder work storage. For qrcodegen, size them for the largest allowed QR version. |
| `ecl`, `boostEcl`, `minVersion`, `maxVersion`, `mask` | Error-correction level, permission to increase it, QR-version bounds and module mask. |

- [`image\code\qrcodegen_encodeBinary`](../../docs/core_catalog/bindings/image.lm2#L2043)

  Encodes the given binary data to a QR Code, returning true if successful. If the data is too long to fit in any version in the given range at the given ECC level, then false is returned.

  **Call shape [`qrcodegen_encodeBinary`](../../docs/core_catalog/bindings/image.lm2#L2043):**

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

  **C implementation:** [qrcodegen.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-167)

  Source: [qrcodegen.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-166) · [qrcodegen.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-191) · [LMX adapter: image.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2023)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_65187046eaffcf92).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:226 (qrcodegen: qrcodegen_encodeBinary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-226) · [LMX adapter: image.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2023)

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-binary-capacity.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-binary-capacity.lm3&lang=en&ref=main#line-1)

- [`image\code\qrcodegen_encodeSegments`](../../docs/core_catalog/bindings/image.lm2#L1955)

  Encodes the given segments to a QR Code, returning true if successful. If the data is too long to fit in any version at the given ECC level, then false is returned.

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

  **Call shape [`qrcodegen_encodeSegments`](../../docs/core_catalog/bindings/image.lm2#L1955):**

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

  **C implementation:** [qrcodegen.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-196)

  Source: [qrcodegen.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-195) · [qrcodegen.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-232) · [LMX adapter: image.lm2:1941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1941)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_d3a76b5635b38a20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:263 (qrcodegen: qrcodegen_encodeSegments)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-263) · [LMX adapter: image.lm2:1941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1941)

- [`image\code\qrcodegen_encodeSegmentsAdvanced`](../../docs/core_catalog/bindings/image.lm2#L1936)

  Encodes the given segments to a QR Code, returning true if successful. If the data is too long to fit in any version in the given range at the given ECC level, then false is returned.

  **Call shape [`qrcodegen_encodeSegmentsAdvanced`](../../docs/core_catalog/bindings/image.lm2#L1936):**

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

  **C implementation:** [qrcodegen.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-204)

  Source: [qrcodegen.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-203) · [qrcodegen.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-267) · [LMX adapter: image.lm2:1915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1915)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_7f218d1787f90060).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:302 (qrcodegen: qrcodegen_encodeSegmentsAdvanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-302) · [LMX adapter: image.lm2:1915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1915)

- [`image\code\qrcodegen_encodeText`](../../docs/core_catalog/bindings/image.lm2#L1910)

  Encodes the given text string to a QR Code, returning true if successful. If the data is too long to fit in any version in the given range at the given ECC level, then false is returned.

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

  **Call shape [`qrcodegen_encodeText`](../../docs/core_catalog/bindings/image.lm2#L1910):**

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

  **C implementation:** [qrcodegen.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-129)

  Source: [qrcodegen.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-128) · [qrcodegen.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-150) · [LMX adapter: image.lm2:1891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1891)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_8accdad006b01311).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:187 (qrcodegen: qrcodegen_encodeText)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-187) · [LMX adapter: image.lm2:1891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1891)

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-text-grid.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-text-grid.lm3&lang=en&ref=main#line-1)

- [`image\code\qrcodegen_makeAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1886)

  Returns a segment representing the given text string encoded in alphanumeric mode. The characters allowed are: 0 to 9, A to Z (uppercase only), space, dollar, percent, asterisk, plus, hyphen, period, slash, colon.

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

  **Call shape [`qrcodegen_makeAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1886):**

  ```lm2
  image\code\qrcodegen\qrcodegen_makeAlphanumeric(input_text input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function - see documentation comment in header file.

  </details>

  **C implementation:** [qrcodegen.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-925)

  Source: [qrcodegen.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-924) · [qrcodegen.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-349) · [LMX adapter: image.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1877)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_b8f00c94c4a07583).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:354 (qrcodegen: qrcodegen_makeAlphanumeric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-354) · [LMX adapter: image.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1877)

- [`image\code\qrcodegen_makeBytes`](../../docs/core_catalog/bindings/image.lm2#L1987)

  Returns a segment representing the given binary data encoded in byte mode. All input byte arrays are acceptable. Any text string can be converted to UTF-8 bytes and encoded as a byte mode segment.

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

  **Call shape [`qrcodegen_makeBytes`](../../docs/core_catalog/bindings/image.lm2#L1987):**

  ```lm2
  image\code\qrcodegen\qrcodegen_makeBytes(input_data input_len input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function - see documentation comment in header file.

  </details>

  **C implementation:** [qrcodegen.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-876)

  Source: [qrcodegen.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-875) · [qrcodegen.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-335) · [LMX adapter: image.lm2:1976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1976)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_0fd95e0845734005).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:340 (qrcodegen: qrcodegen_makeBytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-340) · [LMX adapter: image.lm2:1976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1976)

- [`image\code\qrcodegen_makeEci`](../../docs/core_catalog/bindings/image.lm2#L2018)

  Returns a segment representing an Extended Channel Interpretation (ECI) designator with the given assignment value.

  **Call shape [`qrcodegen_makeEci`](../../docs/core_catalog/bindings/image.lm2#L2018):**

  ```lm2
  image\code\qrcodegen\qrcodegen_makeEci(input_assignVal input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function - see documentation comment in header file.

  </details>

  **C implementation:** [qrcodegen.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-959)

  Source: [qrcodegen.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-958) · [qrcodegen.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-357) · [LMX adapter: image.lm2:2009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2009)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_56f12dbc5a34ae1f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:361 (qrcodegen: qrcodegen_makeEci)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-361) · [LMX adapter: image.lm2:2009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2009)

- [`image\code\qrcodegen_makeNumeric`](../../docs/core_catalog/bindings/image.lm2#L1873)

  Returns a segment representing the given string of decimal digits encoded in numeric mode.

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

  **Call shape [`qrcodegen_makeNumeric`](../../docs/core_catalog/bindings/image.lm2#L1873):**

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

  **C implementation:** [qrcodegen.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-891)

  Source: [qrcodegen.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-890) · [qrcodegen.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-343) · [LMX adapter: image.lm2:1865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1865)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_d61d105219a1b755).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:346 (qrcodegen: qrcodegen_makeNumeric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-346) · [LMX adapter: image.lm2:1865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1865)

<a id="purpose-modules"></a>
## Code modules and geometry

A module is one square cell of a QR symbol. After encoding, obtain the grid size and read its modules to draw an image; the decoder extracts a grid from input pixels.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `q` | quirc recognizer whose working-image dimensions are changed. |
| `qrcode` | Generated QR code whose size or individual module is queried. |
| `x`, `y` | Coordinates of the QR module being queried. |
| `w`, `h` | Recognizer image dimensions. |
| `mode`, `numChars` | Segment mode and character count used to calculate size. |

- [`image\code\qrcodegen_calcSegmentBufferSize`](../../docs/core_catalog/bindings/image.lm2#L2004)

  Returns the number of bytes (uint8_t) needed for the data buffer of a segment containing the given number of characters using the given mode.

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

  **Call shape [`qrcodegen_calcSegmentBufferSize`](../../docs/core_catalog/bindings/image.lm2#L2004):**

  ```lm2
  image\code\qrcodegen\qrcodegen_calcSegmentBufferSize(input_mode input_numChars)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the number of bytes (uint8_t) needed for the data buffer of a segment containing the given number of characters using the given mode.

  Notes: - Returns SIZE_MAX on failure, i.e. numChars > INT16_MAX or the internal calculation of the number of needed bits exceeds INT16_MAX (i.e. 32767). - Otherwise, all valid results are in the range [0, ceil(INT16_MAX / 8)], i.e. at most 4096. - It is okay for the user to allocate more bytes for the buffer than needed. - For byte mode, numChars measures the number of bytes, not Unicode code points. - For ECI mode, numChars must be 0, and the worst-case number of bytes is returned. An actual ECI segment can have shorter data. For non-ECI modes, the result is exact.

  Public function - see documentation comment in header file.

  </details>

  **C implementation:** [qrcodegen.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-832)

  Source: [qrcodegen.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-831) · [qrcodegen.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-321) · [LMX adapter: image.lm2:1992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1992)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_32335b1553244aae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:332 (qrcodegen: qrcodegen_calcSegmentBufferSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-332) · [LMX adapter: image.lm2:1992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1992)

- [`image\code\qrcodegen_getModule`](../../docs/core_catalog/bindings/image.lm2#L1971)

  Returns the color of the module (pixel) at the given coordinates, which is false for light or true for dark. The top left corner has the coordinates (x=0, y=0). If the given coordinates are out of bounds, then false (light) is returned.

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

  **Call shape [`qrcodegen_getModule`](../../docs/core_catalog/bindings/image.lm2#L1971):**

  ```lm2
  image\code\qrcodegen\qrcodegen_getModule(input_qrcode input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function - see documentation comment in header file.

  </details>

  **C implementation:** [qrcodegen.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-762)

  Source: [qrcodegen.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-761) · [qrcodegen.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-375) · [LMX adapter: image.lm2:1960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1960)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_a122e965b5e2274b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:380 (qrcodegen: qrcodegen_getModule)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-380) · [LMX adapter: image.lm2:1960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1960)

- [`image\code\qrcodegen_getSize`](../../docs/core_catalog/bindings/image.lm2#L1824)

  Returns the side length of the given QR Code, assuming that encoding succeeded. The result is in the range [21, 177]. Note that the length of the array buffer is related to the side length - every 'uint8_t qrcode[]' must have length at least qrcodegen_BUFFER_LEN_FOR_VERSION(version), which equals ceil(size^2 / 8 + 1).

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

  **Call shape [`qrcodegen_getSize`](../../docs/core_catalog/bindings/image.lm2#L1824):**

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

  **C implementation:** [qrcodegen.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-752)

  Source: [qrcodegen.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-751) · [qrcodegen.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-366) · [LMX adapter: image.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1816)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_be22a293de9daf6d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:372 (qrcodegen: qrcodegen_getSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-372) · [LMX adapter: image.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1816)

- [`image\code\quirc_resize`](../../docs/core_catalog/bindings/image.lm2#L2123)

  Resize the QR-code recognizer. The size of an image must be specified before codes can be analyzed.

  **Call shape [`quirc_resize`](../../docs/core_catalog/bindings/image.lm2#L2123):**

  ```lm2
  image\code\quirc\quirc_resize(input_q input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns 0 on success, or -1 if sufficient memory could
  not be allocated.

  </details>

  **C implementation:** [quirc.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-48)

  Source: [quirc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-39) · [LMX adapter: image.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2114) · [quirc.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-45) · [LMX adapter: image.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2114)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_b1a990fe277e9878).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: quirc.h:45 (quirc: quirc_resize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-45) · [LMX adapter: image.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2114)

<a id="purpose-configuration"></a>
## Data and options

Numeric and alphanumeric modes accept different character sets. Mode checks help choose a compact segment; size helpers determine working-buffer requirements before encoding.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `q`, `w`, `h` | QR recognizer and working-image dimensions. |
| `index`, `code`, `data` | Detected-code index, code description and decoded result. |
| `text` | Text checked when selecting a QR mode. |
| `err` | Error code to describe as text. |

- [`image\code\qrcodegen_isAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1804)

  Tests whether the given string can be encoded as a segment in alphanumeric mode. A string is encodable iff each character is in the following set: 0 to 9, A to Z (uppercase only), space, dollar, percent, asterisk, plus, hyphen, period, slash, colon.

  **Call shape [`qrcodegen_isAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1804):**

  ```lm2
  image\code\qrcodegen\qrcodegen_isAlphanumeric(input_text)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function - see documentation comment in header file.

  </details>

  **C implementation:** [qrcodegen.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-821)

  Source: [qrcodegen.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-820) · [qrcodegen.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-313) · [LMX adapter: image.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1796)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_afdcdccab64f388a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:318 (qrcodegen: qrcodegen_isAlphanumeric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-318) · [LMX adapter: image.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1796)

- [`image\code\qrcodegen_isNumeric`](../../docs/core_catalog/bindings/image.lm2#L1811)

  Tests whether the given string can be encoded as a segment in numeric mode. A string is encodable iff each character is in the range 0 to 9.

  **Call shape [`qrcodegen_isNumeric`](../../docs/core_catalog/bindings/image.lm2#L1811):**

  ```lm2
  image\code\qrcodegen\qrcodegen_isNumeric(input_text)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function - see documentation comment in header file.

  </details>

  **C implementation:** [qrcodegen.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-810)

  Source: [qrcodegen.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-809) · [qrcodegen.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-306) · [LMX adapter: image.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1796)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_4768e115539dce6b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: qrcodegen.h:310 (qrcodegen: qrcodegen_isNumeric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=en#line-310) · [LMX adapter: image.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1796)

- [`image\code\quirc_begin`](../../docs/core_catalog/bindings/image.lm2#L2139)

  These functions are used to process images for QR-code recognition. quirc_begin() must first be called to obtain access to a buffer into which the input image should be placed. Optionally, the current width and height may be returned.

  **Call shape [`quirc_begin`](../../docs/core_catalog/bindings/image.lm2#L2139):**

  ```lm2
  image\code\quirc\quirc_begin(input_q input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  After filling the buffer, quirc_end() should be called to process
  the image for QR-code recognition. The locations and content of each
  code may be obtained using accessor functions described below.

  </details>

  **C implementation:** [identify.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=en#line-1090)

  Source: [quirc.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-47) · [LMX adapter: image.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2128) · [quirc.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-56) · [LMX adapter: image.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2128)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_03f6ef7bc55621cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: quirc.h:56 (quirc: quirc_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-56) · [LMX adapter: image.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2128)

- [`image\code\quirc_count`](../../docs/core_catalog/bindings/image.lm2#L2192)

  Return the number of QR-codes identified in the last processed image.

  **Call shape [`quirc_count`](../../docs/core_catalog/bindings/image.lm2#L2192):**

  ```lm2
  image\code\quirc\quirc_count(input_q)
  ```

  **C implementation:** [quirc.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-143)

  Source: [quirc.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-158) · [LMX adapter: image.lm2:2186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2186) · [quirc.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-161) · [LMX adapter: image.lm2:2186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2186)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_ec93b02db9ed6c17).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: quirc.h:161 (quirc: quirc_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-161) · [LMX adapter: image.lm2:2186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2186)

- [`image\code\quirc_decode`](../../docs/core_catalog/bindings/image.lm2#L2095)

  Decode a QR-code, returning the payload data.

  **Call shape [`quirc_decode`](../../docs/core_catalog/bindings/image.lm2#L2095):**

  ```lm2
  image\code\quirc\quirc_decode(input_code input_data)
  ```

  **C implementation:** [decode.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fdecode.c&lang=en#line-883)

  Source: [quirc.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-167) · [LMX adapter: image.lm2:2087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2087) · [quirc.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-168) · [LMX adapter: image.lm2:2087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2087)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_e61edb7fe7deb593).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: quirc.h:168 (quirc: quirc_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-168) · [LMX adapter: image.lm2:2087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2087)

- [`image\code\quirc_destroy`](../../docs/core_catalog/bindings/image.lm2#L2202)

  Destroy a QR-code recognizer.

  **Call shape [`quirc_destroy`](../../docs/core_catalog/bindings/image.lm2#L2202):**

  ```lm2
  image\code\quirc\quirc_destroy(input_q)
  ```

  **C implementation:** [quirc.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-37)

  Source: [quirc.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-36) · [LMX adapter: image.lm2:2197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2197) · [quirc.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-37) · [LMX adapter: image.lm2:2197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2197)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_4138438764bdc40f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: quirc.h:37 (quirc: quirc_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-37) · [LMX adapter: image.lm2:2197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2197)

- [`image\code\quirc_end`](../../docs/core_catalog/bindings/image.lm2#L2207)

  **Call shape [`quirc_end`](../../docs/core_catalog/bindings/image.lm2#L2207):**

  ```lm2
  image\code\quirc\quirc_end(input_q)
  ```

  **C implementation:** [identify.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=en#line-1104)

  Source: [quirc.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-57) · [LMX adapter: image.lm2:2197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2197) · [quirc.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-57) · [LMX adapter: image.lm2:2197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2197)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_8de134e55c0f39b8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: quirc.h:57 (quirc: quirc_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-57) · [LMX adapter: image.lm2:2197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2197)

- [`image\code\quirc_extract`](../../docs/core_catalog/bindings/image.lm2#L2109)

  Extract the QR-code specified by the given index.

  **Call shape [`quirc_extract`](../../docs/core_catalog/bindings/image.lm2#L2109):**

  ```lm2
  image\code\quirc\quirc_extract(input_q input_index input_code)
  ```

  **C implementation:** [identify.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=en#line-1118)

  Source: [quirc.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-163) · [LMX adapter: image.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2100) · [quirc.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-164) · [LMX adapter: image.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2100)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_924cbcce0b44151b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: quirc.h:164 (quirc: quirc_extract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-164) · [LMX adapter: image.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2100)

- [`image\code\quirc_flip`](../../docs/core_catalog/bindings/image.lm2#L2217)

  Flip a QR-code according to optional mirror feature of ISO 18004:2015

  **Call shape [`quirc_flip`](../../docs/core_catalog/bindings/image.lm2#L2217):**

  ```lm2
  image\code\quirc\quirc_flip(input_code)
  ```

  **C implementation:** [decode.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fdecode.c&lang=en#line-935)

  Source: [quirc.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-171) · [LMX adapter: image.lm2:2212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2212) · [quirc.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-172) · [LMX adapter: image.lm2:2212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2212)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_8965102ceee75c04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: quirc.h:172 (quirc: quirc_flip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-172) · [LMX adapter: image.lm2:2212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2212)

- [`image\code\quirc_new`](../../docs/core_catalog/bindings/image.lm2#L2158)

  Construct a new QR-code recognizer. This function will return NULL if sufficient memory could not be allocated.

  **Call shape [`quirc_new`](../../docs/core_catalog/bindings/image.lm2#L2158):**

  ```lm2
  image\code\quirc\quirc_new()
  ```

  **C implementation:** [quirc.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-26)

  Source: [quirc.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-31) · [LMX adapter: image.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2152) · [quirc.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-34) · [LMX adapter: image.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2152)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_10f25b8a0ab13248).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: quirc.h:34 (quirc: quirc_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-34) · [LMX adapter: image.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2152)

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
          @image\code\quirc\struct_quirc: reader := image\code\quirc\quirc_new()
          Standard\assert(reader != 0)
          [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uchar: temporary
          [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uchar: qr
          Standard\assert(image\code\qrcodegen\qrcodegen_encodeText("LMX" @temporary[0] @qr[0] QrcodeNative\qrcodegen_Ecc_LOW() 1 1 QrcodeNative\qrcodegen_Mask_0() 0))
          int:
              modules := image\code\qrcodegen\qrcodegen_getSize(@qr[0])
              side := (modules + 8) * 4
          Standard\assert(image\code\quirc\quirc_resize(reader side side) = 0)
          int:
              width := 0
              height := 0
          @uchar: pixels := image\code\quirc\quirc_begin(reader @width @height)
          Standard\assert(pixels != 0 && width = side && height = side)
          Standard\memset(pixels 255 side * side)
          int: y := 0
          while: y < modules
              int: x := 0
              while: x < modules
                  if: image\code\qrcodegen\qrcodegen_getModule(@qr[0] x y)
                      int: dy := 0
                      while: dy < 4
                          int: dx := 0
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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_quirc_read_code.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_quirc_read_code.lm3&lang=en&ref=main#line-1)

- [`image\code\quirc_strerror`](../../docs/core_catalog/bindings/image.lm2#L2181)

  Return a string error message for an error code.

  **Call shape [`quirc_strerror`](../../docs/core_catalog/bindings/image.lm2#L2181):**

  ```lm2
  image\code\quirc\quirc_strerror(input_err)
  ```

  **C implementation:** [quirc.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-159)

  Source: [quirc.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-77) · [LMX adapter: image.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2175) · [quirc.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-78) · [LMX adapter: image.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_b0acb2607813b0a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: quirc.h:78 (quirc: quirc_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-78) · [LMX adapter: image.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2175)

- [`image\code\quirc_version`](../../docs/core_catalog/bindings/image.lm2#L2149)

  Obtain the library version string.

  **Call shape [`quirc_version`](../../docs/core_catalog/bindings/image.lm2#L2149):**

  ```lm2
  image\code\quirc\quirc_version()
  ```

  <a id="worked-capi_8f7438bdf0f21bf5"></a>
  **LMX example · `quirc_version`**

  Save the address returned by `quirc_version` and check it before accessing the data.

  ```lm2
  const: @char: address := image\code\quirc\quirc_version()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [quirc.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-21)

  Source: [quirc.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-28) · [LMX adapter: image.lm2:2143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2143) · [quirc.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-29) · [LMX adapter: image.lm2:2143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2143)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_8f7438bdf0f21bf5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [C source: quirc.h:29 (quirc: quirc_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=en#line-29) · [LMX adapter: image.lm2:2143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2143)

<a id="example-capi_4768e115539dce6b"></a>
### LMX example · `qrcodegen_isNumeric`

Check whether the C string `123456` fits the compact numeric mode of a QR code.

```lm2
NumericQr:
    const: @char: text
    return: native_bool
    run:
        return: image\code\qrcodegen\qrcodegen_isNumeric(text)
```

All six characters are digits, so the result is true. Adding a letter would require another mode.

[`qrcodegen_isNumeric`](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_4768e115539dce6b) · [Reference inputs](../../docs/core_catalog/bindings/extras_qrcodegen.help.lm2#L52) · [Call check](../../docs/core_catalog/bindings/extras_qrcodegen.help.lm2#L66)

**Practical examples**

- [Choose a QR size for binary data](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#scenario-qr-binary-capacity)
- [Turn short text into a QR module grid](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#scenario-qr-text-grid)

<a id="example-capi_ec93b02db9ed6c17"></a>
### LMX example · `quirc_count`

Set all pixels of a 32 × 32 image to white (255) and finish detection with `quirc_end`. Check whether there is anything to decode.

```lm2
FoundQr:
    const: @image\code\quirc\struct_quirc: decoder
    return: int
    run:
        int: count := image\code\quirc\quirc_count(decoder)
        return: count > 0
```

The image contains zero codes. There is no item at index 0 to extract.

[`quirc_count`](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_ec93b02db9ed6c17) · [Reference inputs](../../docs/core_catalog/bindings/extras_quirc.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/extras_quirc.help.lm2#L67)

**Practical examples**

- [Read a QR code from an in-memory image](../../docs/core_catalog/bindings/help/extras_quirc.md#scenario-more_systems_quirc_read_code)
