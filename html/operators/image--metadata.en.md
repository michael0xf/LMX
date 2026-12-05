# Metadata and file chunks

Metadata and file chunks — the libspng, LodePNG and Olive.c libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L74427) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L78414) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L80035) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |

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

- [`image\lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L78817)
- [`image\lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L79023)
- [`image\lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L78822)
- [`image\lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L78662)
- [`image\lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L78827)
- [`image\lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L78832)
- [`image\lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L78446)
- [`image\lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L78451)
- [`image\lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L78837)
- [`image\lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L78842)
- [`image\lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L78863)
- [`image\lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L78868)
- [`image\lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L78847)
- [`image\lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L78852)
- [`image\lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L78421)
- [`image\lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L78879)
- [`image\lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L78778)
- [`image\spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L74793)
- [`image\spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L74805)
- [`image\spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L74665)
- [`image\spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L74628)

<a id="family-metadata-text"></a>
### Text entries

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `info`, `color` | PNG context or metadata description being read or modified. |
| `key`, `text`, `n_text`, `langtag`, `transkey`, `str`, `font`, `code`, `oc`, `x`, `y`, `size` | Text keys/entries, language and translated key; text-drawing operations instead take a string, font, canvas and position. |

- [`image\lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L78999)
- [`image\lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L79011)
- [`image\lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L78925)
- [`image\lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L78930)
- [`image\lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L79114)
- [`image\olivec_text`](../../docs/core_catalog/bindings/image.lm2#L80321)
- [`image\spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L75024)
- [`image\spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L74652)

<a id="family-metadata-color"></a>
### Color profiles and transparency

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx` | PNG context or metadata description being read or modified. |
| `bkgd`, `chrm`, `chrm_int`, `gama_int`, `gamma`, `iccp`, `n_splt`, `phys`, `rendering_intent`, `sbit`, `splt`, `trns` | Metadata of the named PNG type: background, chromaticity, gamma/ICC, palette, transparency, EXIF or time. Get reads it; Set supplies a replacement. |

- [`image\spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L74744)
- [`image\spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L74760)
- [`image\spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L74776)
- [`image\spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L74854)
- [`image\spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L74843)
- [`image\spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L74881)
- [`image\spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L74941)
- [`image\spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L74995)
- [`image\spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L75012)
- [`image\spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L74973)
- [`image\spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L75051)
- [`image\spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L74749)
- [`image\spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L74765)
- [`image\spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L74781)
- [`image\spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L74455)
- [`image\spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L74677)
- [`image\spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L74886)
- [`image\spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L74946)
- [`image\spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L75000)
- [`image\spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L74640)
- [`image\spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L74702)
- [`image\spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L75056)

<a id="family-metadata-fields"></a>
### Other image properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `info` | PNG context or metadata description being read or modified. |
| `hist`, `exif`, `exif_size`, `time` | Metadata of the named PNG type: background, chromaticity, gamma/ICC, palette, transparency, EXIF or time. Get reads it; Set supplies a replacement. |

- [`image\lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L78915)
- [`image\lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L78689)
- [`image\spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L74816)
- [`image\spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L74865)
- [`image\spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L75035)
- [`image\spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L74821)
- [`image\spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L74870)
- [`image\spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L75040)

[All operator groups](../operators.en.md) · [Images](image.en.md)
