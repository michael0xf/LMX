# TIFF images

TIFF images — the LibTIFF library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\tiff`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibTIFF | [Help](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L80422) | Read and write TIFF data and use its color-space conversion helpers. |

## Contents

- [Image reading](#purpose-read)
- [Image writing](#purpose-write)
- [Directories, tags and metadata](#purpose-directories)
- [Tiles, strips and sizes](#purpose-tiles)
- [Colors and conversions](#purpose-colors)
- [Files, memory and diagnostics](#purpose-resources)

<a id="purpose-read"></a>
## Image reading

Read TIFF by scanlines, strips or tiles according to the file layout. Choose the matching reader and supply a suitably sized buffer; RGBA helpers additionally convert the representation.

<a id="family-read-whole"></a>
### Obtaining an RGBA image

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1` | Open TIFF file. |
| `TIFFReadRGBAImage*`: `arg2`, `arg3`, `arg4` | Width, height and output array of width × height RGBA pixels, one uint32_t per pixel. |
| `TIFFReadRGBAImage`: `arg5`; `TIFFReadRGBAImageOriented`: `arg5`, `arg6` | In the basic variant arg5 stops reading on an error. In Oriented, arg5 selects output orientation and arg6 enables stopping on an error. |
| `TIFFReadRGBAStrip*`: `arg2`, `arg3` | Strip starting row and RGBA output array. |
| `TIFFReadRGBATile*`: `arg2`, `arg3`, `arg4` | Tile starting column, row and RGBA output array. |
| `stop_on_error` | In Ext variants, stops decoding at the first error. |

