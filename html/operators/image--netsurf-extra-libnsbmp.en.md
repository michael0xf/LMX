# libnsbmp

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

<a id="library-netsurf-extra-libnsbmp"></a>
## libnsbmp

Analyze BMP and ICO data, select the closest icon size and decode through caller-supplied bitmap callbacks.

[Library help](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3) · [Operation catalog](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx)

### Example

Select the exact 32 by 32 image from an analyzed ICO containing 16 by 16 and 32 by 32 images.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libnsbmp\capi_f7586062245cbde5(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `ico` | Live ico\_collection initialized with valid bitmap callbacks and successfully analyzed with ico\_analyse on a complete two-image 16x16/32x32 ICO fixture. |
| `width` | `32` — Requested icon width. |
| `height` | `32` — Requested icon height. |

Conditions of this example:

- The returned bmp\_image is borrowed from the collection; keep the ICO bytes and collection live and finalize the collection afterwards.

Expected value used by the example check: `1`.

[Example, result check and source references](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\bmp_analyse`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L175) | Analyse a BMP prior to decoding. `bmp_result bmp_analyse ( bmp_image * bmp , size_t size , uint8_t * data )` |
| [`image\bmp_create`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L149) | Initialises bitmap ready for analysing the bitmap. `bmp_result bmp_create ( bmp_image * bmp , bmp_bitmap_callback_vt * callbacks )` |
| [`image\bmp_decode`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L202) | `bmp_result bmp_decode ( bmp_image * bmp )` |
| [`image\bmp_decode_trans`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L220) | Decode a BMP using "limited transparency" `bmp_result bmp_decode_trans ( bmp_image * bmp , uint32_t transparent_colour )` |
| [`image\bmp_finalise`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L239) | Finalise a BMP prior to destruction. `void bmp_finalise ( bmp_image * bmp )` |
| [`image\ico_analyse`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L190) | Analyse an ICO prior to decoding. `bmp_result ico_analyse ( ico_collection * ico , size_t size , uint8_t * data )` |
| [`image\ico_collection_create`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L158) | Initialises icon ready for analysing the icon `bmp_result ico_collection_create ( ico_collection * ico , bmp_bitmap_callback_vt * callbacks )` |
| [`image\ico_finalise`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L246) | Finalise an ICO prior to destruction. `void ico_finalise ( ico_collection * ico )` |
| [`image\ico_find`](../../third_party/lmx_c99_compact/vendor/libnsbmp/include/libnsbmp.h#L232) | Finds the closest BMP within an ICO collection `bmp_image * ico_find ( ico_collection * ico , uint16_t width , uint16_t height )` |

[All operator groups](../operators.en.md) · [Images](image.en.md)
