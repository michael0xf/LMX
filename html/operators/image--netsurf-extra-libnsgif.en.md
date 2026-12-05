# libnsgif

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

<a id="library-netsurf-extra-libnsgif"></a>
## libnsgif

Scan and decode animated GIF data, distinguishing global palettes from per-frame palettes.

[Library help](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3) · [Operation catalog](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx)

### Example

A valid frame that uses only the global palette reports no local palette.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libnsgif\capi_7824027916fd19fc(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `gif` | Live nsgif\_t after successful scanning of a complete one-frame GIF with a global color table and no local color table. |
| `frame` | `0` — Existing first frame. |
| `table` | Writable array of NSGIF\_MAX\_COLOURS native uint32\_t entries, despite the expected no-palette result. |
| `entries` | Writable native size\_t initialized to sentinel 123. |

Conditions of this example:

- Keep the scanned GIF input bytes live through palette access; select an actual frame rather than using the out-of-range guard as the example.

The example check expects: `0`.

[Example, result check and source references](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\nsgif_create`](../../third_party/lmx_c99_compact/vendor/libnsgif/include/nsgif.h#L260) | Create the NSGIF object. `nsgif_error nsgif_create ( const nsgif_bitmap_cb_vt * bitmap_vt , nsgif_bitmap_fmt_t bitmap_fmt , nsgif_t * * gif_out )` |
| [`image\nsgif_data_complete`](../../third_party/lmx_c99_compact/vendor/libnsgif/include/nsgif.h#L321) | Tell libnsgif that all the gif data has been provided. `void nsgif_data_complete ( nsgif_t * gif )` |
| [`image\nsgif_data_scan`](../../third_party/lmx_c99_compact/vendor/libnsgif/include/nsgif.h#L301) | Scan the source image data. `nsgif_error nsgif_data_scan ( nsgif_t * gif , size_t size , const uint8_t * data )` |
| [`image\nsgif_destroy`](../../third_party/lmx_c99_compact/vendor/libnsgif/include/nsgif.h#L270) | Free a NSGIF object. `void nsgif_destroy ( nsgif_t * gif )` |
| [`image\nsgif_frame_decode`](../../third_party/lmx_c99_compact/vendor/libnsgif/include/nsgif.h#L358) | Decodes a GIF frame. `nsgif_error nsgif_frame_decode ( nsgif_t * gif , uint32_t frame , nsgif_bitmap_t * * bitmap )` |
| [`image\nsgif_frame_prepare`](../../third_party/lmx_c99_compact/vendor/libnsgif/include/nsgif.h#L342) | Prepare to show a frame. `nsgif_error nsgif_frame_prepare ( nsgif_t * gif , nsgif_rect_t * area , uint32_t * delay_cs , uint32_t * frame_new )` |
| [`image\nsgif_get_frame_info`](../../third_party/lmx_c99_compact/vendor/libnsgif/include/nsgif.h#L460) | Get information about a GIF from an nsgif\_t object. `const nsgif_frame_info_t * nsgif_get_frame_info ( const nsgif_t * gif , uint32_t frame )` |
| [`image\nsgif_get_info`](../../third_party/lmx_c99_compact/vendor/libnsgif/include/nsgif.h#L450) | Get information about a GIF from an nsgif\_t object. `const nsgif_info_t * nsgif_get_info ( const nsgif_t * gif )` |
| [`image\nsgif_global_palette`](../../third_party/lmx_c99_compact/vendor/libnsgif/include/nsgif.h#L476) | Get the global colour palette. `void nsgif_global_palette ( const nsgif_t * gif , uint32_t table [ NSGIF_MAX_COLOURS ] , size_t * entries )` |
| [`image\nsgif_local_palette`](../../third_party/lmx_c99_compact/vendor/libnsgif/include/nsgif.h#L495) | Get the local colour palette for a frame. `bool nsgif_local_palette ( const nsgif_t * gif , uint32_t frame , uint32_t table [ NSGIF_MAX_COLOURS ] , size_t * entries )` |
| [`image\nsgif_reset`](../../third_party/lmx_c99_compact/vendor/libnsgif/include/nsgif.h#L375) | Reset a GIF animation. `nsgif_error nsgif_reset ( nsgif_t * gif )` |
| [`image\nsgif_set_frame_delay_behaviour`](../../third_party/lmx_c99_compact/vendor/libnsgif/include/nsgif.h#L527) | Configure handling of small frame delays. `void nsgif_set_frame_delay_behaviour ( nsgif_t * gif , uint16_t delay_min , uint16_t delay_default )` |
| [`image\nsgif_str_disposal`](../../third_party/lmx_c99_compact/vendor/libnsgif/include/nsgif.h#L420) | Convert a disposal method to a string. `const char * nsgif_str_disposal ( enum nsgif_disposal disposal )` |
| [`image\nsgif_strerror`](../../third_party/lmx_c99_compact/vendor/libnsgif/include/nsgif.h#L249) | Convert an error code to a string. `const char * nsgif_strerror ( nsgif_error err )` |

[All operator groups](../operators.en.md) · [Images](image.en.md)