- [`image\tiff\TIFFReadRGBAImage`](../../docs/core_catalog/bindings/image.lm2#L81800)

  Read the specified image into an ABGR-format raster. Use bottom left origin for raster by default.

  **Call shape [`TIFFReadRGBAImage`](../../docs/core_catalog/bindings/image.lm2#L81800):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAImage(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_getimage.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-659)

  Source: [tif_getimage.c:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L655) · [tiffio.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ba6873cef6396084).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBAImageOriented`](../../docs/core_catalog/bindings/image.lm2#L81838)

  Read the specified image into an ABGR-format rastertaking in account specified orientation.

  **Call shape [`TIFFReadRGBAImageOriented`](../../docs/core_catalog/bindings/image.lm2#L81838):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAImageOriented(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_getimage.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-634)

  Source: [tif_getimage.c:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L630) · [tiffio.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_863e3bba3696bc69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBAStrip`](../../docs/core_catalog/bindings/image.lm2#L81732)

  Read a whole strip off data from the file, and convert to RGBA form. If this is the last strip, then it will only contain the portion of the strip that is actually within the image space. The result is organized in bottom to top form.

  **Call shape [`TIFFReadRGBAStrip`](../../docs/core_catalog/bindings/image.lm2#L81732):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAStrip(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_getimage.c:3426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3426)

  Source: [tif_getimage.c:3419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3419) · [tiffio.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_4c9231f42126911b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBAStripExt`](../../docs/core_catalog/bindings/image.lm2#L81748)

  **Call shape [`TIFFReadRGBAStripExt`](../../docs/core_catalog/bindings/image.lm2#L81748):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAStripExt(input_arg1 input_arg2 input_arg3 input_stop_on_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_getimage.c:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3432)

  Source: [tiffio.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L486) · [tif_getimage.c:3432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3432)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_cd8b457c903fdcb0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBATile`](../../docs/core_catalog/bindings/image.lm2#L81781)

  Read a whole tile off data from the file, and convert to RGBA form. The returned RGBA data is organized from bottom to top of tile, and may include zeroed areas if the tile extends off the image.

  **Call shape [`TIFFReadRGBATile`](../../docs/core_catalog/bindings/image.lm2#L81781):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBATile(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_getimage.c:3501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3501)

  Source: [tif_getimage.c:3495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3495) · [tiffio.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ff4e3f3b2ecfd4ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBATileExt`](../../docs/core_catalog/bindings/image.lm2#L81817)

  **Call shape [`TIFFReadRGBATileExt`](../../docs/core_catalog/bindings/image.lm2#L81817):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBATileExt(input_arg1 input_arg2 input_arg3 input_arg4 input_stop_on_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_getimage.c:3507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3507)

  Source: [tiffio.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L488) · [tif_getimage.c:3507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3507)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8e58091c671188f5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-read-tiles"></a>
### Reading tiles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `tile`; `x`, `y`, `z`, `s` | Tile index, or its origin and sample-plane index for planar channel storage. |
| `buf`, `size` | Output storage and byte limit. ReadEncodedTile decodes the tile; ReadRawTile reads its stored bytes. |

- [`image\tiff\TIFFIsTiled`](../../docs/core_catalog/bindings/image.lm2#L82277)

  Return nonzero if file is organized in tiles; zero if organized as strips.

  **Call shape [`TIFFIsTiled`](../../docs/core_catalog/bindings/image.lm2#L82277):**

  ```lm2
  image\tiff\libtiff\TIFFIsTiled(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-866)

  Source: [tif_open.c:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L862) · [tiffio.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_79772dcd77b41f63).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L81632)

  Read a tile of data and decompress the specified amount into the user-supplied buffer.

  **Call shape [`TIFFReadEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L81632):**

  ```lm2
  image\tiff\libtiff\TIFFReadEncodedTile(input_tif input_tile input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_read.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1039)

  Source: [tif_read.c:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1035) · [tiffio.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L572)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_319fbd1a381ed05a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRawTile`](../../docs/core_catalog/bindings/image.lm2#L81641)

  Read a tile of data from the file.

  **Call shape [`TIFFReadRawTile`](../../docs/core_catalog/bindings/image.lm2#L81641):**

  ```lm2
  image\tiff\libtiff\TIFFReadRawTile(input_tif input_tile input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_read.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1260)

  Source: [tif_read.c:1257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1257) · [tiffio.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L574)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f27dedd1d73e13c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadTile`](../../docs/core_catalog/bindings/image.lm2#L81305)

  Read and decompress a tile of data. The tile is selected by the (x,y,z,s) coordinates.

  **Call shape [`TIFFReadTile`](../../docs/core_catalog/bindings/image.lm2#L81305):**

  ```lm2
  image\tiff\libtiff\TIFFReadTile(input_tif input_buf input_x input_y input_z input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_read.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1026)

  Source: [tif_read.c:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1022) · [tiffio.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_84e6ffeda825c37a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-read-strips"></a>
### Reading strips

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `strip` | Image strip index. |
| `buf`, `size` | Output buffer and byte limit. Encoded decodes a strip; Raw returns stored bytes. |

- [`image\tiff\TIFFReadEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L81582)

  Read a strip of data and decompress the specified amount into the user-supplied buffer.

  **Call shape [`TIFFReadEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L81582):**

  ```lm2
  image\tiff\libtiff\TIFFReadEncodedStrip(input_tif input_strip input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_read.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-570)

  Source: [tif_read.c:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L566) · [tiffio.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L568)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_4ca06bd01fc79f91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRawStrip`](../../docs/core_catalog/bindings/image.lm2#L81591)

  Read a strip of data from the file.

  **Call shape [`TIFFReadRawStrip`](../../docs/core_catalog/bindings/image.lm2#L81591):**

  ```lm2
  image\tiff\libtiff\TIFFReadRawStrip(input_tif input_strip input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_read.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-775)

  Source: [tif_read.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L772) · [tiffio.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0a2a4603f90c33ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-read-lines"></a>
### Scanlines and input buffers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `buf`, `row`, `sample` | One decoded scanline buffer, row index and sample plane. TIFFScanlineSize gives the required row capacity. |
| `bp`, `size` | TIFF input work buffer and byte capacity. |
| `strile`, `inbuf`, `insize`, `outbuf`, `outsize` | Strip/tile index, encoded input and decoding output buffer; both sizes are bytes. |

- [`image\tiff\TIFFGetReadProc`](../../docs/core_catalog/bindings/image.lm2#L82137)

  Return pointer to file read method.

  **Call shape [`TIFFGetReadProc`](../../docs/core_catalog/bindings/image.lm2#L82137):**

  ```lm2
  image\tiff\libtiff\TIFFGetReadProc(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-919)

  Source: [tif_open.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L916) · [tiffio.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_cdc2701fa9b2720b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRasterScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L82425)

  **Call shape [`TIFFRasterScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L82425):**

  ```lm2
  image\tiff\libtiff\TIFFRasterScanlineSize(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_strip.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-409)

  Source: [tiffio.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_3d3392e9d73b2725).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRasterScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L82471)

  Return the number of bytes required to store a complete decoded and packed raster scanline (as opposed to the I/O size returned by TIFFScanlineSize which may be less if data is store as separate planes).

  **Call shape [`TIFFRasterScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L82471):**

  ```lm2
  image\tiff\libtiff\TIFFRasterScanlineSize64(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_strip.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-391)

  Source: [tif_strip.c:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L385) · [tiffio.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_11dfc8b0ba97efd3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L81252)

  Setup the raw data buffer in preparation for reading a strip of raw data. If the buffer is specified as zero, then a buffer of appropriate size is allocated by the library. Otherwise, the client must guarantee that the buffer is large enough to hold any individual strip of raw data.

  **Call shape [`TIFFReadBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L81252):**

  ```lm2
  image\tiff\libtiff\TIFFReadBufferSetup(input_tif input_bp input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_read.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1486)

  Source: [tif_read.c:1477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1477) · [tiffio.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L440)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b4ffc73dad62de61).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadFromUserBuffer`](../../docs/core_catalog/bindings/image.lm2#L81692)

  Use the provided input buffer (inbuf, insize) and decompress it into (outbuf, outsize). This function replaces the use of TIFFReadEncodedStrip()/TIFFReadEncodedTile() when the user can provide the buffer for the input data, for example when he wants to avoid libtiff to read the strile offset/count values from the [Strip|Tile][Offsets/ByteCounts] array. inbuf content must be writable (if bit reversal is needed) Returns 1 in case of success, 0 otherwise.

  **Call shape [`TIFFReadFromUserBuffer`](../../docs/core_catalog/bindings/image.lm2#L81692):**

  ```lm2
  image\tiff\libtiff\TIFFReadFromUserBuffer(input_tif input_strile input_inbuf input_insize input_outbuf input_outsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_read.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1661)

  Source: [tif_read.c:1652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1652) · [tiffio.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L576)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0aa823f358536136).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadScanline`](../../docs/core_catalog/bindings/image.lm2#L81276)

  **Call shape [`TIFFReadScanline`](../../docs/core_catalog/bindings/image.lm2#L81276):**

  ```lm2
  image\tiff\libtiff\TIFFReadScanline(input_tif input_buf input_row input_sample)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_read.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-489)

  Source: [tiffio.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_532880442c2a0dc9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-read-directory"></a>
### Selecting a directory to read

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `diroff` | Directory byte offset in the file. TIFFReadDirectory advances to the next directory. |
| `infoarray` | Allowed-tag description for a custom directory. |

- [`image\tiff\TIFFReadCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L81436)

  Read custom directory from the arbitrary offset. The code is very similar to TIFFReadDirectory().

  **Call shape [`TIFFReadCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L81436):**

  ```lm2
  image\tiff\libtiff\TIFFReadCustomDirectory(input_tif input_diroff input_infoarray)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirread.c:5374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5374)

  Source: [tif_dirread.c:5370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5370) · [tiffio.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_4cde705b661748e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadDirectory`](../../docs/core_catalog/bindings/image.lm2#L82416)

  Read the next TIFF directory from a file and convert it to the internal format. We read directories sequentially.

  **Call shape [`TIFFReadDirectory`](../../docs/core_catalog/bindings/image.lm2#L82416):**

  ```lm2
  image\tiff\libtiff\TIFFReadDirectory(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirread.c:4328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-4328)

  Source: [tif_dirread.c:4324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L4324) · [tiffio.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e9f0444ab9f7c29e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L81402)

  EXIF is important special case of custom IFD, so we have a special function to read it.

  **Call shape [`TIFFReadEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L81402):**

  ```lm2
  image\tiff\libtiff\TIFFReadEXIFDirectory(input_tif input_diroff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirread.c:5560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5560)

  Source: [tif_dirread.c:5556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5556) · [tiffio.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ec3b982d4dd93cb4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L81409)

  --: EXIF-GPS custom directory reading as another special case of custom IFD.

  **Call shape [`TIFFReadGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L81409):**

  ```lm2
  image\tiff\libtiff\TIFFReadGPSDirectory(input_tif input_diroff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirread.c:5568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5568)

  Source: [tif_dirread.c:5565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5565) · [tiffio.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f3a1383a41b42dc3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-read-chromaticity"></a>
### Chromaticity decoding

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | Output chromaticity coordinates u′ and v′. |
| `arg3` | Packed chromaticity index to decode. |

- [`image\tiff\uv_decode`](../../docs/core_catalog/bindings/image.lm2#L81942)

  **Call shape [`uv_decode`](../../docs/core_catalog/bindings/image.lm2#L81942):**

  ```lm2
  image\tiff\libtiff\uv_decode(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_luv.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-993)

  Source: [tiffio.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L619) · [tif_luv.c:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L993)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_1487229d27c7dc59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="purpose-write"></a>
## Image writing

Before writing, set dimensions, sample types and data organization through tags. Then write scanlines, strips or tiles in that representation and finish the image directory.

<a id="family-write-tiles"></a>
### Writing tiles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `tile`; `x`, `y`, `z`, `s` | Tile index, or coordinates and sample-plane index. |
| `data`, `cc`; `buf` | Input storage and byte count. WriteEncodedTile compresses samples; WriteRawTile writes already encoded bytes; WriteTile takes a full tile of samples. |

- [`image\tiff\TIFFWriteEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L81659)

  Encode the supplied data and write it to the specified tile. There must be space for the data. The function clamps individual writes to a tile to the tile size, but does not (and can not) check that multiple writes to the same tile do not write more than tile size data.

  **Call shape [`TIFFWriteEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L81659):**

  ```lm2
  image\tiff\libtiff\TIFFWriteEncodedTile(input_tif input_tile input_data input_cc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_write.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-448)

  Source: [tif_write.c:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L436) · [tiffio.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L583)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_617db38a761fd4a2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteRawTile`](../../docs/core_catalog/bindings/image.lm2#L81669)

  Write the supplied data to the specified strip. There must be space for the data; we don't check if strips overlap!

  **Call shape [`TIFFWriteRawTile`](../../docs/core_catalog/bindings/image.lm2#L81669):**

  ```lm2
  image\tiff\libtiff\TIFFWriteRawTile(input_tif input_tile input_data input_cc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_write.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-567)

  Source: [tif_write.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L558) · [tiffio.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L585)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_9c328cc646a8e45b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteTile`](../../docs/core_catalog/bindings/image.lm2#L81316)

  Write and compress a tile of data. The tile is selected by the (x,y,z,s) coordinates.

  **Call shape [`TIFFWriteTile`](../../docs/core_catalog/bindings/image.lm2#L81316):**

  ```lm2
  image\tiff\libtiff\TIFFWriteTile(input_tif input_buf input_x input_y input_z input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_write.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-421)

  Source: [tif_write.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L417) · [tiffio.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L564)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_19ec7bf35183aa91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-write-strips"></a>
### Writing strips

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `strip` | Strip index to write. |
| `data`, `cc` | Input storage and byte count. Encoded compresses samples; Raw writes already encoded data. |

- [`image\tiff\TIFFWriteEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L81607)

  Encode the supplied data and write it to the specified strip.

  **Call shape [`TIFFWriteEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L81607):**

  ```lm2
  image\tiff\libtiff\TIFFWriteEncodedStrip(input_tif input_strip input_data input_cc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_write.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-249)

  Source: [tif_write.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L243) · [tiffio.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L579)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_6b16e2d9fe14ac5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteRawStrip`](../../docs/core_catalog/bindings/image.lm2#L81616)

  Write the supplied data to the specified strip.

  **Call shape [`TIFFWriteRawStrip`](../../docs/core_catalog/bindings/image.lm2#L81616):**

  ```lm2
  image\tiff\libtiff\TIFFWriteRawStrip(input_tif input_strip input_data input_cc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_write.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-362)

  Source: [tif_write.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L357) · [tiffio.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L581)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_dcf0dd20aa8c5a8c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-write-lines"></a>
### Scanlines and output buffers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `buf`, `row`, `sample` | Input scanline samples, row index and sample-plane index. |
| `bp`, `size` | TIFF output work buffer and byte capacity. |

- [`image\tiff\TIFFGetWriteProc`](../../docs/core_catalog/bindings/image.lm2#L82143)

  Return pointer to file write method.

  **Call shape [`TIFFGetWriteProc`](../../docs/core_catalog/bindings/image.lm2#L82143):**

  ```lm2
  image\tiff\libtiff\TIFFGetWriteProc(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-924)

  Source: [tif_open.c:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L921) · [tiffio.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L428)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_d7db1f3e93a3fddb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L81260)

  Setup the raw data buffer used for encoding.

  **Call shape [`TIFFWriteBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L81260):**

  ```lm2
  image\tiff\libtiff\TIFFWriteBufferSetup(input_tif input_bp input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_write.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-713)

  Source: [tif_write.c:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L710) · [tiffio.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L441)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_96404151f108f5b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteScanline`](../../docs/core_catalog/bindings/image.lm2#L81284)

  **Call shape [`TIFFWriteScanline`](../../docs/core_catalog/bindings/image.lm2#L81284):**

  ```lm2
  image\tiff\libtiff\TIFFWriteScanline(input_tif input_buf input_row input_sample)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_write.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-47)

  Source: [tiffio.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_9ebf776d5177c96c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-write-directory"></a>
### Writing an image directory

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1` | Open TIFF file with a prepared current directory. |
| `TIFFWriteCustomDirectory`: `arg2` | Output storage for the written directory’s file offset. |

- [`image\tiff\TIFFRewriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L82297)

  Similar to TIFFWriteDirectory(), but if the directory has already been written once, it is relocated to the end of the file, in case it has changed in size. Note that this will result in the loss of the previously used directory space.

  **Call shape [`TIFFRewriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L82297):**

  ```lm2
  image\tiff\libtiff\TIFFRewriteDirectory(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirwrite.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-482)

  Source: [tif_dirwrite.c:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L476) · [tiffio.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5f569faf90aca047).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L81355)

  **Call shape [`TIFFWriteCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L81355):**

  ```lm2
  image\tiff\libtiff\TIFFWriteCustomDirectory(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirwrite.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-303)

  Source: [tiffio.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L457) · [tif_dirwrite.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_4d69ea5273519ed3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L82309)

  Write the contents of the current directory to the specified file. This routine doesn't handle overwriting a directory with auxiliary storage that's been changed.

  **Call shape [`TIFFWriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L82309):**

  ```lm2
  image\tiff\libtiff\TIFFWriteDirectory(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirwrite.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-238)

  Source: [tif_dirwrite.c:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L232) · [tiffio.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L456)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_a919531025ef3d06).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-write-finish"></a>
### Write checks and flushing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `off` | New write offset in file bytes. |
| `TIFFWriteCheck`: `arg1`, `arg2`, `arg3` | TIFF file, tiled-writing flag and module name for diagnostics. |

- [`image\tiff\TIFFFlush`](../../docs/core_catalog/bindings/image.lm2#L82403)

  TIFF Library.

  **Call shape [`TIFFFlush`](../../docs/core_catalog/bindings/image.lm2#L82403):**

  ```lm2
  image\tiff\libtiff\TIFFFlush(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_flush.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-30)

  Source: [tif_flush.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L25) · [tiffio.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f6195af5dbe83e48).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFlushData`](../../docs/core_catalog/bindings/image.lm2#L82409)

  Flush buffered data to the file.

  **Call shape [`TIFFFlushData`](../../docs/core_catalog/bindings/image.lm2#L82409):**

  ```lm2
  image\tiff\libtiff\TIFFFlushData(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_flush.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-146)

  Source: [tif_flush.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L137) · [tiffio.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_559f8fa69fd607f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetWriteOffset`](../../docs/core_catalog/bindings/image.lm2#L81421)

  Set the current write offset. This should only be used to set the offset to a known previous location (very carefully), or to 0 so that the next write gets appended to the end of the file.

  **Call shape [`TIFFSetWriteOffset`](../../docs/core_catalog/bindings/image.lm2#L81421):**

  ```lm2
  image\tiff\libtiff\TIFFSetWriteOffset(input_tif input_off)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_write.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-1022)

  Source: [tif_write.c:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L1016) · [tiffio.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L590)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_faa83f12d3a96423).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteCheck`](../../docs/core_catalog/bindings/image.lm2#L81208)

  Verify file is writable and that the directory information is setup properly. In doing the latter we also "freeze" the state of the directory so that important information is not changed.

  **Call shape [`TIFFWriteCheck`](../../docs/core_catalog/bindings/image.lm2#L81208):**

  ```lm2
  image\tiff\libtiff\TIFFWriteCheck(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_write.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-641)

  Source: [tif_write.c:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L635) · [tiffio.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8a2ec1a9c73af85f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-write-chromaticity"></a>
### Chromaticity encoding

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | Input chromaticity coordinates u′ and v′. |
| `arg3` | Quantization mode: SGILOGENCODE_NODITHER or a dithering mode. The method returns a packed chromaticity index. |

- [`image\tiff\uv_encode`](../../docs/core_catalog/bindings/image.lm2#L80861)

  **Call shape [`uv_encode`](../../docs/core_catalog/bindings/image.lm2#L80861):**

  ```lm2
  image\tiff\libtiff\uv_encode(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_luv.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-962)

  Source: [tiffio.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L631) · [tif_luv.c:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L962)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_1d060f56690b4b9b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="purpose-directories"></a>
## Directories, tags and metadata

A TIFF directory holds one image’s tags and references to its data. Switching directories selects another image; tag operations read and change dimensions, format and additional properties.

<a id="family-directories-tags"></a>
### Reading and changing tags

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `TIFFField*`: `arg1` | One TIFF field description; TIFFFieldWithName/WithTag instead takes an open TIFF file. |
| `TIFFFieldWithName`: `arg2`; `TIFFFieldWithTag`: `arg2` | Requested tag name or numeric code. |
| `TIFFFindField`: `arg1`, `arg2`, `arg3` | TIFF file, tag code and data type. |
| `tif`, `tag`; `TIFFSetField`/`TIFFUnsetField`/`TIFFVSetField`: `arg1`, `arg2` | TIFF file and code of the tag to read, write or remove. |
| `varargs`, `ap`; `TIFFVSetField`: `arg3` | Additional tag values or argument list. Get takes output addresses; Set takes values. The tag determines count and types. |
| `TIFFMergeFieldInfo`: `arg1`, `arg2`, `arg3` | TIFF file, custom-tag description array and description count. |
| `TIFFSetTagExtender`: `arg1` | Callback adding tag definitions when TIFF is opened. |
| `TIFFAccessTagMethods`/`TIFFGetTagList*`: `arg1`; `tag_index` | TIFF file; tag_index selects an entry in the extra-tag list. |
| `opts`, `warn_about_unknown_tags` | Open options and whether unknown tags generate warnings. |

- [`image\tiff\TIFFAccessTagMethods`](../../docs/core_catalog/bindings/image.lm2#L82320)

  * This provides read/write access to the TIFFTagMethods within the TIFF * structure to application code without giving access to the private * TIFF structure.

  **Call shape [`TIFFAccessTagMethods`](../../docs/core_catalog/bindings/image.lm2#L82320):**

  ```lm2
  image\tiff\libtiff\TIFFAccessTagMethods(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_extension.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-58)

  Source: [tif_extension.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L53) · [tiffio.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_dca1c65fad6c17d4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldDataType`](../../docs/core_catalog/bindings/image.lm2#L82552)

  **Call shape [`TIFFFieldDataType`](../../docs/core_catalog/bindings/image.lm2#L82552):**

  ```lm2
  image\tiff\libtiff\TIFFFieldDataType(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirinfo.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-959)

  Source: [tiffio.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L357) · [tif_dirinfo.c:959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L959)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5b670b232d17c9f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldIsAnonymous`](../../docs/core_catalog/bindings/image.lm2#L82570)

  **Call shape [`TIFFFieldIsAnonymous`](../../docs/core_catalog/bindings/image.lm2#L82570):**

  ```lm2
  image\tiff\libtiff\TIFFFieldIsAnonymous(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirinfo.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-967)

  Source: [tiffio.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L367) · [tif_dirinfo.c:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L967)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_23a61b4e5c0db6ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldName`](../../docs/core_catalog/bindings/image.lm2#L82561)

  **Call shape [`TIFFFieldName`](../../docs/core_catalog/bindings/image.lm2#L82561):**

  ```lm2
  image\tiff\libtiff\TIFFFieldName(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirinfo.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-957)

  Source: [tiffio.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L356) · [tif_dirinfo.c:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L957)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_913e1579e5066dd2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldPassCount`](../../docs/core_catalog/bindings/image.lm2#L82575)

  **Call shape [`TIFFFieldPassCount`](../../docs/core_catalog/bindings/image.lm2#L82575):**

  ```lm2
  image\tiff\libtiff\TIFFFieldPassCount(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirinfo.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-961)

  Source: [tiffio.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L358) · [tif_dirinfo.c:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L961)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8489bb758c25b9d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldSetGetCountSize`](../../docs/core_catalog/bindings/image.lm2#L82587)

  Return size of count parameter of TIFFSetField() and TIFFGetField() and also if it is required: 0=none, 2=uint16_t, 4=uint32_t

  **Call shape [`TIFFFieldSetGetCountSize`](../../docs/core_catalog/bindings/image.lm2#L82587):**

  ```lm2
  image\tiff\libtiff\TIFFFieldSetGetCountSize(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirinfo.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-815)

  Source: [tif_dirinfo.c:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L811) · [tiffio.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5230f1cf4da420d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldSetGetSize`](../../docs/core_catalog/bindings/image.lm2#L82595)

  Return internal storage size of TIFFSetGetFieldType in bytes. TIFFSetField() and TIFFGetField() have to provide the parameter accordingly. Replaces internal functions _TIFFDataSize() and _TIFFSetGetFieldSize() with now extern available function TIFFFieldSetGetSize().

  **Call shape [`TIFFFieldSetGetSize`](../../docs/core_catalog/bindings/image.lm2#L82595):**

  ```lm2
  image\tiff\libtiff\TIFFFieldSetGetSize(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirinfo.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-731)

  Source: [tif_dirinfo.c:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L725) · [tiffio.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e14f409ed493cebb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldTag`](../../docs/core_catalog/bindings/image.lm2#L82609)

  **Call shape [`TIFFFieldTag`](../../docs/core_catalog/bindings/image.lm2#L82609):**

  ```lm2
  image\tiff\libtiff\TIFFFieldTag(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirinfo.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-955)

  Source: [tiffio.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L355) · [tif_dirinfo.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L955)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_a32cf226c4f86d2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldWithName`](../../docs/core_catalog/bindings/image.lm2#L81161)

  **Call shape [`TIFFFieldWithName`](../../docs/core_catalog/bindings/image.lm2#L81161):**

  ```lm2
  image\tiff\libtiff\TIFFFieldWithName(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirinfo.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-944)

  Source: [tiffio.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L353) · [tif_dirinfo.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L944)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2fc87dccb6479729).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldWithTag`](../../docs/core_catalog/bindings/image.lm2#L81460)

  **Call shape [`TIFFFieldWithTag`](../../docs/core_catalog/bindings/image.lm2#L81460):**

  ```lm2
  image\tiff\libtiff\TIFFFieldWithTag(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirinfo.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-933)

  Source: [tiffio.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L352) · [tif_dirinfo.c:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L933)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_1945b6f1842bfd18).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFindField`](../../docs/core_catalog/bindings/image.lm2#L81565)

  **Call shape [`TIFFFindField`](../../docs/core_catalog/bindings/image.lm2#L81565):**

  ```lm2
  image\tiff\libtiff\TIFFFindField(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirinfo.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-881)

  Source: [tiffio.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L351) · [tif_dirinfo.c:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L881)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_bf185ab1a2612a30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetField`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2b008a5394fb44b1)

  **Call form `TIFFGetField`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_dir.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1607)

  Source: [tiffio.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2b008a5394fb44b1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetFieldDefaulted`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b4fcd502ccb905ce)

  **Call form `TIFFGetFieldDefaulted`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_aux.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=en#line-477)

  Source: [tiffio.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b4fcd502ccb905ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetTagListCount`](../../docs/core_catalog/bindings/image.lm2#L82247)

  * Stuff, related to tag handling and creating custom tags.

  **Call shape [`TIFFGetTagListCount`](../../docs/core_catalog/bindings/image.lm2#L82247):**

  ```lm2
  image\tiff\libtiff\TIFFGetTagListCount(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_extension.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-34)

  Source: [tif_extension.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L25) · [tiffio.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_1b9d32b0a518e2f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetTagListEntry`](../../docs/core_catalog/bindings/image.lm2#L81192)

  **Call shape [`TIFFGetTagListEntry`](../../docs/core_catalog/bindings/image.lm2#L81192):**

  ```lm2
  image\tiff\libtiff\TIFFGetTagListEntry(input_arg1 input_tag_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_extension.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-42)

  Source: [tiffio.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L339) · [tif_extension.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_6e8a6abc74f90ea2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFMergeFieldInfo`](../../docs/core_catalog/bindings/image.lm2#L81126)

  **Call shape [`TIFFMergeFieldInfo`](../../docs/core_catalog/bindings/image.lm2#L81126):**

  ```lm2
  image\tiff\libtiff\TIFFMergeFieldInfo(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirinfo.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-1244)

  Source: [tiffio.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L666) · [tif_dirinfo.c:1244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L1244)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ecc289faeb7dc23e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetWarnAboutUnknownTags`](../../docs/core_catalog/bindings/image.lm2#L81005)

  Whether a warning should be emitted when encountering a unknown tag. Default is FALSE since libtiff 4.7.1

  **Call shape [`TIFFOpenOptionsSetWarnAboutUnknownTags`](../../docs/core_catalog/bindings/image.lm2#L81005):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetWarnAboutUnknownTags(input_opts input_warn_about_unknown_tags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-115)

  Source: [tif_open.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L112) · [tiffio.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_a6bef27d58dc8fcf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetField`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ab3690704a5f8f8a)

  **Call form `TIFFSetField`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_dir.c:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1167)

  Source: [tiffio.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L453) · [tif_dir.c:1167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1167)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ab3690704a5f8f8a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetTagExtender`](../../docs/core_catalog/bindings/image.lm2#L80561)

  **Call shape [`TIFFSetTagExtender`](../../docs/core_catalog/bindings/image.lm2#L80561):**

  ```lm2
  image\tiff\libtiff\TIFFSetTagExtender(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:1716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1716)

  Source: [tiffio.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L556) · [tif_dir.c:1716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1716)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0e36a2e402132539).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFUnsetField`](../../docs/core_catalog/bindings/image.lm2#L81449)

  Clear the contents of the field in the internal structure.

  **Call shape [`TIFFUnsetField`](../../docs/core_catalog/bindings/image.lm2#L81449):**

  ```lm2
  image\tiff\libtiff\TIFFUnsetField(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1181)

  Source: [tif_dir.c:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1178) · [tiffio.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_80116722000e87e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVGetField`](../../docs/core_catalog/bindings/image.lm2#L81906)

  Like TIFFGetField, but taking a varargs parameter list. This routine is useful for building higher-level interfaces on top of the library.

  **Call shape [`TIFFVGetField`](../../docs/core_catalog/bindings/image.lm2#L81906):**

  ```lm2
  image\tiff\libtiff\TIFFVGetField(input_tif input_tag input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1624)

  Source: [tif_dir.c:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1618) · [tiffio.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_6e9f2e354f94add4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVGetFieldDefaulted`](../../docs/core_catalog/bindings/image.lm2#L81914)

  Like TIFFGetField, but return any default value if the tag is not present in the directory.

  **Call shape [`TIFFVGetFieldDefaulted`](../../docs/core_catalog/bindings/image.lm2#L81914):**

  ```lm2
  image\tiff\libtiff\TIFFVGetFieldDefaulted(input_tif input_tag input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_aux.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=en#line-308)

  Source: [tif_aux.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_aux.c#L300) · [tiffio.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L391)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c10f304ef092d5dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVSetField`](../../docs/core_catalog/bindings/image.lm2#L81891)

  Like TIFFSetField, but taking a varargs parameter list. This routine is useful for building higher-level interfaces on top of the library.

  **Call shape [`TIFFVSetField`](../../docs/core_catalog/bindings/image.lm2#L81891):**

  ```lm2
  image\tiff\libtiff\TIFFVSetField(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1226)

  Source: [tif_dir.c:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1220) · [tiffio.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L454)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e0de4c18a277a747).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldReadCount`](../../docs/core_catalog/bindings/image.lm2#L82580)

  **Call shape [`TIFFFieldReadCount`](../../docs/core_catalog/bindings/image.lm2#L82580):**

  ```lm2
  image\tiff\libtiff\TIFFFieldReadCount(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirinfo.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-963)

  Source: [tiffio.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L359) · [tif_dirinfo.c:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L963)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0c2100868675643c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldWriteCount`](../../docs/core_catalog/bindings/image.lm2#L82600)

  **Call shape [`TIFFFieldWriteCount`](../../docs/core_catalog/bindings/image.lm2#L82600):**

  ```lm2
  image\tiff\libtiff\TIFFFieldWriteCount(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirinfo.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-965)

  Source: [tiffio.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L360) · [tif_dirinfo.c:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L965)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_08a1474bca012659).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-directories-directories"></a>
### Directory navigation and layout

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `TIFFSetDirectory`/`TIFFUnlinkDirectory`: `arg2` | Directory number to select/unlink. |
| `TIFFSetSubDirectory`: `arg2` | Byte offset of the directory to select. |
| `TIFFCreateCustomDirectory`: `arg2` | Tag description for a new custom directory. |
| `TIFFPrintDirectory`: `arg2`, `arg3` | Output stream and flags selecting information to print. |
| `strile`, `pbErr` | Strip/tile index for an offset query and output error flag. |

- [`image\tiff\TIFFCheckpointDirectory`](../../docs/core_catalog/bindings/image.lm2#L82195)

  Similar to TIFFWriteDirectory(), writes the directory out but leaves all data structures in memory so that it can be written again. This will make a partially written TIFF file readable before it is successfully completed/closed.

  **Call shape [`TIFFCheckpointDirectory`](../../docs/core_catalog/bindings/image.lm2#L82195):**

  ```lm2
  image\tiff\libtiff\TIFFCheckpointDirectory(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirwrite.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-292)

  Source: [tif_dirwrite.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L286) · [tiffio.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L458)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5ee4b887845d9bf6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCreateCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L81328)

  **Call shape [`TIFFCreateCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L81328):**

  ```lm2
  image\tiff\libtiff\TIFFCreateCustomDirectory(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:1742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1742)

  Source: [tiffio.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L446) · [tif_dir.c:1742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1742)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_6bf1c0aec1268038).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCreateDirectory`](../../docs/core_catalog/bindings/image.lm2#L82201)

  Setup for a new directory. Should we automatically call TIFFWriteDirectory() if the current one is dirty?

  **Call shape [`TIFFCreateDirectory`](../../docs/core_catalog/bindings/image.lm2#L82201):**

  ```lm2
  image\tiff\libtiff\TIFFCreateDirectory(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:1730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1730)

  Source: [tif_dir.c:1723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1723) · [tiffio.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L445)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_23b071c619d9eab0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCreateEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L82206)

  **Call shape [`TIFFCreateEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L82206):**

  ```lm2
  image\tiff\libtiff\TIFFCreateEXIFDirectory(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1767)

  Source: [tiffio.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L447) · [tif_dir.c:1767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1767)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5a11271476b2fbd4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCreateGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L82212)

  Creates the EXIF GPS custom directory

  **Call shape [`TIFFCreateGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L82212):**

  ```lm2
  image\tiff\libtiff\TIFFCreateGPSDirectory(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1777)

  Source: [tif_dir.c:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1774) · [tiffio.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L448)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_38b3ee78405a08cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentDirOffset`](../../docs/core_catalog/bindings/image.lm2#L82384)

  Return file offset of the current directory.

  **Call shape [`TIFFCurrentDirOffset`](../../docs/core_catalog/bindings/image.lm2#L82384):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentDirOffset(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2260)

  Source: [tif_dir.c:2257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2257) · [tiffio.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_20a04f8ee4e0230f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentDirectory`](../../docs/core_catalog/bindings/image.lm2#L82330)

  Return index of the current directory.

  **Call shape [`TIFFCurrentDirectory`](../../docs/core_catalog/bindings/image.lm2#L82330):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentDirectory(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-876)

  Source: [tif_open.c:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L873) · [tiffio.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L435)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_868688993e9bc2fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFreeDirectory`](../../docs/core_catalog/bindings/image.lm2#L82393)

  Release storage associated with a directory.

  **Call shape [`TIFFFreeDirectory`](../../docs/core_catalog/bindings/image.lm2#L82393):**

  ```lm2
  image\tiff\libtiff\TIFFFreeDirectory(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1659)

  Source: [tif_dir.c:1656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1656) · [tiffio.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8689ece2a64e6379).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetStrileOffset`](../../docs/core_catalog/bindings/image.lm2#L81528)

  Return the value of the TileOffsets/StripOffsets array for the specified tile/strile

  **Call shape [`TIFFGetStrileOffset`](../../docs/core_catalog/bindings/image.lm2#L81528):**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileOffset(input_tif input_strile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirread.c:8507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8507)

  Source: [tif_dirread.c:8505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8505) · [tiffio.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_7875a8ce1a075a56).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetStrileOffsetWithErr`](../../docs/core_catalog/bindings/image.lm2#L81715)

  Return the value of the TileOffsets/StripOffsets array for the specified tile/strile

  **Call shape [`TIFFGetStrileOffsetWithErr`](../../docs/core_catalog/bindings/image.lm2#L81715):**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileOffsetWithErr(input_tif input_strile input_pbErr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirread.c:8514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8514)

  Source: [tif_dirread.c:8512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8512) · [tiffio.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L607)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b4d8378c3f655c3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFLastDirectory`](../../docs/core_catalog/bindings/image.lm2#L82289)

  Return an indication of whether or not we are at the last directory in the file.

  **Call shape [`TIFFLastDirectory`](../../docs/core_catalog/bindings/image.lm2#L82289):**

  ```lm2
  image\tiff\libtiff\TIFFLastDirectory(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2266)

  Source: [tif_dir.c:2262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2262) · [tiffio.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_86ece1600e0f5b9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFPrintDirectory`](../../docs/core_catalog/bindings/image.lm2#L81222)

  Print the contents of the current directory to the specified stdio file stream.

  **Call shape [`TIFFPrintDirectory`](../../docs/core_catalog/bindings/image.lm2#L81222):**

  ```lm2
  image\tiff\libtiff\TIFFPrintDirectory(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_print.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_print.c&lang=en#line-248)

  Source: [tif_print.c:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_print.c#L244) · [tiffio.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f9e78e8d853eec90).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetDirectory`](../../docs/core_catalog/bindings/image.lm2#L81368)

  Set the n-th directory as the current directory. NB: Directories are numbered starting at 0.

  **Call shape [`TIFFSetDirectory`](../../docs/core_catalog/bindings/image.lm2#L81368):**

  ```lm2
  image\tiff\libtiff\TIFFSetDirectory(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2094)

  Source: [tif_dir.c:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2090) · [tiffio.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L450)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ab883e94cc4792b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetSubDirectory`](../../docs/core_catalog/bindings/image.lm2#L81928)

  Set the current directory to be the directory located at the specified file offset. This interface is used mainly to access directories linked with the SubIFD tag (e.g. thumbnail images).

  **Call shape [`TIFFSetSubDirectory`](../../docs/core_catalog/bindings/image.lm2#L81928):**

  ```lm2
  image\tiff\libtiff\TIFFSetSubDirectory(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:2190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2190)

  Source: [tif_dir.c:2184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2184) · [tiffio.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L451)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f7611985755f4d20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFUnlinkDirectory`](../../docs/core_catalog/bindings/image.lm2#L81376)

  Unlink the specified directory from the directory chain. Note: First directory starts with number dirn=1. This is different to TIFFSetDirectory() where the first directory starts with zero.

  **Call shape [`TIFFUnlinkDirectory`](../../docs/core_catalog/bindings/image.lm2#L81376):**

  ```lm2
  image\tiff\libtiff\TIFFUnlinkDirectory(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2274)

  Source: [tif_dir.c:2268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2268) · [tiffio.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8eda840c1ac7f599).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-directories-striles"></a>
### Strip and tile tables

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `strile`, `pbErr` | Strip/tile index and output error flag when reading its size. Defer/Force controls when this TIFF’s tables are written. |

- [`image\tiff\TIFFDeferStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L82221)

  This is an advanced writing function that must be used in a particular sequence, and generally together with TIFFForceStrileArrayWriting(), to make its intended effect. Its aim is to modify the location where the [Strip/Tile][Offsets/ByteCounts] arrays are located in the file. More precisely, when TIFFWriteCheck() will be called, the tag entries for those arrays will be written with type = count = offset = 0 as a temporary value.

  **Call shape [`TIFFDeferStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L82221):**

  ```lm2
  image\tiff\libtiff\TIFFDeferStrileArrayWriting(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirwrite.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-268)

  Source: [tif_dirwrite.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L243) · [tiffio.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_3f451298305ee3fb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFForceStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L82235)

  This is an advanced writing function that must be used in a particular sequence, and together with TIFFDeferStrileArrayWriting(), to make its intended effect. Its aim is to force the writing of the [Strip/Tile][Offsets/ByteCounts] arrays at the end of the file, when they have not yet been rewritten.

  **Call shape [`TIFFForceStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L82235):**

  ```lm2
  image\tiff\libtiff\TIFFForceStrileArrayWriting(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_flush.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-76)

  Source: [tif_flush.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L57) · [tiffio.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b15fa1d0e83e876a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetStrileByteCount`](../../docs/core_catalog/bindings/image.lm2#L81521)

  Return the value of the TileByteCounts/StripByteCounts array for the specified tile/strile

  **Call shape [`TIFFGetStrileByteCount`](../../docs/core_catalog/bindings/image.lm2#L81521):**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileByteCount(input_tif input_strile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirread.c:8524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8524)

  Source: [tif_dirread.c:8522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8522) · [tiffio.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_415a7315472816f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetStrileByteCountWithErr`](../../docs/core_catalog/bindings/image.lm2#L81707)

  Return the value of the TileByteCounts/StripByteCounts array for the specified tile/strile

  **Call shape [`TIFFGetStrileByteCountWithErr`](../../docs/core_catalog/bindings/image.lm2#L81707):**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileByteCountWithErr(input_tif input_strile input_pbErr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirread.c:8531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8531)

  Source: [tif_dirread.c:8529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8529) · [tiffio.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L609)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b4f686f54d79ca21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="purpose-tiles"></a>
## Tiles, strips and sizes

A strip covers successive rows; a tile covers a rectangular region. Derive buffer sizes and part indices from the current image tags; size functions suffixed 64 return a 64-bit quantity.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `x`, `y`, `z`, `s` | Tile coordinates and sample-plane index. |
| `TIFFComputeStrip`: `arg2`, `arg3` | Row and sample-plane index used to calculate a strip index. |
| `TIFFDefaultTileSize`: `arg2`, `arg3` | Mutable tile width and height: the method adjusts proposed dimensions to suitable values. |
| `request`, `nrows`, `strip` | Requested rows per strip, row count for a size calculation, or an existing strip index. Size methods return the required byte count. |

- [`image\tiff\TIFFCheckTile`](../../docs/core_catalog/bindings/image.lm2#L81857)

  Check an (x,y,z,s) coordinate against the image bounds.

  **Call shape [`TIFFCheckTile`](../../docs/core_catalog/bindings/image.lm2#L81857):**

  ```lm2
  image\tiff\libtiff\TIFFCheckTile(input_tif input_x input_y input_z input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_tile.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-109)

  Source: [tif_tile.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L105) · [tiffio.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L559)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_d7d9a70488e0fc69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFComputeStrip`](../../docs/core_catalog/bindings/image.lm2#L81763)

  Compute which strip a (row,sample) value is in.

  **Call shape [`TIFFComputeStrip`](../../docs/core_catalog/bindings/image.lm2#L81763):**

  ```lm2
  image\tiff\libtiff\TIFFComputeStrip(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_strip.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-35)

  Source: [tif_strip.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L32) · [tiffio.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_843d1824801f5d1f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFComputeTile`](../../docs/core_catalog/bindings/image.lm2#L81875)

  Compute which tile an (x,y,z,s) value is in.

  **Call shape [`TIFFComputeTile`](../../docs/core_catalog/bindings/image.lm2#L81875):**

  ```lm2
  image\tiff\libtiff\TIFFComputeTile(input_tif input_x input_y input_z input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_tile.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-35)

  Source: [tif_tile.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L32) · [tiffio.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L557)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e7ff8f0f575ff3c8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentRow`](../../docs/core_catalog/bindings/image.lm2#L82356)

  Return current row being read/written.

  **Call shape [`TIFFCurrentRow`](../../docs/core_catalog/bindings/image.lm2#L82356):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentRow(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-871)

  Source: [tif_open.c:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L868) · [tiffio.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L434)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_7887e78c9af88c88).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentStrip`](../../docs/core_catalog/bindings/image.lm2#L82362)

  Return current strip.

  **Call shape [`TIFFCurrentStrip`](../../docs/core_catalog/bindings/image.lm2#L82362):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentStrip(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-881)

  Source: [tif_open.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L878) · [tiffio.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_30d158839436359e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentTile`](../../docs/core_catalog/bindings/image.lm2#L82455)

  Return current tile.

  **Call shape [`TIFFCurrentTile`](../../docs/core_catalog/bindings/image.lm2#L82455):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentTile(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-886)

  Source: [tif_open.c:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L883) · [tiffio.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L439)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_271b4d4a42e5ff5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFDefaultStripSize`](../../docs/core_catalog/bindings/image.lm2#L81509)

  Compute a default strip size based on the image characteristics and a requested value. If the request is <1 then we choose a strip size according to certain heuristics.

  **Call shape [`TIFFDefaultStripSize`](../../docs/core_catalog/bindings/image.lm2#L81509):**

  ```lm2
  image\tiff\libtiff\TIFFDefaultStripSize(input_tif input_request)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_strip.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-252)

  Source: [tif_strip.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L246) · [tiffio.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_7f9680242e78a362).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFDefaultTileSize`](../../docs/core_catalog/bindings/image.lm2#L81343)

  Compute a default tile size based on the image characteristics and a requested value. If a request is <1 then we choose a size according to certain heuristics.

  **Call shape [`TIFFDefaultTileSize`](../../docs/core_catalog/bindings/image.lm2#L81343):**

  ```lm2
  image\tiff\libtiff\TIFFDefaultTileSize(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_tile.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-260)

  Source: [tif_tile.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L254) · [tiffio.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L414)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b1cf2f88c39b7d4e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetSizeProc`](../../docs/core_catalog/bindings/image.lm2#L82163)

  Return pointer to file size requesting method.

  **Call shape [`TIFFGetSizeProc`](../../docs/core_catalog/bindings/image.lm2#L82163):**

  ```lm2
  image\tiff\libtiff\TIFFGetSizeProc(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-939)

  Source: [tif_open.c:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L936) · [tiffio.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_792bd1bd025a65c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFNumberOfDirectories`](../../docs/core_catalog/bindings/image.lm2#L82336)

  Count the number of directories in a file.

  **Call shape [`TIFFNumberOfDirectories`](../../docs/core_catalog/bindings/image.lm2#L82336):**

  ```lm2
  image\tiff\libtiff\TIFFNumberOfDirectories(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dir.c:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2069)

  Source: [tif_dir.c:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2066) · [tiffio.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L436)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c3255f8fc70ac1b8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFNumberOfStrips`](../../docs/core_catalog/bindings/image.lm2#L82368)

  Compute how many strips are in an image.

  **Call shape [`TIFFNumberOfStrips`](../../docs/core_catalog/bindings/image.lm2#L82368):**

  ```lm2
  image\tiff\libtiff\TIFFNumberOfStrips(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_strip.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-76)

  Source: [tif_strip.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L73) · [tiffio.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L567)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_d4b9df1ecb67ba36).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFNumberOfTiles`](../../docs/core_catalog/bindings/image.lm2#L82374)

  Compute how many tiles are in an image.

  **Call shape [`TIFFNumberOfTiles`](../../docs/core_catalog/bindings/image.lm2#L82374):**

  ```lm2
  image\tiff\libtiff\TIFFNumberOfTiles(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_tile.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-146)

  Source: [tif_tile.c:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L143) · [tiffio.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L561)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_fe0f060a176adfa4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRawStripSize`](../../docs/core_catalog/bindings/image.lm2#L81539)

  **Call shape [`TIFFRawStripSize`](../../docs/core_catalog/bindings/image.lm2#L81539):**

  ```lm2
  image\tiff\libtiff\TIFFRawStripSize(input_tif input_strip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_strip.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-202)

  Source: [tiffio.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L404)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_3eac30a68537a58c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRawStripSize64`](../../docs/core_catalog/bindings/image.lm2#L81551)

  Compute the # bytes in a raw strip.

  **Call shape [`TIFFRawStripSize64`](../../docs/core_catalog/bindings/image.lm2#L81551):**

  ```lm2
  image\tiff\libtiff\TIFFRawStripSize64(input_tif input_strip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_strip.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-187)

  Source: [tif_strip.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L184) · [tiffio.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_953253e1220d3ca5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L82430)

  **Call shape [`TIFFScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L82430):**

  ```lm2
  image\tiff\libtiff\TIFFScanlineSize(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_strip.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-377)

  Source: [tiffio.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_041f379714864404).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L82480)

  Return the number of bytes to read/write in a call to one of the scanline-oriented i/o routines. Note that this number may be 1/samples-per-pixel if data is stored as separate planes. The ScanlineSize in case of YCbCrSubsampling is defined as the strip size divided by the strip height, i.e. the size of a pack of vertical subsampling lines divided by vertical subsampling. It should thus make sense when multiplied by a multiple of vertical subsampling.

  **Call shape [`TIFFScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L82480):**

  ```lm2
  image\tiff\libtiff\TIFFScanlineSize64(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_strip.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-291)

  Source: [tif_strip.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L281) · [tiffio.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_1a6ec3c9113a2c9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetupStrips`](../../docs/core_catalog/bindings/image.lm2#L82302)

  **Call shape [`TIFFSetupStrips`](../../docs/core_catalog/bindings/image.lm2#L82302):**

  ```lm2
  image\tiff\libtiff\TIFFSetupStrips(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_write.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-587)

  Source: [tiffio.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L442)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0a27f26c3b2c3576).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFStripSize`](../../docs/core_catalog/bindings/image.lm2#L82435)

  **Call shape [`TIFFStripSize`](../../docs/core_catalog/bindings/image.lm2#L82435):**

  ```lm2
  image\tiff\libtiff\TIFFStripSize(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_strip.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-238)

  Source: [tiffio.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_41e4d8a19c0c0dc0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFStripSize64`](../../docs/core_catalog/bindings/image.lm2#L82486)

  Compute the # bytes in a (row-aligned) strip.

  **Call shape [`TIFFStripSize64`](../../docs/core_catalog/bindings/image.lm2#L82486):**

  ```lm2
  image\tiff\libtiff\TIFFStripSize64(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_strip.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-230)

  Source: [tif_strip.c:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L222) · [tiffio.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_aae128034e23d557).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFTileRowSize`](../../docs/core_catalog/bindings/image.lm2#L82440)

  **Call shape [`TIFFTileRowSize`](../../docs/core_catalog/bindings/image.lm2#L82440):**

  ```lm2
  image\tiff\libtiff\TIFFTileRowSize(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_tile.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-215)

  Source: [tiffio.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8b7337419c298b30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFTileRowSize64`](../../docs/core_catalog/bindings/image.lm2#L82492)

  Compute the # bytes in each row of a tile.

  **Call shape [`TIFFTileRowSize64`](../../docs/core_catalog/bindings/image.lm2#L82492):**

  ```lm2
  image\tiff\libtiff\TIFFTileRowSize64(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_tile.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-178)

  Source: [tif_tile.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L175) · [tiffio.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8196b5263367e9b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFTileSize`](../../docs/core_catalog/bindings/image.lm2#L82445)

  **Call shape [`TIFFTileSize`](../../docs/core_catalog/bindings/image.lm2#L82445):**

  ```lm2
  image\tiff\libtiff\TIFFTileSize(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_tile.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-246)

  Source: [tiffio.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f3d03e38144f0933).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFTileSize64`](../../docs/core_catalog/bindings/image.lm2#L82498)

  Compute the # bytes in a row-aligned tile.

  **Call shape [`TIFFTileSize64`](../../docs/core_catalog/bindings/image.lm2#L82498):**

  ```lm2
  image\tiff\libtiff\TIFFTileSize64(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_tile.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-242)

  Source: [tif_tile.c:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L239) · [tiffio.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_1f5dab2d7c1602eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVStripSize`](../../docs/core_catalog/bindings/image.lm2#L81471)

  **Call shape [`TIFFVStripSize`](../../docs/core_catalog/bindings/image.lm2#L81471):**

  ```lm2
  image\tiff\libtiff\TIFFVStripSize(input_tif input_nrows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_strip.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-176)

  Source: [tiffio.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_58e8ca0381008125).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVStripSize64`](../../docs/core_catalog/bindings/image.lm2#L81489)

  Compute the # bytes in a variable height, row-aligned strip.

  **Call shape [`TIFFVStripSize64`](../../docs/core_catalog/bindings/image.lm2#L81489):**

  ```lm2
  image\tiff\libtiff\TIFFVStripSize64(input_tif input_nrows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_strip.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-171)

  Source: [tif_strip.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L168) · [tiffio.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ca5bede6ba017b51).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVTileSize`](../../docs/core_catalog/bindings/image.lm2#L81477)

  **Call shape [`TIFFVTileSize`](../../docs/core_catalog/bindings/image.lm2#L81477):**

  ```lm2
  image\tiff\libtiff\TIFFVTileSize(input_tif input_nrows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_tile.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-231)

  Source: [tiffio.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c80a3d2af5e14b65).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVTileSize64`](../../docs/core_catalog/bindings/image.lm2#L81496)

  Compute the # bytes in a variable length, row-aligned tile.

  **Call shape [`TIFFVTileSize64`](../../docs/core_catalog/bindings/image.lm2#L81496):**

  ```lm2
  image\tiff\libtiff\TIFFVTileSize64(input_tif input_nrows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_tile.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-226)

  Source: [tif_tile.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L223) · [tiffio.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c8578504c8149dad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="purpose-colors"></a>
## Colors and conversions

Color helpers convert TIFF samples among RGB, YCbCr, CIELab and LogL/LogLuv representations. Conversion settings must match the tags and source sample type.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `TIFFCIELabToRGBInit`: `arg1`, `arg2`, `arg3` | CIELab context to initialize, display description and reference-white XYZ. |
| `TIFFCIELabToXYZ`: `arg1`…`arg7` | Context; input L, a, b; output X, Y, Z. |
| `TIFFXYZToRGB`: `arg1`…`arg7` | Context; input X, Y, Z; output r, g, b. |
| `TIFFYCbCrToRGBInit`: `arg1`, `arg2`, `arg3` | YCbCr context, luma coefficients and reference black/white levels. |
| `TIFFYCbCrtoRGB`: `arg1`…`arg7` | Context; input Y, Cb, Cr; output r, g, b. |
| `XYZtoRGB24`: `arg1`, `arg2` | Input XYZ array and three-byte RGB output. |
| `TIFFRGBAImageBegin`: `arg1`…`arg4`; `TIFFRGBAImageOK`: `arg1`, `arg2` | Begin takes an RGBA context, TIFF file, stop-on-error flag and 1024-byte message buffer. OK takes a TIFF file and the same kind of message buffer. |
| `TIFFRGBAImageGet`: `arg1`…`arg4`; `TIFFRGBAImageEnd`: `arg1` | Get takes the context, output pixel array, width and height. End releases the context. |
| `cp`, `dp`, `fp`, `lp`, `wp`, `tp`, `n`; `TIFFSwab*`: `arg1` | Mutable storage and element count: ReverseBits reverses each byte’s bits; Swab reverses bytes within elements, including three-byte elements for Triples. A scalar Swab takes one value’s address. |
| `LogL10fromY`/`LogL16fromY`: `arg1`, `arg2`; `LogL*toY`: `arg1` | FromY takes luminance Y and quantization/dithering mode; ToY takes a packed LogL value and returns luminance. |
| `LogLuv*fromXYZ`: `arg1`, `arg2`; `LogLuv*toXYZ`: `arg1`, `arg2` | FromXYZ takes an XYZ array and quantization/dithering mode and returns packed color. ToXYZ takes packed color and writes an XYZ output array. |

- [`image\tiff\TIFFCIELabToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L80946)

  Allocate conversion state structures and make look_up tables for the Yr,Yb,Yg <=> r,g,b conversions.

  **Call shape [`TIFFCIELabToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L80946):**

  ```lm2
  image\tiff\libtiff\TIFFCIELabToRGBInit(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_color.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-135)

  Source: [tif_color.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L131) · [tiffio.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L637)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2a83eef3b8fde6e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCIELabToXYZ`](../../docs/core_catalog/bindings/image.lm2#L80968)

  Convert color value from the CIE L*a*b* 1976 space to CIE XYZ.

  **Call shape [`TIFFCIELabToXYZ`](../../docs/core_catalog/bindings/image.lm2#L80968):**

  ```lm2
  image\tiff\libtiff\TIFFCIELabToXYZ(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_color.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-43)

  Source: [tif_color.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L40) · [tiffio.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L639)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_600338a7ca3e5721).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRGBAImageBegin`](../../docs/core_catalog/bindings/image.lm2#L81048)

  **Call shape [`TIFFRGBAImageBegin`](../../docs/core_catalog/bindings/image.lm2#L81048):**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageBegin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_getimage.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-311)

  Source: [tiffio.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L491) · [tif_getimage.c:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_42836e305fd73d7b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRGBAImageEnd`](../../docs/core_catalog/bindings/image.lm2#L82542)

  **Call shape [`TIFFRGBAImageEnd`](../../docs/core_catalog/bindings/image.lm2#L82542):**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageEnd(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_getimage.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-254)

  Source: [tiffio.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L494) · [tif_getimage.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2372a73a4af01b09).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRGBAImageGet`](../../docs/core_catalog/bindings/image.lm2#L81064)

  **Call shape [`TIFFRGBAImageGet`](../../docs/core_catalog/bindings/image.lm2#L81064):**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageGet(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_getimage.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-590)

  Source: [tiffio.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L492) · [tif_getimage.c:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L590)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_327d51e00922fa33).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRGBAImageOK`](../../docs/core_catalog/bindings/image.lm2#L81112)

  **Call shape [`TIFFRGBAImageOK`](../../docs/core_catalog/bindings/image.lm2#L81112):**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageOK(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_getimage.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-84)

  Source: [tiffio.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L490) · [tif_getimage.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c3b86d9dcf1f64f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReverseBits`](../../docs/core_catalog/bindings/image.lm2#L82037)

  **Call shape [`TIFFReverseBits`](../../docs/core_catalog/bindings/image.lm2#L82037):**

  ```lm2
  image\tiff\libtiff\TIFFReverseBits(input_cp input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_swab.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-310)

  Source: [tiffio.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L602)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_141fc35b342c54e2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfDouble`](../../docs/core_catalog/bindings/image.lm2#L81953)

  **Call shape [`TIFFSwabArrayOfDouble`](../../docs/core_catalog/bindings/image.lm2#L81953):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfDouble(input_dp input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_swab.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-222)

  Source: [tiffio.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L601)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c75172a049f460f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfFloat`](../../docs/core_catalog/bindings/image.lm2#L81993)

  **Call shape [`TIFFSwabArrayOfFloat`](../../docs/core_catalog/bindings/image.lm2#L81993):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfFloat(input_fp input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_swab.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-180)

  Source: [tiffio.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L600)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_484c1f4b618834e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfLong`](../../docs/core_catalog/bindings/image.lm2#L82015)

  **Call shape [`TIFFSwabArrayOfLong`](../../docs/core_catalog/bindings/image.lm2#L82015):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfLong(input_lp input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_swab.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-117)

  Source: [tiffio.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L598)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e4ee8b9e92d256d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfLong8`](../../docs/core_catalog/bindings/image.lm2#L82026)

  **Call shape [`TIFFSwabArrayOfLong8`](../../docs/core_catalog/bindings/image.lm2#L82026):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfLong8(input_lp input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_swab.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-138)

  Source: [tiffio.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L599)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_516882ab55283a80).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfShort`](../../docs/core_catalog/bindings/image.lm2#L82004)

  **Call shape [`TIFFSwabArrayOfShort`](../../docs/core_catalog/bindings/image.lm2#L82004):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfShort(input_wp input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_swab.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-81)

  Source: [tiffio.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_9d52ebecbf3326b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfTriples`](../../docs/core_catalog/bindings/image.lm2#L82047)

  **Call shape [`TIFFSwabArrayOfTriples`](../../docs/core_catalog/bindings/image.lm2#L82047):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfTriples(input_tp input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_swab.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-99)

  Source: [tiffio.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L597) · [tif_swab.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_227d656ebd7432f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabDouble`](../../docs/core_catalog/bindings/image.lm2#L82618)

  **Call shape [`TIFFSwabDouble`](../../docs/core_catalog/bindings/image.lm2#L82618):**

  ```lm2
  image\tiff\libtiff\TIFFSwabDouble(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_swab.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-201)

  Source: [tiffio.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L595) · [tif_swab.c:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_cf72dd17e4edf009).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabFloat`](../../docs/core_catalog/bindings/image.lm2#L82627)

  **Call shape [`TIFFSwabFloat`](../../docs/core_catalog/bindings/image.lm2#L82627):**

  ```lm2
  image\tiff\libtiff\TIFFSwabFloat(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_swab.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-165)

  Source: [tiffio.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L594) · [tif_swab.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e2b5499b719023a9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabLong`](../../docs/core_catalog/bindings/image.lm2#L82646)

  **Call shape [`TIFFSwabLong`](../../docs/core_catalog/bindings/image.lm2#L82646):**

  ```lm2
  image\tiff\libtiff\TIFFSwabLong(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_swab.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-45)

  Source: [tiffio.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L592) · [tif_swab.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0b8054fd0565a9de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabLong8`](../../docs/core_catalog/bindings/image.lm2#L82655)

  **Call shape [`TIFFSwabLong8`](../../docs/core_catalog/bindings/image.lm2#L82655):**

  ```lm2
  image\tiff\libtiff\TIFFSwabLong8(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_swab.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-60)

  Source: [tiffio.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L593) · [tif_swab.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_4173a3c9b4de31e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabShort`](../../docs/core_catalog/bindings/image.lm2#L82637)

  TIFF Library Bit & Byte Swapping Support.

  **Call shape [`TIFFSwabShort`](../../docs/core_catalog/bindings/image.lm2#L82637):**

  ```lm2
  image\tiff\libtiff\TIFFSwabShort(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_swab.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-33)

  Source: [tif_swab.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L25) · [tiffio.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L591)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_734fa8948d2118f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFXYZToRGB`](../../docs/core_catalog/bindings/image.lm2#L80931)

  Convert color value from the XYZ space to RGB.

  **Call shape [`TIFFXYZToRGB`](../../docs/core_catalog/bindings/image.lm2#L80931):**

  ```lm2
  image\tiff\libtiff\TIFFXYZToRGB(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_color.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-89)

  Source: [tif_color.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L86) · [tiffio.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L641)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b89f3b03741355b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFYCbCrToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L81079)

  Initialize the YCbCr->RGB conversion tables. The conversion is done according to the 6.0 spec:

  **Call shape [`TIFFYCbCrToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L81079):**

  ```lm2
  image\tiff\libtiff\TIFFYCbCrToRGBInit(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_color.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-251)

  Source: [tif_color.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L235) · [tiffio.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L644)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_64f7e6315e64ab2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFYCbCrtoRGB`](../../docs/core_catalog/bindings/image.lm2#L81100)

  **Call shape [`TIFFYCbCrtoRGB`](../../docs/core_catalog/bindings/image.lm2#L81100):**

  ```lm2
  image\tiff\libtiff\TIFFYCbCrtoRGB(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_color.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-199)

  Source: [tiffio.h:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L645) · [tif_color.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_03f7623eee27e85d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\XYZtoRGB24`](../../docs/core_catalog/bindings/image.lm2#L81982)

  **Call shape [`XYZtoRGB24`](../../docs/core_catalog/bindings/image.lm2#L81982):**

  ```lm2
  image\tiff\libtiff\XYZtoRGB24(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_luv.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-858)

  Source: [tiffio.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L618) · [tif_luv.c:858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L858)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_34f84cf4f4f0c972).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogL10fromY`](../../docs/core_catalog/bindings/image.lm2#L80873)

  **Call shape [`LogL10fromY`](../../docs/core_catalog/bindings/image.lm2#L80873):**

  ```lm2
  image\tiff\libtiff\LogL10fromY(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_luv.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-888)

  Source: [tiffio.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L630) · [tif_luv.c:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L888)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_eeec952f04222238).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogL10toY`](../../docs/core_catalog/bindings/image.lm2#L80743)

  **LMX example:**

  ```lm2
  image\tiff\libtiff\LogL10toY(0)
  ```

  Source-grounded example from the component help. Expected result: 0.0. Execution: NOT_RUN.

  **Call shape [`LogL10toY`](../../docs/core_catalog/bindings/image.lm2#L80743):**

  ```lm2
  image\tiff\libtiff\LogL10toY(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_luv.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-878)

  Source: [tiffio.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L617) · [tif_luv.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L878)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_a5bc24f63861b7ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogL16fromY`](../../docs/core_catalog/bindings/image.lm2#L80879)

  **Call shape [`LogL16fromY`](../../docs/core_catalog/bindings/image.lm2#L80879):**

  ```lm2
  image\tiff\libtiff\LogL16fromY(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_luv.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-810)

  Source: [tiffio.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L629) · [tif_luv.c:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L810)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_6a8196a96eae671d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogL16toY`](../../docs/core_catalog/bindings/image.lm2#L80748)

  **Call shape [`LogL16toY`](../../docs/core_catalog/bindings/image.lm2#L80748):**

  ```lm2
  image\tiff\libtiff\LogL16toY(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_luv.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-796)

  Source: [tiffio.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L616) · [tif_luv.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L796)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_4fca2cdd7ed0edba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogLuv24fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L81965)

  **Call shape [`LogLuv24fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L81965):**

  ```lm2
  image\tiff\libtiff\LogLuv24fromXYZ(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_luv.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1057)

  Source: [tiffio.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L632) · [tif_luv.c:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L1057)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5db8d9a7cc3299ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogLuv24toXYZ`](../../docs/core_catalog/bindings/image.lm2#L82072)

  **Call shape [`LogLuv24toXYZ`](../../docs/core_catalog/bindings/image.lm2#L82072):**

  ```lm2
  image\tiff\libtiff\LogLuv24toXYZ(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_luv.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1027)

  Source: [tiffio.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L620) · [tif_luv.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L1027)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_106d81dd4e0dadd6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogLuv32fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L81971)

  **Call shape [`LogLuv32fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L81971):**

  ```lm2
  image\tiff\libtiff\LogLuv32fromXYZ(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_luv.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1198)

  Source: [tiffio.h:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L633) · [tif_luv.c:1198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L1198)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f4445094569745d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogLuv32toXYZ`](../../docs/core_catalog/bindings/image.lm2#L82078)

  **Call shape [`LogLuv32toXYZ`](../../docs/core_catalog/bindings/image.lm2#L82078):**

  ```lm2
  image\tiff\libtiff\LogLuv32toXYZ(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_luv.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1173)

  Source: [tiffio.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L621) · [tif_luv.c:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L1173)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5694797d6f607801).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="example-capi_a5bc24f63861b7ce"></a>
### Example: `image\tiff\LogL10toY`

The reserved zero LogL10 sample converts to zero luminance.

```lm2
Examples:
    usage:
        int: arg1 0
        return: double
        run:
            return: image\tiff\LogL10toY(arg1)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_knowledge_extra_libtiff\Examples\usage\run()
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `arg1` | `0` — Encoded ten-bit luminance sample. |

Conditions of this example:

- Admit a build with the public LogLuv helper exported; a static internal-only configuration cannot satisfy this binding.

The check expects the native result: `0.0`.

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lm2#L59)

Test execution status: `NOT_RUN`.

<a id="purpose-resources"></a>
## Files, memory and diagnostics

Open a TIFF file by path or through supplied I/O methods. Its context holds processing and diagnostic settings; close it after all image operations are complete.

<a id="family-resources-open"></a>
### Opening, closing and configuring files

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `TIFFOpen*`: `arg1`, `arg2`; `TIFFFdOpen*`: `arg1`, `arg2`, `arg3` | Open takes a filename and mode such as r or w. FdOpen additionally takes an open file descriptor first. W variants use a wchar_t filename. |
| `TIFFClientOpen*`: `arg1`…`arg10` | Name, mode and client data; then read, write, seek, close, size, map and unmap callbacks. Client data is passed to these callbacks. |
| `tif`; `TIFFFileName`/`TIFFFileno`/`TIFFGetMode`/`TIFFClientdata`/`TIFFGetCloseProc`: `arg1` | Open TIFF file to close or query. |
| `TIFFSetFileName`/`TIFFSetFileno`/`TIFFSetMode`/`TIFFSetClientdata`: `arg1`, `arg2` | TIFF file and its new filename, descriptor, mode or client-data value respectively. |
| `TIFFGetClientInfo`: `arg1`, `arg2`; `TIFFSetClientInfo`: `arg1`, `arg2`, `arg3` | Get takes a TIFF file and client-data key. Set takes a TIFF file, data to store and its key. |
| `opts`; `TIFFOpenOptionsFree`: `arg1` | Open options used by Ext variants. Free releases the options object. |
| `handler`, `errorhandler_user_data`, `warnhandler_user_data` | Error/warning callback and data passed to it. |
| `max_single_mem_alloc`, `max_cumulated_mem_alloc` | Single-allocation and cumulative-allocation limits in bytes. |

- [`image\tiff\TIFFCleanup`](../../docs/core_catalog/bindings/image.lm2#L82509)

  Auxiliary function to free the TIFF structure. Given structure will be completely freed, so you should save opened file handle and pointer to the close procedure in external variables before calling _TIFFCleanup(), if you will need these ones to close the file.

  **Call shape [`TIFFCleanup`](../../docs/core_catalog/bindings/image.lm2#L82509):**

  ```lm2
  image\tiff\libtiff\TIFFCleanup(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_close.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=en#line-44)

  Source: [tif_close.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_close.c#L35) · [tiffio.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_dbb674a8e648e521).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFClientOpen`](../../docs/core_catalog/bindings/image.lm2#L80790)

  **Call shape [`TIFFClientOpen`](../../docs/core_catalog/bindings/image.lm2#L80790):**

  ```lm2
  image\tiff\libtiff\TIFFClientOpen(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-289)

  Source: [tiffio.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L547) · [tif_open.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_af73a2540ee87539).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFClientOpenExt`](../../docs/core_catalog/bindings/image.lm2#L80820)

  **Call shape [`TIFFClientOpenExt`](../../docs/core_catalog/bindings/image.lm2#L80820):**

  ```lm2
  image\tiff\libtiff\TIFFClientOpenExt(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-300)

  Source: [tiffio.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L551) · [tif_open.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_3ef190a6aebffb71).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFClientdata`](../../docs/core_catalog/bindings/image.lm2#L82346)

  Return open file's clientdata.

  **Call shape [`TIFFClientdata`](../../docs/core_catalog/bindings/image.lm2#L82346):**

  ```lm2
  image\tiff\libtiff\TIFFClientdata(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-835)

  Source: [tif_open.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L832) · [tiffio.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b4cedcf31d41fe72).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFClose`](../../docs/core_catalog/bindings/image.lm2#L82515)

  Close a previously opened TIFF file.

  **Call shape [`TIFFClose`](../../docs/core_catalog/bindings/image.lm2#L82515):**

  ```lm2
  image\tiff\libtiff\TIFFClose(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_close.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=en#line-155)

  Source: [tif_close.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_close.c#L145) · [tiffio.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_29dfd2be8f6a5fce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFdOpen`](../../docs/core_catalog/bindings/image.lm2#L80893)

  **Call shape [`TIFFFdOpen`](../../docs/core_catalog/bindings/image.lm2#L80893):**

  ```lm2
  image\tiff\libtiff\TIFFFdOpen(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [tif_unix.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-210) · [tif_win32.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-209)

  Source: [tiffio.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L544)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b679ebb18f145e9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFdOpenExt`](../../docs/core_catalog/bindings/image.lm2#L80909)

  **Call shape [`TIFFFdOpenExt`](../../docs/core_catalog/bindings/image.lm2#L80909):**

  ```lm2
  image\tiff\libtiff\TIFFFdOpenExt(input_arg1 input_arg2 input_arg3 input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [tif_unix.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-215) · [tif_win32.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-214)

  Source: [tiffio.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L545)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_409086e7d13acead).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFileName`](../../docs/core_catalog/bindings/image.lm2#L82183)

  Return open file's name.

  **Call shape [`TIFFFileName`](../../docs/core_catalog/bindings/image.lm2#L82183):**

  ```lm2
  image\tiff\libtiff\TIFFFileName(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-805)

  Source: [tif_open.c:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L802) · [tiffio.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_90a5af98a126e695).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFileno`](../../docs/core_catalog/bindings/image.lm2#L82227)

  Return open file's I/O descriptor.

  **Call shape [`TIFFFileno`](../../docs/core_catalog/bindings/image.lm2#L82227):**

  ```lm2
  image\tiff\libtiff\TIFFFileno(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-820)

  Source: [tif_open.c:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L817) · [tiffio.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8529c80af56ed092).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L81150)

  **Call shape [`TIFFGetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L81150):**

  ```lm2
  image\tiff\libtiff\TIFFGetClientInfo(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_extension.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-64)

  Source: [tiffio.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L381) · [tif_extension.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2086fcb9db45882b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetCloseProc`](../../docs/core_catalog/bindings/image.lm2#L82117)

  Return pointer to file close method.

  **Call shape [`TIFFGetCloseProc`](../../docs/core_catalog/bindings/image.lm2#L82117):**

  ```lm2
  image\tiff\libtiff\TIFFGetCloseProc(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-934)

  Source: [tif_open.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L931) · [tiffio.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_187370964aacabcd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetMode`](../../docs/core_catalog/bindings/image.lm2#L82241)

  Return read/write mode.

  **Call shape [`TIFFGetMode`](../../docs/core_catalog/bindings/image.lm2#L82241):**

  ```lm2
  image\tiff\libtiff\TIFFGetMode(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-850)

  Source: [tif_open.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L847) · [tiffio.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L419)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2ddc4c296b2d696d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpen`](../../docs/core_catalog/bindings/image.lm2#L80724)

  Open a TIFF file for read/writing.

  **Call shape [`TIFFOpen`](../../docs/core_catalog/bindings/image.lm2#L80724):**

  ```lm2
  image\tiff\libtiff\TIFFOpen(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [tif_unix.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-233) · [tif_win32.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-246)

  Source: [tif_unix.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L230) · [tiffio.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_14f3b07949f990f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenExt`](../../docs/core_catalog/bindings/image.lm2#L80762)

  **Call shape [`TIFFOpenExt`](../../docs/core_catalog/bindings/image.lm2#L80762):**

  ```lm2
  image\tiff\libtiff\TIFFOpenExt(input_arg1 input_arg2 input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [tif_unix.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-238) · [tif_win32.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-251)

  Source: [tiffio.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L538) · [tif_unix.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e1a1dc5ee55ded25).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsAlloc`](../../docs/core_catalog/bindings/image.lm2#L82106)

  **Call shape [`TIFFOpenOptionsAlloc`](../../docs/core_catalog/bindings/image.lm2#L82106):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsAlloc()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [tif_open.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-80)

  Source: [tiffio.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_cc2c2737f00f8acd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsFree`](../../docs/core_catalog/bindings/image.lm2#L82533)

  **Call shape [`TIFFOpenOptionsFree`](../../docs/core_catalog/bindings/image.lm2#L82533):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsFree(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-87)

  Source: [tiffio.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L518) · [tif_open.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0d93ccd814d07697).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetErrorHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L80981)

  **Call shape [`TIFFOpenOptionsSetErrorHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L80981):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetErrorHandlerExtR(input_opts input_handler input_errorhandler_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-121)

  Source: [tiffio.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b6ed0ba09abd0ae8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L81019)

  Define a limit in bytes for the cumulated memory allocations done by libtiff on a given TIFF handle. If max_cumulated_mem_alloc is set to 0, which is the default, no other limit that the underlying _TIFFmalloc() or TIFFOpenOptionsSetMaxSingleMemAlloc() will be applied.

  **Call shape [`TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L81019):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc(input_opts input_max_cumulated_mem_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-106)

  Source: [tif_open.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L100) · [tiffio.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_50f31fb7d12463c3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetMaxSingleMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L81032)

  Define a limit in bytes for a single memory allocation done by libtiff. If max_single_mem_alloc is set to 0, which is the default, no other limit that the underlying _TIFFmalloc() or TIFFOpenOptionsSetMaxCumulatedMemAlloc() will be applied.

  **Call shape [`TIFFOpenOptionsSetMaxSingleMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L81032):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetMaxSingleMemAlloc(input_opts input_max_single_mem_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-94)

  Source: [tif_open.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L89) · [tiffio.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L520)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_70f4c4f33f29ecea).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetWarningHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L80993)

  **Call shape [`TIFFOpenOptionsSetWarningHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L80993):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetWarningHandlerExtR(input_opts input_handler input_warnhandler_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-129)

  Source: [tiffio.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_df072e46746d1476).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenW`](../../docs/core_catalog/bindings/image.lm2#L80833)

  Open a TIFF file with a Unicode filename, for read/writing.

  **Call shape [`TIFFOpenW`](../../docs/core_catalog/bindings/image.lm2#L80833):**

  ```lm2
  image\tiff\libtiff\TIFFOpenW(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [tif_unix.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-279) · [tif_win32.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-302)

  Source: [tif_unix.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L276) · [tiffio.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0995f39b4a2e6f7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenWExt`](../../docs/core_catalog/bindings/image.lm2#L80847)

  **Call shape [`TIFFOpenWExt`](../../docs/core_catalog/bindings/image.lm2#L80847):**

  ```lm2
  image\tiff\libtiff\TIFFOpenWExt(input_arg1 input_arg2 input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [tif_unix.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-283) · [tif_win32.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-307)

  Source: [tiffio.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L541) · [tif_unix.c:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_7c022437737fc613).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L81235)

  **Call shape [`TIFFSetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L81235):**

  ```lm2
  image\tiff\libtiff\TIFFSetClientInfo(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_extension.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-78)

  Source: [tiffio.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L382) · [tif_extension.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_be2bc553eb1ac087).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetClientdata`](../../docs/core_catalog/bindings/image.lm2#L81389)

  Set open file's clientdata, and return previous value.

  **Call shape [`TIFFSetClientdata`](../../docs/core_catalog/bindings/image.lm2#L81389):**

  ```lm2
  image\tiff\libtiff\TIFFSetClientdata(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-840)

  Source: [tif_open.c:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L837) · [tiffio.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_93c995472fb61b11).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetFileName`](../../docs/core_catalog/bindings/image.lm2#L81139)

  Set the file name.

  **Call shape [`TIFFSetFileName`](../../docs/core_catalog/bindings/image.lm2#L81139):**

  ```lm2
  image\tiff\libtiff\TIFFSetFileName(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-810)

  Source: [tif_open.c:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L807) · [tiffio.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c99669b805e2d0d7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetFileno`](../../docs/core_catalog/bindings/image.lm2#L81174)

  Set open file's I/O descriptor, and return previous value.

  **Call shape [`TIFFSetFileno`](../../docs/core_catalog/bindings/image.lm2#L81174):**

  ```lm2
  image\tiff\libtiff\TIFFSetFileno(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-825)

  Source: [tif_open.c:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L822) · [tiffio.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_53024d794b1ce445).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetMode`](../../docs/core_catalog/bindings/image.lm2#L81181)

  Return read/write mode.

  **Call shape [`TIFFSetMode`](../../docs/core_catalog/bindings/image.lm2#L81181):**

  ```lm2
  image\tiff\libtiff\TIFFSetMode(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-855)

  Source: [tif_open.c:852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L852) · [tiffio.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e5328a2d35478bd7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-resources-diagnostics"></a>
### Diagnostics and library information

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `TIFFError`/`TIFFWarning`: `arg1`, `arg2`, `varargs` | Module name, format string and message arguments. |
| `TIFFErrorExt*`/`TIFFWarningExt*`: `arg1`, `arg2`, `arg3`, `varargs` | Ext takes client data, ExtR takes a TIFF file; these are followed by module name, format and message arguments. |
| `TIFFSetErrorHandler*`/`TIFFSetWarningHandler*`: `arg1` | New diagnostic callback. The method returns the previous callback. |
| `TIFFFindCODEC`/`TIFFIsCODECConfigured`: `arg1`; `TIFFRegisterCODEC`: `arg1`, `arg2`, `arg3` | Numeric compression-scheme code; registration additionally takes a name and codec initializer. |
| `TIFFUnRegisterCODEC`: `arg1` | Previously registered codec description. Version and codec-list queries take no arguments. |

- [`image\tiff\TIFFError`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e592f8646a758913)

  **Call form `TIFFError`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_error.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-46)

  Source: [tiffio.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L498) · [tif_error.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e592f8646a758913).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFErrorExt`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_44446e60d02774c0)

  **Call form `TIFFErrorExt`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_error.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-63)

  Source: [tiffio.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L500) · [tif_error.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_44446e60d02774c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFErrorExtR`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_41497ac628389a63)

  **Call form `TIFFErrorExtR`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_error.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-107)

  Source: [tiffio.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L513) · [tif_error.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_41497ac628389a63).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFindCODEC`](../../docs/core_catalog/bindings/image.lm2#L82716)

  **Call shape [`TIFFFindCODEC`](../../docs/core_catalog/bindings/image.lm2#L82716):**

  ```lm2
  image\tiff\libtiff\TIFFFindCODEC(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_compress.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-214)

  Source: [tiffio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L316) · [tif_compress.c:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_76e0c4e696c94d70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetConfiguredCODECs`](../../docs/core_catalog/bindings/image.lm2#L82098)

  Get list of configured codecs, both built-in and registered by user. Caller is responsible to free this structure.

  **Result:** returns array of TIFFCodec records (the last record should be NULL)
  or NULL if function failed.

  **Call shape [`TIFFGetConfiguredCODECs`](../../docs/core_catalog/bindings/image.lm2#L82098):**

  ```lm2
  image\tiff\libtiff\TIFFGetConfiguredCODECs()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [tif_compress.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-285)

  Source: [tif_compress.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L277) · [tiffio.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_581ba05e313b9013).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetVersion`](../../docs/core_catalog/bindings/image.lm2#L82087)

  **Call shape [`TIFFGetVersion`](../../docs/core_catalog/bindings/image.lm2#L82087):**

  ```lm2
  image\tiff\libtiff\TIFFGetVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [tif_version.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_version.c&lang=en#line-28)

  Source: [tiffio.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e431c40c18f4fcd4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsCODECConfigured`](../../docs/core_catalog/bindings/image.lm2#L82707)

  Check whether we have working codec for the specific coding scheme.

  **Result:** returns 1 if the codec is configured and working. Otherwise
  0 will be returned.

  **Call shape [`TIFFIsCODECConfigured`](../../docs/core_catalog/bindings/image.lm2#L82707):**

  ```lm2
  image\tiff\libtiff\TIFFIsCODECConfigured(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_codec.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_codec.c&lang=en#line-146)

  Source: [tif_codec.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_codec.c#L139) · [tiffio.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f0701bb764382ae6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L82061)

  **Call shape [`TIFFRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L82061):**

  ```lm2
  image\tiff\libtiff\TIFFRegisterCODEC(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_compress.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-228)

  Source: [tiffio.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L317) · [tif_compress.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0835b957c51240b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetErrorHandler`](../../docs/core_catalog/bindings/image.lm2#L80536)

  **Call shape [`TIFFSetErrorHandler`](../../docs/core_catalog/bindings/image.lm2#L80536):**

  ```lm2
  image\tiff\libtiff\TIFFSetErrorHandler(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_error.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-32)

  Source: [tiffio.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L506) · [tif_error.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ee236d3c225a9e82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetErrorHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L80521)

  **Call shape [`TIFFSetErrorHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L80521):**

  ```lm2
  image\tiff\libtiff\TIFFSetErrorHandlerExt(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_error.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-39)

  Source: [tiffio.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L507) · [tif_error.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_dc3f46e3ee5abb15).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetWarningHandler`](../../docs/core_catalog/bindings/image.lm2#L80541)

  **Call shape [`TIFFSetWarningHandler`](../../docs/core_catalog/bindings/image.lm2#L80541):**

  ```lm2
  image\tiff\libtiff\TIFFSetWarningHandler(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_warning.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-32)

  Source: [tiffio.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L508) · [tif_warning.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_687c3e87744108ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetWarningHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L80526)

  **Call shape [`TIFFSetWarningHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L80526):**

  ```lm2
  image\tiff\libtiff\TIFFSetWarningHandlerExt(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_warning.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-39)

  Source: [tiffio.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L509) · [tif_warning.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_98db305019e654b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFUnRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L82524)

  **Call shape [`TIFFUnRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L82524):**

  ```lm2
  image\tiff\libtiff\TIFFUnRegisterCODEC(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_compress.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-256)

  Source: [tiffio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L318) · [tif_compress.c:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_465110cddc65ee67).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWarning`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_fed3a927e75c05ae)

  **Call form `TIFFWarning`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_warning.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-46)

  Source: [tiffio.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L502) · [tif_warning.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_fed3a927e75c05ae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWarningExt`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5b4acd641e597672)

  **Call form `TIFFWarningExt`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_warning.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-63)

  Source: [tiffio.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L504) · [tif_warning.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5b4acd641e597672).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWarningExtR`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_3800512ee49a1863)

  **Call form `TIFFWarningExtR`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_warning.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-80)

  Source: [tiffio.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L511) · [tif_warning.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_3800512ee49a1863).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-resources-format"></a>
### Sample representation and byte order

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `TIFFDataWidth`: `arg1` | TIFF data type whose width in bytes is requested. |
| `TIFFGetBitRevTable`: `arg1` | Selects a bit-reversal table or an identity byte table. |

- [`image\tiff\TIFFDataWidth`](../../docs/core_catalog/bindings/image.lm2#L80481)

  table of tag datatype widths within TIFF file.

  **Call shape [`TIFFDataWidth`](../../docs/core_catalog/bindings/image.lm2#L80481):**

  ```lm2
  image\tiff\libtiff\TIFFDataWidth(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_dirinfo.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-695)

  Source: [tif_dirinfo.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L692) · [tiffio.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L588)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b8fc4b2cb6320a09).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetBitRevTable`](../../docs/core_catalog/bindings/image.lm2#L80734)

  **Call shape [`TIFFGetBitRevTable`](../../docs/core_catalog/bindings/image.lm2#L80734):**

  ```lm2
  image\tiff\libtiff\TIFFGetBitRevTable(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_swab.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-305)

  Source: [tiffio.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L603) · [tif_swab.c:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_4cf7b52b520f4da9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetMaxCompressionRatio`](../../docs/core_catalog/bindings/image.lm2#L82464)

  **Call shape [`TIFFGetMaxCompressionRatio`](../../docs/core_catalog/bindings/image.lm2#L82464):**

  ```lm2
  image\tiff\libtiff\TIFFGetMaxCompressionRatio(input_tif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_compress.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-195)

  Source: [tiffio.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L587)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_d3fb917aa6d28da6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsBigEndian`](../../docs/core_catalog/bindings/image.lm2#L82253)

  Return nonzero if given file was written in big-endian order.

  **Call shape [`TIFFIsBigEndian`](../../docs/core_catalog/bindings/image.lm2#L82253):**

  ```lm2
  image\tiff\libtiff\TIFFIsBigEndian(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-906)

  Source: [tif_open.c:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L903) · [tiffio.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L425)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_afdb2f613c7e81d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsBigTIFF`](../../docs/core_catalog/bindings/image.lm2#L82259)

  Return nonzero if given file is BigTIFF style.

  **Call shape [`TIFFIsBigTIFF`](../../docs/core_catalog/bindings/image.lm2#L82259):**

  ```lm2
  image\tiff\libtiff\TIFFIsBigTIFF(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-914)

  Source: [tif_open.c:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L911) · [tiffio.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L426)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_155e1eadb483a51f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsByteSwapped`](../../docs/core_catalog/bindings/image.lm2#L82265)

  Return nonzero if the file has byte-swapped data.

  **Call shape [`TIFFIsByteSwapped`](../../docs/core_catalog/bindings/image.lm2#L82265):**

  ```lm2
  image\tiff\libtiff\TIFFIsByteSwapped(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-891)

  Source: [tif_open.c:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L888) · [tiffio.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L422)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c64e1b49f4c3aff0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsMSB2LSB`](../../docs/core_catalog/bindings/image.lm2#L82271)

  Return nonzero if the data is returned in MSB-to-LSB bit order.

  **Call shape [`TIFFIsMSB2LSB`](../../docs/core_catalog/bindings/image.lm2#L82271):**

  ```lm2
  image\tiff\libtiff\TIFFIsMSB2LSB(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-901)

  Source: [tif_open.c:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L898) · [tiffio.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L424)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c92fe91053e52bbf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsUpSampled`](../../docs/core_catalog/bindings/image.lm2#L82283)

  Return nonzero if the data is returned up-sampled.

  **Call shape [`TIFFIsUpSampled`](../../docs/core_catalog/bindings/image.lm2#L82283):**

  ```lm2
  image\tiff\libtiff\TIFFIsUpSampled(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-896)

  Source: [tif_open.c:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L893) · [tiffio.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_acbd6252251b79e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-resources-file-access"></a>
### File-access callbacks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1` | Open TIFF file whose seek, map or unmap callback is queried. |

- [`image\tiff\TIFFGetMapFileProc`](../../docs/core_catalog/bindings/image.lm2#L82127)

  Return pointer to memory mapping method.

  **Call shape [`TIFFGetMapFileProc`](../../docs/core_catalog/bindings/image.lm2#L82127):**

  ```lm2
  image\tiff\libtiff\TIFFGetMapFileProc(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-944)

  Source: [tif_open.c:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L941) · [tiffio.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_137116ccc523adf8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetSeekProc`](../../docs/core_catalog/bindings/image.lm2#L82153)

  Return pointer to file seek method.

  **Call shape [`TIFFGetSeekProc`](../../docs/core_catalog/bindings/image.lm2#L82153):**

  ```lm2
  image\tiff\libtiff\TIFFGetSeekProc(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-929)

  Source: [tif_open.c:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L926) · [tiffio.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L429)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c19e78d8cd579d7f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetUnmapFileProc`](../../docs/core_catalog/bindings/image.lm2#L82173)

  Return pointer to memory unmapping method.

  **Call shape [`TIFFGetUnmapFileProc`](../../docs/core_catalog/bindings/image.lm2#L82173):**

  ```lm2
  image\tiff\libtiff\TIFFGetUnmapFileProc(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tif_open.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-949)

  Source: [tif_open.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L946) · [tiffio.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f9b37096c068f4b2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

[All operator groups](../operators.en.md)
