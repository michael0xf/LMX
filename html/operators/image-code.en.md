# QR codes

QR codes — the QR Code Generator and quirc libraries.

[All operator groups](../operators.en.md)

Group: `image\code`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| QR Code Generator | [Help](../../docs/core_catalog/bindings/extras_qrcodegen.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_qrcodegen.lm3) | [Catalog](../../docs/core_catalog/catalog/extras_qrcodegen.lmx) |
| quirc | [Help](../../docs/core_catalog/bindings/extras_quirc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_quirc.lm3) | [Catalog](../../docs/core_catalog/catalog/extras_quirc.lmx) |

## Contents

- [Graphical code generation](#purpose-encoding)
- [Code modules and geometry](#purpose-modules)
- [Data and options](#purpose-configuration)

<a id="purpose-encoding"></a>
## Graphical code generation

- [`image\code\qrcodegen_encodeBinary`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L43)
- [`image\code\qrcodegen_encodeSegments`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L44)
- [`image\code\qrcodegen_encodeSegmentsAdvanced`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L45)
- [`image\code\qrcodegen_encodeText`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L46)
- [`image\code\qrcodegen_makeAlphanumeric`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L51)
- [`image\code\qrcodegen_makeBytes`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L52)
- [`image\code\qrcodegen_makeEci`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L53)
- [`image\code\qrcodegen_makeNumeric`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L54)

<a id="purpose-modules"></a>
## Code modules and geometry

- [`image\code\qrcodegen_calcSegmentBufferSize`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L42)
- [`image\code\qrcodegen_getModule`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L47)
- [`image\code\qrcodegen_getSize`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L48)
- [`image\code\quirc_resize`](../../docs/core_catalog/catalog/extras_quirc.lmx#L49)

<a id="purpose-configuration"></a>
## Data and options

- [`image\code\qrcodegen_isAlphanumeric`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L49)
- [`image\code\qrcodegen_isNumeric`](../../docs/core_catalog/catalog/extras_qrcodegen.lmx#L50)
- [`image\code\quirc_begin`](../../docs/core_catalog/catalog/extras_quirc.lmx#L41)
- [`image\code\quirc_count`](../../docs/core_catalog/catalog/extras_quirc.lmx#L42)
- [`image\code\quirc_decode`](../../docs/core_catalog/catalog/extras_quirc.lmx#L43)
- [`image\code\quirc_destroy`](../../docs/core_catalog/catalog/extras_quirc.lmx#L44)
- [`image\code\quirc_end`](../../docs/core_catalog/catalog/extras_quirc.lmx#L45)
- [`image\code\quirc_extract`](../../docs/core_catalog/catalog/extras_quirc.lmx#L46)
- [`image\code\quirc_flip`](../../docs/core_catalog/catalog/extras_quirc.lmx#L47)
- [`image\code\quirc_new`](../../docs/core_catalog/catalog/extras_quirc.lmx#L48)
- [`image\code\quirc_strerror`](../../docs/core_catalog/catalog/extras_quirc.lmx#L50)
- [`image\code\quirc_version`](../../docs/core_catalog/catalog/extras_quirc.lmx#L51)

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

[Example and result check](../../docs/core_catalog/bindings/extras_qrcodegen.help.lmx)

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

[Example and result check](../../docs/core_catalog/bindings/extras_quirc.help.lmx)

[All operator groups](../operators.en.md)
