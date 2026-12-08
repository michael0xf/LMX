# QR codes

QR codes — the QR Code Generator and quirc libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\code`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| QR Code Generator | [Help](../../docs/core_catalog/bindings/extras_qrcodegen.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L1808) | Generate QR symbols with caller-managed work buffers and select compact segment modes. |
| quirc | [Help](../../docs/core_catalog/bindings/extras_quirc.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2106) | Detect and decode QR symbols from grayscale image buffers owned by a quirc decoder. |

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

- [`image\code\qrcodegen_encodeBinary`](../../docs/core_catalog/bindings/image.lm2#L2068)

  Encodes the given binary data to a QR Code, returning true if successful. If the data is too long to fit in any version in the given range at the given ECC level, then false is returned.

  **Call shape [`qrcodegen_encodeBinary`](../../docs/core_catalog/bindings/image.lm2#L2068):**

  ```lm2
  image\code\qrcodegen\qrcodegen_encodeBinary(input_dataAndTemp input_dataLen input_qrcode input_ecl input_minVersion input_maxVersion input_mask input_boostEcl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrcodegen.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-167)

  Source: [qrcodegen.c:166](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L166) · [qrcodegen.h:191](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_65187046eaffcf92).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_encodeBinary](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L226)

- [`image\code\qrcodegen_encodeSegments`](../../docs/core_catalog/bindings/image.lm2#L1979)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: stdout; входные тексты встроены в пример.

  **Call shape [`qrcodegen_encodeSegments`](../../docs/core_catalog/bindings/image.lm2#L1979):**

  ```lm2
  image\code\qrcodegen\qrcodegen_encodeSegments(input_segs input_len input_ecl input_tempBuffer input_qrcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrcodegen.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-196)

  Source: [qrcodegen.c:195](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L195) · [qrcodegen.h:232](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_d3a76b5635b38a20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_encodeSegments](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L263)

- [`image\code\qrcodegen_encodeSegmentsAdvanced`](../../docs/core_catalog/bindings/image.lm2#L1959)

  Encodes the given segments to a QR Code, returning true if successful. If the data is too long to fit in any version in the given range at the given ECC level, then false is returned.

  **Call shape [`qrcodegen_encodeSegmentsAdvanced`](../../docs/core_catalog/bindings/image.lm2#L1959):**

  ```lm2
  image\code\qrcodegen\qrcodegen_encodeSegmentsAdvanced(input_segs input_len input_ecl input_minVersion input_maxVersion input_mask input_boostEcl input_tempBuffer input_qrcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrcodegen.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-204)

  Source: [qrcodegen.c:203](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L203) · [qrcodegen.h:267](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_7f218d1787f90060).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_encodeSegmentsAdvanced](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L302)

- [`image\code\qrcodegen_encodeText`](../../docs/core_catalog/bindings/image.lm2#L1931)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: stdout; входные тексты встроены в пример.

  **Call shape [`qrcodegen_encodeText`](../../docs/core_catalog/bindings/image.lm2#L1931):**

  ```lm2
  image\code\qrcodegen\qrcodegen_encodeText(input_text input_tempBuffer input_qrcode input_ecl input_minVersion input_maxVersion input_mask input_boostEcl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrcodegen.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-129)

  Source: [qrcodegen.c:128](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L128) · [qrcodegen.h:150](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_8accdad006b01311).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_encodeText](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L187)

- [`image\code\qrcodegen_makeAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1905)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: stdout; входные тексты встроены в пример.

  **Call shape [`qrcodegen_makeAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1905):**

  ```lm2
  image\code\qrcodegen\qrcodegen_makeAlphanumeric(input_text input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrcodegen.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-925)

  Source: [qrcodegen.c:924](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L924) · [qrcodegen.h:349](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_b8f00c94c4a07583).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_makeAlphanumeric](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L354)

- [`image\code\qrcodegen_makeBytes`](../../docs/core_catalog/bindings/image.lm2#L2012)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: stdout; входные тексты встроены в пример.

  **Call shape [`qrcodegen_makeBytes`](../../docs/core_catalog/bindings/image.lm2#L2012):**

  ```lm2
  image\code\qrcodegen\qrcodegen_makeBytes(input_data input_len input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrcodegen.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-876)

  Source: [qrcodegen.c:875](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L875) · [qrcodegen.h:335](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_0fd95e0845734005).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_makeBytes](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L340)

- [`image\code\qrcodegen_makeEci`](../../docs/core_catalog/bindings/image.lm2#L2042)

  Returns a segment representing an Extended Channel Interpretation (ECI) designator with the given assignment value.

  **Call shape [`qrcodegen_makeEci`](../../docs/core_catalog/bindings/image.lm2#L2042):**

  ```lm2
  image\code\qrcodegen\qrcodegen_makeEci(input_assignVal input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrcodegen.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-959)

  Source: [qrcodegen.c:958](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L958) · [qrcodegen.h:357](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_56f12dbc5a34ae1f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_makeEci](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L361)

- [`image\code\qrcodegen_makeNumeric`](../../docs/core_catalog/bindings/image.lm2#L1892)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: stdout; входные тексты встроены в пример.

  **Call shape [`qrcodegen_makeNumeric`](../../docs/core_catalog/bindings/image.lm2#L1892):**

  ```lm2
  image\code\qrcodegen\qrcodegen_makeNumeric(input_digits input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrcodegen.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-891)

  Source: [qrcodegen.c:890](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L890) · [qrcodegen.h:343](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_d61d105219a1b755).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_makeNumeric](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L346)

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

- [`image\code\qrcodegen_calcSegmentBufferSize`](../../docs/core_catalog/bindings/image.lm2#L2028)

  Returns the number of bytes (uint8_t) needed for the data buffer of a segment containing the given number of characters using the given mode. Notes: - Returns SIZE_MAX on failure, i.e. numChars > INT16_MAX or the internal calculation of the number of needed bits exceeds INT16_MAX (i.e. 32767). - Otherwise, all valid results are in the range [0, ceil(INT16_MAX / 8)], i.e. at most 4096. - It is okay for the user to allocate more bytes for the buffer than needed. - For byte mode, numChars measures the number of bytes, not Unicode code points. - For ECI mode, numChars must be 0, and the worst-case number of bytes is returned. An actual ECI segment can have shorter data. For non-ECI modes, the result is exact.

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: stdout; входные тексты встроены в пример.

  **Call shape [`qrcodegen_calcSegmentBufferSize`](../../docs/core_catalog/bindings/image.lm2#L2028):**

  ```lm2
  image\code\qrcodegen\qrcodegen_calcSegmentBufferSize(input_mode input_numChars)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrcodegen.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-832)

  Source: [qrcodegen.c:831](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L831) · [qrcodegen.h:321](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_32335b1553244aae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_calcSegmentBufferSize](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L332)

- [`image\code\qrcodegen_getModule`](../../docs/core_catalog/bindings/image.lm2#L1996)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: stdout; входные тексты встроены в пример.

  **Call shape [`qrcodegen_getModule`](../../docs/core_catalog/bindings/image.lm2#L1996):**

  ```lm2
  image\code\qrcodegen\qrcodegen_getModule(input_qrcode input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrcodegen.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-762)

  Source: [qrcodegen.c:761](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L761) · [qrcodegen.h:375](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_a122e965b5e2274b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_getModule](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L380)

- [`image\code\qrcodegen_getSize`](../../docs/core_catalog/bindings/image.lm2#L1849)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: stdout; входные тексты встроены в пример.

  **Call shape [`qrcodegen_getSize`](../../docs/core_catalog/bindings/image.lm2#L1849):**

  ```lm2
  image\code\qrcodegen\qrcodegen_getSize(input_qrcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrcodegen.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-752)

  Source: [qrcodegen.c:751](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L751) · [qrcodegen.h:366](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_be22a293de9daf6d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_getSize](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L372)

- [`image\code\quirc_resize`](../../docs/core_catalog/bindings/image.lm2#L2166)

  Resize the QR-code recognizer. The size of an image must be specified before codes can be analyzed.

  **Call shape [`quirc_resize`](../../docs/core_catalog/bindings/image.lm2#L2166):**

  ```lm2
  image\code\quirc\quirc_resize(input_q input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quirc.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-48)

  Source: [quirc.h:39](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L39) · [quirc.h:45](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_b1a990fe277e9878).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_resize](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L45)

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

- [`image\code\qrcodegen_isAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1819)

  Tests whether the given string can be encoded as a segment in alphanumeric mode. A string is encodable iff each character is in the following set: 0 to 9, A to Z (uppercase only), space, dollar, percent, asterisk, plus, hyphen, period, slash, colon.

  **Call shape [`qrcodegen_isAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1819):**

  ```lm2
  image\code\qrcodegen\qrcodegen_isAlphanumeric(input_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrcodegen.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-821)

  Source: [qrcodegen.c:820](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L820) · [qrcodegen.h:313](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_afdcdccab64f388a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_isAlphanumeric](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L318)

- [`image\code\qrcodegen_isNumeric`](../../docs/core_catalog/bindings/image.lm2#L1826)

  Tests whether the given string can be encoded as a segment in numeric mode. A string is encodable iff each character is in the range 0 to 9.

  **Call shape [`qrcodegen_isNumeric`](../../docs/core_catalog/bindings/image.lm2#L1826):**

  ```lm2
  image\code\qrcodegen\qrcodegen_isNumeric(input_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qrcodegen.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=en#line-810)

  Source: [qrcodegen.c:809](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L809) · [qrcodegen.h:306](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_qrcodegen.md#method-capi_4768e115539dce6b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: qrcodegen: qrcodegen_isNumeric](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L310)

- [`image\code\quirc_begin`](../../docs/core_catalog/bindings/image.lm2#L2183)

  These functions are used to process images for QR-code recognition. quirc_begin() must first be called to obtain access to a buffer into which the input image should be placed. Optionally, the current width and height may be returned.

  **Call shape [`quirc_begin`](../../docs/core_catalog/bindings/image.lm2#L2183):**

  ```lm2
  image\code\quirc\quirc_begin(input_q input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [identify.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=en#line-1090)

  Source: [quirc.h:47](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L47) · [quirc.h:56](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_03f6ef7bc55621cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_begin](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L56)

- [`image\code\quirc_count`](../../docs/core_catalog/bindings/image.lm2#L2234)

  Return the number of QR-codes identified in the last processed image.

  **Call shape [`quirc_count`](../../docs/core_catalog/bindings/image.lm2#L2234):**

  ```lm2
  image\code\quirc\quirc_count(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quirc.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-143)

  Source: [quirc.h:158](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L158) · [quirc.h:161](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_ec93b02db9ed6c17).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_count](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L161)

- [`image\code\quirc_decode`](../../docs/core_catalog/bindings/image.lm2#L2137)

  Decode a QR-code, returning the payload data.

  **Call shape [`quirc_decode`](../../docs/core_catalog/bindings/image.lm2#L2137):**

  ```lm2
  image\code\quirc\quirc_decode(input_code input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decode.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fdecode.c&lang=en#line-883)

  Source: [quirc.h:167](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L167) · [quirc.h:168](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_e61edb7fe7deb593).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_decode](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L168)

- [`image\code\quirc_destroy`](../../docs/core_catalog/bindings/image.lm2#L2244)

  Destroy a QR-code recognizer.

  **Call shape [`quirc_destroy`](../../docs/core_catalog/bindings/image.lm2#L2244):**

  ```lm2
  image\code\quirc\quirc_destroy(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quirc.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-37)

  Source: [quirc.h:36](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L36) · [quirc.h:37](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_4138438764bdc40f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_destroy](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L37)

- [`image\code\quirc_end`](../../docs/core_catalog/bindings/image.lm2#L2249)

  **Call shape [`quirc_end`](../../docs/core_catalog/bindings/image.lm2#L2249):**

  ```lm2
  image\code\quirc\quirc_end(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [identify.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=en#line-1104)

  Source: [quirc.h:57](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L57) · [quirc.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_8de134e55c0f39b8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_end](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L57)

- [`image\code\quirc_extract`](../../docs/core_catalog/bindings/image.lm2#L2151)

  Extract the QR-code specified by the given index.

  **Call shape [`quirc_extract`](../../docs/core_catalog/bindings/image.lm2#L2151):**

  ```lm2
  image\code\quirc\quirc_extract(input_q input_index input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [identify.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=en#line-1118)

  Source: [quirc.h:163](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L163) · [quirc.h:164](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_924cbcce0b44151b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_extract](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L164)

- [`image\code\quirc_flip`](../../docs/core_catalog/bindings/image.lm2#L2259)

  Flip a QR-code according to optional mirror feature of ISO 18004:2015

  **Call shape [`quirc_flip`](../../docs/core_catalog/bindings/image.lm2#L2259):**

  ```lm2
  image\code\quirc\quirc_flip(input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decode.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fdecode.c&lang=en#line-935)

  Source: [quirc.h:171](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L171) · [quirc.h:172](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_8965102ceee75c04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_flip](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L172)

- [`image\code\quirc_new`](../../docs/core_catalog/bindings/image.lm2#L2202)

  Construct a new QR-code recognizer. This function will return NULL if sufficient memory could not be allocated.

  **Call shape [`quirc_new`](../../docs/core_catalog/bindings/image.lm2#L2202):**

  ```lm2
  image\code\quirc\quirc_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [quirc.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-26)

  Source: [quirc.h:31](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L31) · [quirc.h:34](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_10f25b8a0ab13248).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_new](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L34)

- [`image\code\quirc_strerror`](../../docs/core_catalog/bindings/image.lm2#L2223)

  Return a string error message for an error code.

  **Call shape [`quirc_strerror`](../../docs/core_catalog/bindings/image.lm2#L2223):**

  ```lm2
  image\code\quirc\quirc_strerror(input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quirc.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-159)

  Source: [quirc.h:77](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L77) · [quirc.h:78](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_b0acb2607813b0a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_strerror](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L78)

- [`image\code\quirc_version`](../../docs/core_catalog/bindings/image.lm2#L2193)

  Obtain the library version string.

  **Call shape [`quirc_version`](../../docs/core_catalog/bindings/image.lm2#L2193):**

  ```lm2
  image\code\quirc\quirc_version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [quirc.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=en#line-21)

  Source: [quirc.h:28](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L28) · [quirc.h:29](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_quirc.md#method-capi_8f7438bdf0f21bf5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: QR code](https://en.wikipedia.org/wiki/QR_code) · [Repository: quirc: quirc_version](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L29)

<a id="example-capi_4768e115539dce6b"></a>
### Call template: `image\code\qrcodegen_isNumeric`

Confirm that the text 123456 can use QR numeric mode.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_char_ptr: text
        return: native_bool
        run:
            return: image\code\qrcodegen_isNumeric(text)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `text` | NUL-terminated ASCII string "123456" held live for the call. |

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/extras_qrcodegen.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/extras_qrcodegen.help.lm2#L59)

Test execution status: `NOT_RUN`.

<a id="example-capi_ec93b02db9ed6c17"></a>
### Call template: `image\code\quirc_count`

Detect no QR grids in a uniform white 32 by 32 image.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @image\code\quirc\const_struct_quirc: q
        return: int
        run:
            return: image\code\quirc_count(q)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `q` | Live quirc instance after quirc_resize(q,32,32), quirc_begin, filling its 1024 grayscale bytes with 255, and quirc_end. |

Conditions of this example:

- Keep the decoder alive; do not call quirc_begin again until extracting any desired results. Destroy the decoder after the fixture.

The check expects the native result: `0`.

[LMX example](../../docs/core_catalog/bindings/extras_quirc.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/extras_quirc.help.lm2#L60)

Test execution status: `NOT_RUN`.
