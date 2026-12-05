# Metadata and file chunks

Metadata and file chunks — the libspng, LodePNG and Olive.c libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_libspng.lm3) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_olive.lm3) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |

<a id="purpose-metadata"></a>
## Metadata and file chunks

Metadata describes the image and its representation: text, color profiles, transparency and PNG chunks. Chunk operations read or construct an individual file component; pixel decoding is a separate step.

For example, a PNG caption lives in a text chunk, separately from its pixels. Find or create the text entry, then save the image with the updated metadata.

<a id="family-metadata-chunks"></a>
### PNG chunks and integrity checks

- `image\lodepng_chunk_ancillary`
- `image\lodepng_chunk_append`
- `image\lodepng_chunk_check_crc`
- `image\lodepng_chunk_create`
- `image\lodepng_chunk_data`
- `image\lodepng_chunk_data_const`
- `image\lodepng_chunk_find`
- `image\lodepng_chunk_find_const`
- `image\lodepng_chunk_generate_crc`
- `image\lodepng_chunk_length`
- `image\lodepng_chunk_next`
- `image\lodepng_chunk_next_const`
- `image\lodepng_chunk_private`
- `image\lodepng_chunk_safetocopy`
- `image\lodepng_chunk_type`
- `image\lodepng_chunk_type_equals`
- `image\lodepng_inspect_chunk`
- `image\spng_get_chunk_limits`
- `image\spng_get_unknown_chunks`
- `image\spng_set_chunk_limits`
- `image\spng_set_unknown_chunks`

<a id="family-metadata-text"></a>
### Text entries

- `image\lodepng_add_itext`
- `image\lodepng_add_text`
- `image\lodepng_clear_itext`
- `image\lodepng_clear_text`
- `image\lodepng_error_text`
- `image\olivec_text`
- `image\spng_get_text`
- `image\spng_set_text`

<a id="family-metadata-color"></a>
### Color profiles and transparency

- `image\spng_get_bkgd`
- `image\spng_get_chrm`
- `image\spng_get_chrm_int`
- `image\spng_get_gama`
- `image\spng_get_gama_int`
- `image\spng_get_iccp`
- `image\spng_get_phys`
- `image\spng_get_sbit`
- `image\spng_get_splt`
- `image\spng_get_srgb`
- `image\spng_get_trns`
- `image\spng_set_bkgd`
- `image\spng_set_chrm`
- `image\spng_set_chrm_int`
- `image\spng_set_gama`
- `image\spng_set_gama_int`
- `image\spng_set_iccp`
- `image\spng_set_phys`
- `image\spng_set_sbit`
- `image\spng_set_splt`
- `image\spng_set_srgb`
- `image\spng_set_trns`

<a id="family-metadata-fields"></a>
### Other image properties

- `image\lodepng_clear_exif`
- `image\lodepng_set_exif`
- `image\spng_get_exif`
- `image\spng_get_hist`
- `image\spng_get_time`
- `image\spng_set_exif`
- `image\spng_set_hist`
- `image\spng_set_time`

[All operator groups](../operators.en.md) · [Images](image.en.md)
