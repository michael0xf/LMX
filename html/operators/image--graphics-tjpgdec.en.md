# tjpgdec

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

<a id="library-graphics-tjpgdec"></a>
## tjpgdec

Decode baseline JPEG through a synchronous stream callback and caller-provided work pool.

[Library help](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/graphics_tjpgdec.lm3) · [Operation catalog](../../docs/core_catalog/catalog/graphics_tjpgdec.lmx)

### Example

A 16-byte zero stream reaches EOF before an SOI marker and returns JDR_INP.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_tjpgdec\capi_2d369764c2d816c7(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `jd` | Writable blank JDEC owned by this fixture. |
| `infunc` | Admitted synchronous C input callback that reads from dev, returns actual bytes consumed, and returns 0 at EOF; it never sends Message to obtain its return value. |
| `pool` | Properly aligned writable 4096-byte work pool. |
| `sz_pool` | `4096` — Actual pool byte capacity. |
| `dev` | Live fixture stream state for exactly 16 zero bytes, initially positioned at offset zero. |

Conditions of this example:

- Keep the callback, stream state and pool alive until the call returns; the expected error depends on reaching stream EOF, not on insufficient pool storage.
- Admit an explicit JRESULT ordinal observer; the saved return model is NativeValue.

The example check expects: `2`.

[Example, result check and source references](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\jd_decomp`](../../third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L95) | `JRESULT jd_decomp ( JDEC * jd , int ( * outfunc ) ( JDEC * , void * , JRECT * ) , uint8_t scale )` |
| [`image\jd_prepare`](../../third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L94) | `JRESULT jd_prepare ( JDEC * jd , size_t ( * infunc ) ( JDEC * , uint8_t * , size_t ) , void * pool , size_t sz_pool , void * dev )` |

[All operator groups](../operators.en.md) · [Images](image.en.md)
