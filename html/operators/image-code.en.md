# QR codes

QR codes — the QR Code Generator and quirc libraries.

[All operator groups](../operators.en.md)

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

- `image\code\qrcodegen_encodeBinary`
- `image\code\qrcodegen_encodeSegments`
- `image\code\qrcodegen_encodeSegmentsAdvanced`
- `image\code\qrcodegen_encodeText`
- `image\code\qrcodegen_makeAlphanumeric`
- `image\code\qrcodegen_makeBytes`
- `image\code\qrcodegen_makeEci`
- `image\code\qrcodegen_makeNumeric`

<a id="purpose-modules"></a>
## Code modules and geometry

A module is one square cell of a QR symbol. After encoding, obtain the grid size and read its modules to draw an image; the decoder extracts a grid from input pixels.

- `image\code\qrcodegen_calcSegmentBufferSize`
- `image\code\qrcodegen_getModule`
- `image\code\qrcodegen_getSize`
- `image\code\quirc_resize`

<a id="purpose-configuration"></a>
## Data and options

Numeric and alphanumeric modes accept different character sets. Mode checks help choose a compact segment; size helpers determine working-buffer requirements before encoding.

- `image\code\qrcodegen_isAlphanumeric`
- `image\code\qrcodegen_isNumeric`
- `image\code\quirc_begin`
- `image\code\quirc_count`
- `image\code\quirc_decode`
- `image\code\quirc_destroy`
- `image\code\quirc_end`
- `image\code\quirc_extract`
- `image\code\quirc_flip`
- `image\code\quirc_new`
- `image\code\quirc_strerror`
- `image\code\quirc_version`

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
