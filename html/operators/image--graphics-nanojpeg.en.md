# nanojpeg

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

<a id="library-graphics-nanojpeg"></a>
## nanojpeg

Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state.

[Library help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) · [Operation catalog](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx)

### Example

Read width 16 after successfully decoding a valid 16 by 8 baseline JPEG fixture.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_nanojpeg\capi_ce856e10ad48ded1(request := activeRequest)
```

Conditions of this example:

- The fixture runs njInit and successfully decodes a complete 16x8 baseline JPEG before calling this no-argument getter.
- Isolate the global decoder from concurrent decode/done calls and release its buffers with njDone.

The example check expects: `16`.

[Example, result check and source references](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\njDecode`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L138) | `nj_result_t njDecode ( const void * jpeg , const int size )` |
| [`image\njDone`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L171) | `void njDone ( void )` |
| [`image\njGetHeight`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L146) | `int njGetHeight ( void )` |
| [`image\njGetImage`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L160) | `unsigned char * njGetImage ( void )` |
| [`image\njGetImageSize`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L165) | `int njGetImageSize ( void )` |
| [`image\njGetWidth`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L142) | `int njGetWidth ( void )` |
| [`image\njInit`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L130) | `void njInit ( void )` |
| [`image\njIsColor`](../../third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L151) | `int njIsColor ( void )` |

[All operator groups](../operators.en.md) · [Images](image.en.md)
