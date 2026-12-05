# QR codes

QR codes — the QR Code Generator and quirc libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\code`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| QR Code Generator | [Help](../../docs/core_catalog/bindings/extras_qrcodegen.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_qrcodegen.lm3) | Generate QR symbols with caller-managed work buffers and select compact segment modes. |
| quirc | [Help](../../docs/core_catalog/bindings/extras_quirc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_quirc.lm3) | Detect and decode QR symbols from grayscale image buffers owned by a quirc decoder. |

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

- [`image\code\qrcodegen_encodeBinary`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L139)
- [`image\code\qrcodegen_encodeSegments`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L158)
- [`image\code\qrcodegen_encodeSegmentsAdvanced`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L174)
- [`image\code\qrcodegen_encodeText`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L194)
- [`image\code\qrcodegen_makeAlphanumeric`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L263)
- [`image\code\qrcodegen_makeBytes`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L276)
- [`image\code\qrcodegen_makeEci`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L290)
- [`image\code\qrcodegen_makeNumeric`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L303)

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

- [`image\code\qrcodegen_calcSegmentBufferSize`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L126)
- [`image\code\qrcodegen_getModule`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L213)
- [`image\code\qrcodegen_getSize`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L227)
- [`image\code\quirc_resize`](../../docs/core_catalog/bindings/extras_quirc.lm3#L208)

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

- [`image\code\qrcodegen_isAlphanumeric`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L239)
- [`image\code\qrcodegen_isNumeric`](../../docs/core_catalog/bindings/extras_qrcodegen.lm3#L251)
- [`image\code\quirc_begin`](../../docs/core_catalog/bindings/extras_quirc.lm3#L108)
- [`image\code\quirc_count`](../../docs/core_catalog/bindings/extras_quirc.lm3#L122)
- [`image\code\quirc_decode`](../../docs/core_catalog/bindings/extras_quirc.lm3#L134)
- [`image\code\quirc_destroy`](../../docs/core_catalog/bindings/extras_quirc.lm3#L147)
- [`image\code\quirc_end`](../../docs/core_catalog/bindings/extras_quirc.lm3#L159)
- [`image\code\quirc_extract`](../../docs/core_catalog/bindings/extras_quirc.lm3#L171)
- [`image\code\quirc_flip`](../../docs/core_catalog/bindings/extras_quirc.lm3#L185)
- [`image\code\quirc_new`](../../docs/core_catalog/bindings/extras_quirc.lm3#L197)
- [`image\code\quirc_strerror`](../../docs/core_catalog/bindings/extras_quirc.lm3#L222)
- [`image\code\quirc_version`](../../docs/core_catalog/bindings/extras_quirc.lm3#L234)

<a id="example-capi_4768e115539dce6b"></a>
### Example: `image\code\qrcodegen_isNumeric`

Confirm that the text 123456 can use QR numeric mode.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_extras_qrcodegen\capi_4768e115539dce6b(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `text` | NUL-terminated ASCII string "123456" held live for the call. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/extras_qrcodegen.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/extras_qrcodegen.help.lmx#L60)

<a id="example-capi_ec93b02db9ed6c17"></a>
### Example: `image\code\quirc_count`

Detect no QR grids in a uniform white 32 by 32 image.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_extras_quirc\capi_ec93b02db9ed6c17(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `q` | Live quirc instance after quirc_resize(q,32,32), quirc_begin, filling its 1024 grayscale bytes with 255, and quirc_end. |

Conditions of this example:

- Keep the decoder alive; do not call quirc_begin again until extracting any desired results. Destroy the decoder after the fixture.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/extras_quirc.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/extras_quirc.help.lmx#L61)

[All operator groups](../operators.en.md)
