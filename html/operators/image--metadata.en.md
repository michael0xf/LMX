# Metadata and file chunks

Metadata and file chunks — the libspng, LodePNG and Olive.c libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L82815) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L87221) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L89024) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |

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

- [`image\lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L100913)
- [`image\lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L100914)
- [`image\lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L100915)
- [`image\lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L100916)
- [`image\lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L100917)
- [`image\lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L100918)
- [`image\lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L100919)
- [`image\lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L100920)
- [`image\lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L100921)
- [`image\lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L100922)
- [`image\lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L100923)
- [`image\lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L100924)
- [`image\lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L100925)
- [`image\lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L100926)
- [`image\lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L100927)
- [`image\lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L100928)
- [`image\lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L100971)
- [`image\spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L101057)
- [`image\spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L101077)
- [`image\spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L101081)
- [`image\spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L101103)

<a id="family-metadata-text"></a>
### Text entries

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `info`, `color` | PNG context or metadata description being read or modified. |
| `key`, `text`, `n_text`, `langtag`, `transkey`, `str`, `font`, `code`, `oc`, `x`, `y`, `size` | Text keys/entries, language and translated key; text-drawing operations instead take a string, font, canvas and position. |

- [`image\lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L100910)
- [`image\lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L100911)
- [`image\lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L100931)
- [`image\lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L100932)
- [`image\lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L100960)
- [`image\olivec_text`](../../docs/core_catalog/bindings/image.lm2#L101032)
- [`image\spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L101074)
- [`image\spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L101100)

<a id="family-metadata-color"></a>
### Color profiles and transparency

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx` | PNG context or metadata description being read or modified. |
| `bkgd`, `chrm`, `chrm_int`, `gama_int`, `gamma`, `iccp`, `n_splt`, `phys`, `rendering_intent`, `sbit`, `splt`, `trns` | Metadata of the named PNG type: background, chromaticity, gamma/ICC, palette, transparency, EXIF or time. Get reads it; Set supplies a replacement. |

- [`image\spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L101054)
- [`image\spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L101055)
- [`image\spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L101056)
- [`image\spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L101059)
- [`image\spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L101060)
- [`image\spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L101062)
- [`image\spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L101067)
- [`image\spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L101071)
- [`image\spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L101072)
- [`image\spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L101073)
- [`image\spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L101076)
- [`image\spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L101078)
- [`image\spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L101079)
- [`image\spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L101080)
- [`image\spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L101084)
- [`image\spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L101085)
- [`image\spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L101087)
- [`image\spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L101092)
- [`image\spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L101097)
- [`image\spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L101098)
- [`image\spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L101099)
- [`image\spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L101102)

<a id="family-metadata-fields"></a>
### Other image properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `info` | PNG context or metadata description being read or modified. |
| `hist`, `exif`, `exif_size`, `time` | Metadata of the named PNG type: background, chromaticity, gamma/ICC, palette, transparency, EXIF or time. Get reads it; Set supplies a replacement. |

- [`image\lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L100929)
- [`image\lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L100979)
- [`image\spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L101058)
- [`image\spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L101061)
- [`image\spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L101075)
- [`image\spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L101083)
- [`image\spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L101086)
- [`image\spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L101101)

[All operator groups](../operators.en.md) · [Images](image.en.md)
