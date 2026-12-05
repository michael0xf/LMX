# cute_png

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

<a id="library-bundles-extra-cute-png"></a>
## cute_png

PNG image helpers and a raw DEFLATE decoder. The decoder borrows input/output buffers and reports success separately from the output contents.

[Library help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx)

### Example

Inflate a single stored DEFLATE block containing the bytes abc.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_png\capi_aaeba1d4aaa853bc(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `in` | Readable bytes \[1, 3, 0, 252, 255, 97, 98, 99\]: final stored block, LEN = 3, complement 0xFFFC, payload abc. |
| `in_bytes` | `8` — Exact compressed byte count. |
| `out` | A writable native output buffer of exactly three bytes, initially all zero. |
| `out_bytes` | `3` — Output capacity in bytes. |

Conditions of this example:

- Keep both bounded buffers alive through the call; the fixture harness should also compare the decoded output with \[97, 98, 99\].

The example check expects: `1`.

[Example, result check and source references](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\cp_default_save_atlas`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L165) | `int cp_default_save_atlas ( const char * out_path_image , const char * out_path_atlas_txt , const cp_image_t * atlas , const cp_atlas_image_t * imgs , int img_count , const char * * names )` |
| [`image\cp_depallete_indexed_image`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L187) | `cp_image_t cp_depallete_indexed_image ( cp_indexed_image_t * img )` |
| [`image\cp_flip_image_horizontal`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L173) | `void cp_flip_image_horizontal ( cp_image_t * img )` |
| [`image\cp_free_indexed_png`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L183) | `void cp_free_indexed_png ( cp_indexed_image_t * img )` |
| [`image\cp_free_png`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L172) | `void cp_free_png ( cp_image_t * img )` |
| [`image\cp_inflate`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L142) | `int cp_inflate ( void * in , int in_bytes , void * out , int out_bytes )` |
| [`image\cp_load_blank`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L171) | `cp_image_t cp_load_blank ( int w , int h )` |
| [`image\cp_load_indexed_png`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L181) | `cp_indexed_image_t cp_load_indexed_png ( const char * file_name )` |
| [`image\cp_load_indexed_png_mem`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L182) | `cp_indexed_image_t cp_load_indexed_png_mem ( const void * png_data , int png_length )` |
| [`image\cp_load_png`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L169) | `cp_image_t cp_load_png ( const char * file_name )` |
| [`image\cp_load_png_mem`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L170) | `cp_image_t cp_load_png_mem ( const void * png_data , int png_length )` |
| [`image\cp_load_png_wh`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L176) | `void cp_load_png_wh ( const void * png_data , int png_length , int * w , int * h )` |
| [`image\cp_make_atlas`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L161) | `cp_image_t cp_make_atlas ( int atlasWidth , int atlasHeight , const cp_image_t * pngs , int png_count , cp_atlas_image_t * imgs_out )` |
| [`image\cp_premultiply`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L191) | `void cp_premultiply ( cp_image_t * img )` |
| [`image\cp_save_png`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L143) | `int cp_save_png ( const char * file_name , const cp_image_t * img )` |
| [`image\cp_save_png_to_memory`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L155) | `cp_saved_png_t cp_save_png_to_memory ( const cp_image_t * img )` |

[All operator groups](../operators.en.md) · [Images](image.en.md)
