# Metadata and file chunks

Metadata and file chunks — the libspng, LodePNG and Olive.c libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `state` | PNG context or metadata description being read or modified. |
| `chunk`, `chunks`, `n_chunks`, `type`, `length`, `chunk_size`, `data`, `cache_size`, `out`, `outsize`, `in`, `insize`, `pos`, `end` | PNG chunk type/content, counts, sizes and buffer bounds. CRC is computed for the selected chunk data. |

- [`image\lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L735)
- [`image\lodepng_chunk_append`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L747)
- [`image\lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L761)
- [`image\lodepng_chunk_create`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L773)
- [`image\lodepng_chunk_data`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L789)
- [`image\lodepng_chunk_data_const`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L801)
- [`image\lodepng_chunk_find`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L813)
- [`image\lodepng_chunk_find_const`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L827)
- [`image\lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L841)
- [`image\lodepng_chunk_length`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L853)
- [`image\lodepng_chunk_next`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L865)
- [`image\lodepng_chunk_next_const`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L878)
- [`image\lodepng_chunk_private`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L891)
- [`image\lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L903)
- [`image\lodepng_chunk_type`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L915)
- [`image\lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L928)
- [`image\lodepng_inspect_chunk`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1535)
- [`image\spng_get_chunk_limits`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L787)
- [`image\spng_get_unknown_chunks`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1053)
- [`image\spng_set_chunk_limits`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1106)
- [`image\spng_set_unknown_chunks`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1400)

<a id="family-metadata-text"></a>
### Text entries

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `info`, `color` | PNG context or metadata description being read or modified. |
| `key`, `text`, `n_text`, `langtag`, `transkey`, `str`, `font`, `code`, `oc`, `x`, `y`, `size` | Text keys/entries, language and translated key; text-drawing operations instead take a string, font, canvas and position. |

- [`image\lodepng_add_itext`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L693)
- [`image\lodepng_add_text`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L709)
- [`image\lodepng_clear_itext`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L965)
- [`image\lodepng_clear_text`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L977)
- [`image\lodepng_error_text`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1389)
- [`image\olivec_text`](../../docs/core_catalog/bindings/graphics_olive.lm3#L502)
- [`image\spng_get_text`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1013)
- [`image\spng_set_text`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1360)

<a id="family-metadata-color"></a>
### Color profiles and transparency

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx` | PNG context or metadata description being read or modified. |
| `bkgd`, `chrm`, `chrm_int`, `gama_int`, `gamma`, `iccp`, `n_splt`, `phys`, `rendering_intent`, `sbit`, `splt`, `trns` | Metadata of the named PNG type: background, chromaticity, gamma/ICC, palette, transparency, EXIF or time. Get reads it; Set supplies a replacement. |

- [`image\spng_get_bkgd`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L748)
- [`image\spng_get_chrm`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L761)
- [`image\spng_get_chrm_int`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L774)
- [`image\spng_get_gama`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L814)
- [`image\spng_get_gama_int`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L827)
- [`image\spng_get_iccp`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L853)
- [`image\spng_get_phys`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L920)
- [`image\spng_get_sbit`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L973)
- [`image\spng_get_splt`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L986)
- [`image\spng_get_srgb`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1000)
- [`image\spng_get_trns`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1040)
- [`image\spng_set_bkgd`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1067)
- [`image\spng_set_chrm`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1080)
- [`image\spng_set_chrm_int`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1093)
- [`image\spng_set_gama`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1147)
- [`image\spng_set_gama_int`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1160)
- [`image\spng_set_iccp`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1186)
- [`image\spng_set_phys`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1253)
- [`image\spng_set_sbit`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1320)
- [`image\spng_set_splt`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1333)
- [`image\spng_set_srgb`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1347)
- [`image\spng_set_trns`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1387)

<a id="family-metadata-fields"></a>
### Other image properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `info` | PNG context or metadata description being read or modified. |
| `hist`, `exif`, `exif_size`, `time` | Metadata of the named PNG type: background, chromaticity, gamma/ICC, palette, transparency, EXIF or time. Get reads it; Set supplies a replacement. |

- [`image\lodepng_clear_exif`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L941)
- [`image\lodepng_set_exif`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1642)
- [`image\spng_get_exif`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L801)
- [`image\spng_get_hist`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L840)
- [`image\spng_get_time`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1027)
- [`image\spng_set_exif`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1134)
- [`image\spng_set_hist`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1173)
- [`image\spng_set_time`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L1374)

[All operator groups](../operators.en.md) · [Images](image.en.md)
