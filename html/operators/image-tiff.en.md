# TIFF images

TIFF images — the LibTIFF library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\tiff`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibTIFF | [Help](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lm2) · [Example](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L79031) | Read and write TIFF data and use its color-space conversion helpers. |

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

- [`image\tiff\TIFFReadRGBAImage`](../../docs/core_catalog/bindings/image.lm2#L80420)

  Read the specified image into an ABGR-format raster. Use bottom left origin for raster by default.

  **Call shape [`TIFFReadRGBAImage`](../../docs/core_catalog/bindings/image.lm2#L80420):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAImage(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [tif_getimage.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-659)

  Source: [tif_getimage.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-655) · [tiffio.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-479) · [LMX adapter: image.lm2:80407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80407)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ba6873cef6396084).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBAImageOriented`](../../docs/core_catalog/bindings/image.lm2#L80455)

  Read the specified image into an ABGR-format rastertaking in account specified orientation.

  **Call shape [`TIFFReadRGBAImageOriented`](../../docs/core_catalog/bindings/image.lm2#L80455):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAImageOriented(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [tif_getimage.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-634)

  Source: [tif_getimage.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-630) · [tiffio.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-480) · [LMX adapter: image.lm2:80441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80441)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_863e3bba3696bc69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBAStrip`](../../docs/core_catalog/bindings/image.lm2#L80354)

  Read a whole strip off data from the file, and convert to RGBA form. If this is the last strip, then it will only contain the portion of the strip that is actually within the image space. The result is organized in bottom to top form.

  **Call shape [`TIFFReadRGBAStrip`](../../docs/core_catalog/bindings/image.lm2#L80354):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAStrip(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_4c9231f42126911b"></a>
  **LMX example · `TIFFReadRGBAStrip`**

  Compare the result of `TIFFReadRGBAStrip` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := image\tiff\libtiff\TIFFReadRGBAStrip(inputTIFF1 inputUint32T2 inputUint32T3)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [tif_getimage.c:3426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3426)

  Source: [tif_getimage.c:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3419) · [tiffio.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-484) · [LMX adapter: image.lm2:80342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80342)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_4c9231f42126911b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBAStripExt`](../../docs/core_catalog/bindings/image.lm2#L80370)

  **Call shape [`TIFFReadRGBAStripExt`](../../docs/core_catalog/bindings/image.lm2#L80370):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAStripExt(input_arg1 input_arg2 input_arg3 input_stop_on_error)
  ```

  **C implementation:** [tif_getimage.c:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3432)

  Source: [tiffio.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-486) · [LMX adapter: image.lm2:80359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80359) · [tif_getimage.c:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3432)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_cd8b457c903fdcb0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBATile`](../../docs/core_catalog/bindings/image.lm2#L80402)

  Read a whole tile off data from the file, and convert to RGBA form. The returned RGBA data is organized from bottom to top of tile, and may include zeroed areas if the tile extends off the image.

  **Call shape [`TIFFReadRGBATile`](../../docs/core_catalog/bindings/image.lm2#L80402):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBATile(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [tif_getimage.c:3501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3501)

  Source: [tif_getimage.c:3495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3495) · [tiffio.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-485) · [LMX adapter: image.lm2:80390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80390)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ff4e3f3b2ecfd4ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBATileExt`](../../docs/core_catalog/bindings/image.lm2#L80436)

  **Call shape [`TIFFReadRGBATileExt`](../../docs/core_catalog/bindings/image.lm2#L80436):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBATileExt(input_arg1 input_arg2 input_arg3 input_arg4 input_stop_on_error)
  ```

  **C implementation:** [tif_getimage.c:3507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3507)

  Source: [tiffio.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-488) · [LMX adapter: image.lm2:80424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80424) · [tif_getimage.c:3507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3507)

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

- [`image\tiff\TIFFIsTiled`](../../docs/core_catalog/bindings/image.lm2#L80889)

  Return nonzero if file is organized in tiles; zero if organized as strips.

  **Call shape [`TIFFIsTiled`](../../docs/core_catalog/bindings/image.lm2#L80889):**

  ```lm2
  image\tiff\libtiff\TIFFIsTiled(input_arg1)
  ```

  <a id="worked-capi_79772dcd77b41f63"></a>
  **LMX example · `TIFFIsTiled`**

  Record the answer from `TIFFIsTiled` and count true results.

  ```lm2
  int: matches := 0, flag := image\tiff\libtiff\TIFFIsTiled(inputTIFF1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [tif_open.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-866)

  Source: [tif_open.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-862) · [tiffio.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-421) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_79772dcd77b41f63).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L80254)

  Read a tile of data and decompress the specified amount into the user-supplied buffer.

  **Call shape [`TIFFReadEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L80254):**

  ```lm2
  image\tiff\libtiff\TIFFReadEncodedTile(input_tif input_tile input_buf input_size)
  ```

  **C implementation:** [tif_read.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1039)

  Source: [tif_read.c:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1035) · [tiffio.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-572) · [LMX adapter: image.lm2:80242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80242)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_319fbd1a381ed05a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRawTile`](../../docs/core_catalog/bindings/image.lm2#L80263)

  Read a tile of data from the file.

  **Call shape [`TIFFReadRawTile`](../../docs/core_catalog/bindings/image.lm2#L80263):**

  ```lm2
  image\tiff\libtiff\TIFFReadRawTile(input_tif input_tile input_buf input_size)
  ```

  **C implementation:** [tif_read.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1260)

  Source: [tif_read.c:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1257) · [tiffio.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-574) · [LMX adapter: image.lm2:80242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80242)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f27dedd1d73e13c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadTile`](../../docs/core_catalog/bindings/image.lm2#L79928)

  Read and decompress a tile of data. The tile is selected by the (x,y,z,s) coordinates.

  **Call shape [`TIFFReadTile`](../../docs/core_catalog/bindings/image.lm2#L79928):**

  ```lm2
  image\tiff\libtiff\TIFFReadTile(input_tif input_buf input_x input_y input_z input_s)
  ```

  **C implementation:** [tif_read.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1026)

  Source: [tif_read.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1022) · [tiffio.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-562) · [LMX adapter: image.lm2:79914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79914)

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

- [`image\tiff\TIFFReadEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L80204)

  Read a strip of data and decompress the specified amount into the user-supplied buffer.

  **Call shape [`TIFFReadEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L80204):**

  ```lm2
  image\tiff\libtiff\TIFFReadEncodedStrip(input_tif input_strip input_buf input_size)
  ```

  **C implementation:** [tif_read.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-570)

  Source: [tif_read.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-566) · [tiffio.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-568) · [LMX adapter: image.lm2:80192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80192)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_4ca06bd01fc79f91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRawStrip`](../../docs/core_catalog/bindings/image.lm2#L80213)

  Read a strip of data from the file.

  **Call shape [`TIFFReadRawStrip`](../../docs/core_catalog/bindings/image.lm2#L80213):**

  ```lm2
  image\tiff\libtiff\TIFFReadRawStrip(input_tif input_strip input_buf input_size)
  ```

  <a id="worked-capi_0a2a4603f90c33ba"></a>
  **LMX example · `TIFFReadRawStrip`**

  Collect the inputs of `TIFFReadRawStrip` in one method description.

  ```lm2
  ReadTIFFReadRawStrip:
      @image\tiff\libtiff\TIFF: tif
      uint32_t: strip
      @: buf
      image\tiff\libtiff\tmsize_t: size
      return: image\tiff\libtiff\tmsize_t
      run:
          return: image\tiff\libtiff\TIFFReadRawStrip(tif strip buf size)
  ```

  Calling `run` yields a `tmsize_t` value that another method of the same input type can receive.

  **C implementation:** [tif_read.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-775)

  Source: [tif_read.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-772) · [tiffio.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-570) · [LMX adapter: image.lm2:80192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80192)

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

- [`image\tiff\TIFFGetReadProc`](../../docs/core_catalog/bindings/image.lm2#L80749)

  Return pointer to file read method.

  **Call shape [`TIFFGetReadProc`](../../docs/core_catalog/bindings/image.lm2#L80749):**

  ```lm2
  image\tiff\libtiff\TIFFGetReadProc(input_arg1)
  ```

  **C implementation:** [tif_open.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-919)

  Source: [tif_open.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-916) · [tiffio.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-427) · [LMX adapter: image.lm2:80743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80743)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_cdc2701fa9b2720b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRasterScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L81037)

  **Call shape [`TIFFRasterScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L81037):**

  ```lm2
  image\tiff\libtiff\TIFFRasterScanlineSize(input_tif)
  ```

  <a id="worked-capi_3d3392e9d73b2725"></a>
  **LMX example · `TIFFRasterScanlineSize`**

  Collect the inputs of `TIFFRasterScanlineSize` in one method description.

  ```lm2
  ReadTIFFRasterScanlineSize:
      @image\tiff\libtiff\TIFF: tif
      return: image\tiff\libtiff\tmsize_t
      run:
          return: image\tiff\libtiff\TIFFRasterScanlineSize(tif)
  ```

  Calling `run` yields a `tmsize_t` value that another method of the same input type can receive.

  **C implementation:** [tif_strip.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-409)

  Source: [tiffio.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-400) · [LMX adapter: image.lm2:81032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81032)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_3d3392e9d73b2725).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRasterScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L81083)

  Return the number of bytes required to store a complete decoded and packed raster scanline (as opposed to the I/O size returned by TIFFScanlineSize which may be less if data is store as separate planes).

  **Call shape [`TIFFRasterScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L81083):**

  ```lm2
  image\tiff\libtiff\TIFFRasterScanlineSize64(input_tif)
  ```

  **C implementation:** [tif_strip.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-391)

  Source: [tif_strip.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-385) · [tiffio.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-399) · [LMX adapter: image.lm2:81071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81071)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_11dfc8b0ba97efd3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L79877)

  Setup the raw data buffer in preparation for reading a strip of raw data. If the buffer is specified as zero, then a buffer of appropriate size is allocated by the library. Otherwise, the client must guarantee that the buffer is large enough to hold any individual strip of raw data.

  **Call shape [`TIFFReadBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L79877):**

  ```lm2
  image\tiff\libtiff\TIFFReadBufferSetup(input_tif input_bp input_size)
  ```

  **C implementation:** [tif_read.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1486)

  Source: [tif_read.c:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1477) · [tiffio.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-440) · [LMX adapter: image.lm2:79865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79865)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b4ffc73dad62de61).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadFromUserBuffer`](../../docs/core_catalog/bindings/image.lm2#L80314)

  Use the provided input buffer (inbuf, insize) and decompress it into (outbuf, outsize). This function replaces the use of TIFFReadEncodedStrip()/TIFFReadEncodedTile() when the user can provide the buffer for the input data, for example when he wants to avoid libtiff to read the strile offset/count values from the [Strip|Tile][Offsets/ByteCounts] array. inbuf content must be writable (if bit reversal is needed) Returns 1 in case of success, 0 otherwise.

  **Call shape [`TIFFReadFromUserBuffer`](../../docs/core_catalog/bindings/image.lm2#L80314):**

  ```lm2
  image\tiff\libtiff\TIFFReadFromUserBuffer(input_tif input_strile input_inbuf input_insize input_outbuf input_outsize)
  ```

  **C implementation:** [tif_read.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1661)

  Source: [tif_read.c:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1652) · [tiffio.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-576) · [LMX adapter: image.lm2:80296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80296)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0aa823f358536136).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadScanline`](../../docs/core_catalog/bindings/image.lm2#L79901)

  **Call shape [`TIFFReadScanline`](../../docs/core_catalog/bindings/image.lm2#L79901):**

  ```lm2
  image\tiff\libtiff\TIFFReadScanline(input_tif input_buf input_row input_sample)
  ```

  **C implementation:** [tif_read.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-489)

  Source: [tiffio.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-475) · [LMX adapter: image.lm2:79890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79890)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_532880442c2a0dc9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

  <a id="scenario-more_data_tiff_scanline"></a>
  **Read a TIFF scanline**

  Write a minimal embedded TIFF containing two grayscale samples and read its scanline. Ask the decoder for scanline size before reading into a fixed buffer.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "fixtures/more_data_tiff_scanline.lm3"

  TiffScanline:
      return: int
      run:
          @Standard\File: file := Standard\fopen("pixels.tif", "wb")
          Standard\assert(file != 0 && Standard\fwrite(@TiffScanlineFixture\bytes[0], 1, 124, file) = 124)
          Standard\assert(Standard\fclose(file) = 0)
          @image\tiff\libtiff\TIFF: tiffImage := image\tiff\TIFFOpen("pixels.tif", "r")
          [2]uint8_t: pixels
          Standard\assert(tiffImage != 0 && image\tiff\TIFFScanlineSize(tiffImage) = 2)
          Standard\assert(image\tiff\TIFFReadScanline(tiffImage, @pixels[0], 0, 0) = 1)
          Standard\assert(pixels[0] = 0 && pixels[1] = 255)
          image\tiff\TIFFClose(tiffImage)
          Standard\assert(Standard\remove("pixels.tif") = 0)
          Standard\puts("TIFF grayscale row: 0, 255")
          return: 0
  ```

  Verify a two-byte row containing black 0 and white 255. Close the image and remove the temporary file.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tiff_scanline.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tiff_scanline.lm3&lang=en&ref=main#line-1)

<a id="family-read-directory"></a>
### Selecting a directory to read

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `diroff` | Directory byte offset in the file. TIFFReadDirectory advances to the next directory. |
| `infoarray` | Allowed-tag description for a custom directory. |

- [`image\tiff\TIFFReadCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L80058)

  Read custom directory from the arbitrary offset. The code is very similar to TIFFReadDirectory().

  **Call shape [`TIFFReadCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L80058):**

  ```lm2
  image\tiff\libtiff\TIFFReadCustomDirectory(input_tif input_diroff input_infoarray)
  ```

  **C implementation:** [tif_dirread.c:5374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5374)

  Source: [tif_dirread.c:5370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5370) · [tiffio.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-393) · [LMX adapter: image.lm2:80048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80048)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_4cde705b661748e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadDirectory`](../../docs/core_catalog/bindings/image.lm2#L81028)

  Read the next TIFF directory from a file and convert it to the internal format. We read directories sequentially.

  **Call shape [`TIFFReadDirectory`](../../docs/core_catalog/bindings/image.lm2#L81028):**

  ```lm2
  image\tiff\libtiff\TIFFReadDirectory(input_tif)
  ```

  <a id="worked-capi_e9f0444ab9f7c29e"></a>
  **LMX example · `TIFFReadDirectory`**

  Compare the result of `TIFFReadDirectory` with a reference value `expected` of the same type.

  ```lm2
  int: observed := image\tiff\libtiff\TIFFReadDirectory(tif), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [tif_dirread.c:4328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-4328)

  Source: [tif_dirread.c:4324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-4324) · [tiffio.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-392) · [LMX adapter: image.lm2:81009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81009)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e9f0444ab9f7c29e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L80024)

  EXIF is important special case of custom IFD, so we have a special function to read it.

  **Call shape [`TIFFReadEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L80024):**

  ```lm2
  image\tiff\libtiff\TIFFReadEXIFDirectory(input_tif input_diroff)
  ```

  **C implementation:** [tif_dirread.c:5560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5560)

  Source: [tif_dirread.c:5556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5556) · [tiffio.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-395) · [LMX adapter: image.lm2:80016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80016)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ec3b982d4dd93cb4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L80031)

  --: EXIF-GPS custom directory reading as another special case of custom IFD.

  **Call shape [`TIFFReadGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L80031):**

  ```lm2
  image\tiff\libtiff\TIFFReadGPSDirectory(input_tif input_diroff)
  ```

  **C implementation:** [tif_dirread.c:5568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5568)

  Source: [tif_dirread.c:5565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5565) · [tiffio.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-396) · [LMX adapter: image.lm2:80016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80016)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f3a1383a41b42dc3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-read-chromaticity"></a>
### Chromaticity decoding

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | Output chromaticity coordinates u′ and v′. |
| `arg3` | Packed chromaticity index to decode. |

- [`image\tiff\uv_decode`](../../docs/core_catalog/bindings/image.lm2#L80554)

  **Call shape [`uv_decode`](../../docs/core_catalog/bindings/image.lm2#L80554):**

  ```lm2
  image\tiff\libtiff\uv_decode(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_1487229d27c7dc59"></a>
  **LMX example · `uv_decode`**

  Compare the result of `uv_decode` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := image\tiff\libtiff\uv_decode(inputDouble1 inputDouble2 inputInt3)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [tif_luv.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-993)

  Source: [tiffio.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-619) · [LMX adapter: image.lm2:80546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80546) · [tif_luv.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-993)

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

- [`image\tiff\TIFFWriteEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L80281)

  Encode the supplied data and write it to the specified tile. There must be space for the data. The function clamps individual writes to a tile to the tile size, but does not (and can not) check that multiple writes to the same tile do not write more than tile size data.

  **Call shape [`TIFFWriteEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L80281):**

  ```lm2
  image\tiff\libtiff\TIFFWriteEncodedTile(input_tif input_tile input_data input_cc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NB: Image length must be setup before writing; this
  interface does not support automatically growing
  the image on each write (as TIFFWriteScanline does).

  </details>

  **C implementation:** [tif_write.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-448)

  Source: [tif_write.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-436) · [tiffio.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-583) · [LMX adapter: image.lm2:80267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80267)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_617db38a761fd4a2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteRawTile`](../../docs/core_catalog/bindings/image.lm2#L80291)

  Write the supplied data to the specified strip. There must be space for the data; we don't check if strips overlap!

  **Call shape [`TIFFWriteRawTile`](../../docs/core_catalog/bindings/image.lm2#L80291):**

  ```lm2
  image\tiff\libtiff\TIFFWriteRawTile(input_tif input_tile input_data input_cc)
  ```

  <a id="worked-capi_9c328cc646a8e45b"></a>
  **LMX example · `TIFFWriteRawTile`**

  Collect the inputs of `TIFFWriteRawTile` in one method description.

  ```lm2
  ReadTIFFWriteRawTile:
      @image\tiff\libtiff\TIFF: tif
      uint32_t: tile
      @: data
      image\tiff\libtiff\tmsize_t: cc
      return: image\tiff\libtiff\tmsize_t
      run:
          return: image\tiff\libtiff\TIFFWriteRawTile(tif tile data cc)
  ```

  Calling `run` yields a `tmsize_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  NB: Image length must be setup before writing; this
  interface does not support automatically growing
  the image on each write (as TIFFWriteScanline does).

  </details>

  **C implementation:** [tif_write.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-567)

  Source: [tif_write.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-558) · [tiffio.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-585) · [LMX adapter: image.lm2:80267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80267)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_9c328cc646a8e45b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteTile`](../../docs/core_catalog/bindings/image.lm2#L79939)

  Write and compress a tile of data. The tile is selected by the (x,y,z,s) coordinates.

  **Call shape [`TIFFWriteTile`](../../docs/core_catalog/bindings/image.lm2#L79939):**

  ```lm2
  image\tiff\libtiff\TIFFWriteTile(input_tif input_buf input_x input_y input_z input_s)
  ```

  **C implementation:** [tif_write.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-421)

  Source: [tif_write.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-417) · [tiffio.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-564) · [LMX adapter: image.lm2:79914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79914)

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

- [`image\tiff\TIFFWriteEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L80229)

  Encode the supplied data and write it to the specified strip.

  **Call shape [`TIFFWriteEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L80229):**

  ```lm2
  image\tiff\libtiff\TIFFWriteEncodedStrip(input_tif input_strip input_data input_cc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NB: Image length must be setup before writing.

  </details>

  **C implementation:** [tif_write.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-249)

  Source: [tif_write.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-243) · [tiffio.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-579) · [LMX adapter: image.lm2:80217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80217)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_6b16e2d9fe14ac5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteRawStrip`](../../docs/core_catalog/bindings/image.lm2#L80238)

  Write the supplied data to the specified strip.

  **Call shape [`TIFFWriteRawStrip`](../../docs/core_catalog/bindings/image.lm2#L80238):**

  ```lm2
  image\tiff\libtiff\TIFFWriteRawStrip(input_tif input_strip input_data input_cc)
  ```

  <a id="worked-capi_dcf0dd20aa8c5a8c"></a>
  **LMX example · `TIFFWriteRawStrip`**

  Collect the inputs of `TIFFWriteRawStrip` in one method description.

  ```lm2
  ReadTIFFWriteRawStrip:
      @image\tiff\libtiff\TIFF: tif
      uint32_t: strip
      @: data
      image\tiff\libtiff\tmsize_t: cc
      return: image\tiff\libtiff\tmsize_t
      run:
          return: image\tiff\libtiff\TIFFWriteRawStrip(tif strip data cc)
  ```

  Calling `run` yields a `tmsize_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  NB: Image length must be setup before writing.

  </details>

  **C implementation:** [tif_write.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-362)

  Source: [tif_write.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-357) · [tiffio.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-581) · [LMX adapter: image.lm2:80217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80217)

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

- [`image\tiff\TIFFGetWriteProc`](../../docs/core_catalog/bindings/image.lm2#L80755)

  Return pointer to file write method.

  **Call shape [`TIFFGetWriteProc`](../../docs/core_catalog/bindings/image.lm2#L80755):**

  ```lm2
  image\tiff\libtiff\TIFFGetWriteProc(input_arg1)
  ```

  <a id="worked-capi_d7db1f3e93a3fddb"></a>
  **LMX example · `TIFFGetWriteProc`**

  Collect the inputs of `TIFFGetWriteProc` in one method description.

  ```lm2
  ReadTIFFGetWriteProc:
      @image\tiff\libtiff\TIFF: inputTIFF1
      return: image\tiff\libtiff\TIFFReadWriteProc
      run:
          return: image\tiff\libtiff\TIFFGetWriteProc(inputTIFF1)
  ```

  Calling `run` yields a `TIFFReadWriteProc` value that another method of the same input type can receive.

  **C implementation:** [tif_open.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-924)

  Source: [tif_open.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-921) · [tiffio.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-428) · [LMX adapter: image.lm2:80743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80743)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_d7db1f3e93a3fddb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L79885)

  Setup the raw data buffer used for encoding.

  **Call shape [`TIFFWriteBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L79885):**

  ```lm2
  image\tiff\libtiff\TIFFWriteBufferSetup(input_tif input_bp input_size)
  ```

  **C implementation:** [tif_write.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-713)

  Source: [tif_write.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-710) · [tiffio.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-441) · [LMX adapter: image.lm2:79865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79865)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_96404151f108f5b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteScanline`](../../docs/core_catalog/bindings/image.lm2#L79909)

  **Call shape [`TIFFWriteScanline`](../../docs/core_catalog/bindings/image.lm2#L79909):**

  ```lm2
  image\tiff\libtiff\TIFFWriteScanline(input_tif input_buf input_row input_sample)
  ```

  **C implementation:** [tif_write.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-47)

  Source: [tiffio.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-477) · [LMX adapter: image.lm2:79890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79890)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_9ebf776d5177c96c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-write-directory"></a>
### Writing an image directory

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1` | Open TIFF file with a prepared current directory. |
| `TIFFWriteCustomDirectory`: `arg2` | Output storage for the written directory’s file offset. |

- [`image\tiff\TIFFRewriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L80909)

  Similar to TIFFWriteDirectory(), but if the directory has already been written once, it is relocated to the end of the file, in case it has changed in size. Note that this will result in the loss of the previously used directory space.

  **Call shape [`TIFFRewriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L80909):**

  ```lm2
  image\tiff\libtiff\TIFFRewriteDirectory(input_arg1)
  ```

  **C implementation:** [tif_dirwrite.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-482)

  Source: [tif_dirwrite.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-476) · [tiffio.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-459) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5f569faf90aca047).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L79977)

  **Call shape [`TIFFWriteCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L79977):**

  ```lm2
  image\tiff\libtiff\TIFFWriteCustomDirectory(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_dirwrite.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-303)

  Source: [tiffio.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-457) · [LMX adapter: image.lm2:79970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79970) · [tif_dirwrite.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-303)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_4d69ea5273519ed3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L80921)

  Write the contents of the current directory to the specified file. This routine doesn't handle overwriting a directory with auxiliary storage that's been changed.

  **Call shape [`TIFFWriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L80921):**

  ```lm2
  image\tiff\libtiff\TIFFWriteDirectory(input_arg1)
  ```

  <a id="worked-capi_a919531025ef3d06"></a>
  **LMX example · `TIFFWriteDirectory`**

  Compare the result of `TIFFWriteDirectory` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := image\tiff\libtiff\TIFFWriteDirectory(inputTIFF1)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [tif_dirwrite.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-238)

  Source: [tif_dirwrite.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-232) · [tiffio.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-456) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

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

- [`image\tiff\TIFFFlush`](../../docs/core_catalog/bindings/image.lm2#L81015)

  TIFF Library.

  **Call shape [`TIFFFlush`](../../docs/core_catalog/bindings/image.lm2#L81015):**

  ```lm2
  image\tiff\libtiff\TIFFFlush(input_tif)
  ```

  <a id="worked-capi_f6195af5dbe83e48"></a>
  **LMX example · `TIFFFlush`**

  Compare the result of `TIFFFlush` with a reference value `expected` of the same type.

  ```lm2
  int: observed := image\tiff\libtiff\TIFFFlush(tif), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [tif_flush.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-30)

  Source: [tif_flush.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-25) · [tiffio.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-386) · [LMX adapter: image.lm2:81009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81009)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f6195af5dbe83e48).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFlushData`](../../docs/core_catalog/bindings/image.lm2#L81021)

  Flush buffered data to the file.

  **Call shape [`TIFFFlushData`](../../docs/core_catalog/bindings/image.lm2#L81021):**

  ```lm2
  image\tiff\libtiff\TIFFFlushData(input_tif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Frank Warmerdam'2000: I modified this to return 1 if TIFF_BEENWRITING
  is not set, so that TIFFFlush() will proceed to write out the directory.
  The documentation says returning 1 is an error indicator, but not having
  been writing isn't exactly a an error.  Hopefully this doesn't cause
  problems for other people.

  </details>

  **C implementation:** [tif_flush.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-146)

  Source: [tif_flush.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-137) · [tiffio.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-387) · [LMX adapter: image.lm2:81009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81009)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_559f8fa69fd607f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetWriteOffset`](../../docs/core_catalog/bindings/image.lm2#L80043)

  Set the current write offset. This should only be used to set the offset to a known previous location (very carefully), or to 0 so that the next write gets appended to the end of the file.

  **Call shape [`TIFFSetWriteOffset`](../../docs/core_catalog/bindings/image.lm2#L80043):**

  ```lm2
  image\tiff\libtiff\TIFFSetWriteOffset(input_tif input_off)
  ```

  **C implementation:** [tif_write.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-1022)

  Source: [tif_write.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-1016) · [tiffio.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-590) · [LMX adapter: image.lm2:80035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80035)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_faa83f12d3a96423).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteCheck`](../../docs/core_catalog/bindings/image.lm2#L79833)

  Verify file is writable and that the directory information is setup properly. In doing the latter we also "freeze" the state of the directory so that important information is not changed.

  **Call shape [`TIFFWriteCheck`](../../docs/core_catalog/bindings/image.lm2#L79833):**

  ```lm2
  image\tiff\libtiff\TIFFWriteCheck(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [tif_write.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-641)

  Source: [tif_write.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-635) · [tiffio.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-443) · [LMX adapter: image.lm2:79822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79822)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8a2ec1a9c73af85f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-write-chromaticity"></a>
### Chromaticity encoding

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | Input chromaticity coordinates u′ and v′. |
| `arg3` | Quantization mode: SGILOGENCODE_NODITHER or a dithering mode. The method returns a packed chromaticity index. |

- [`image\tiff\uv_encode`](../../docs/core_catalog/bindings/image.lm2#L79499)

  **Call shape [`uv_encode`](../../docs/core_catalog/bindings/image.lm2#L79499):**

  ```lm2
  image\tiff\libtiff\uv_encode(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_1d060f56690b4b9b"></a>
  **LMX example · `uv_encode`**

  Compare the result of `uv_encode` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := image\tiff\libtiff\uv_encode(inputDouble1 inputDouble2 inputInt3)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [tif_luv.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-962)

  Source: [tiffio.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-631) · [LMX adapter: image.lm2:79491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79491) · [tif_luv.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-962)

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

- [`image\tiff\TIFFAccessTagMethods`](../../docs/core_catalog/bindings/image.lm2#L80932)

  * This provides read/write access to the TIFFTagMethods within the TIFF * structure to application code without giving access to the private * TIFF structure.

  **Call shape [`TIFFAccessTagMethods`](../../docs/core_catalog/bindings/image.lm2#L80932):**

  ```lm2
  image\tiff\libtiff\TIFFAccessTagMethods(input_arg1)
  ```

  **C implementation:** [tif_extension.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-58)

  Source: [tif_extension.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-53) · [tiffio.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-380) · [LMX adapter: image.lm2:80925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80925)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_dca1c65fad6c17d4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldDataType`](../../docs/core_catalog/bindings/image.lm2#L81164)

  **Call shape [`TIFFFieldDataType`](../../docs/core_catalog/bindings/image.lm2#L81164):**

  ```lm2
  image\tiff\libtiff\TIFFFieldDataType(input_arg1)
  ```

  **C implementation:** [tif_dirinfo.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-959)

  Source: [tiffio.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-357) · [LMX adapter: image.lm2:81159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81159) · [tif_dirinfo.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-959)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5b670b232d17c9f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldIsAnonymous`](../../docs/core_catalog/bindings/image.lm2#L81182)

  **Call shape [`TIFFFieldIsAnonymous`](../../docs/core_catalog/bindings/image.lm2#L81182):**

  ```lm2
  image\tiff\libtiff\TIFFFieldIsAnonymous(input_arg1)
  ```

  **C implementation:** [tif_dirinfo.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-967)

  Source: [tiffio.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-367) · [LMX adapter: image.lm2:81177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81177) · [tif_dirinfo.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-967)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_23a61b4e5c0db6ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldName`](../../docs/core_catalog/bindings/image.lm2#L81173)

  **Call shape [`TIFFFieldName`](../../docs/core_catalog/bindings/image.lm2#L81173):**

  ```lm2
  image\tiff\libtiff\TIFFFieldName(input_arg1)
  ```

  **C implementation:** [tif_dirinfo.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-957)

  Source: [tiffio.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-356) · [LMX adapter: image.lm2:81168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81168) · [tif_dirinfo.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-957)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_913e1579e5066dd2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldPassCount`](../../docs/core_catalog/bindings/image.lm2#L81187)

  **Call shape [`TIFFFieldPassCount`](../../docs/core_catalog/bindings/image.lm2#L81187):**

  ```lm2
  image\tiff\libtiff\TIFFFieldPassCount(input_arg1)
  ```

  **C implementation:** [tif_dirinfo.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-961)

  Source: [tiffio.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-358) · [LMX adapter: image.lm2:81177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81177) · [tif_dirinfo.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-961)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8489bb758c25b9d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldSetGetCountSize`](../../docs/core_catalog/bindings/image.lm2#L81199)

  Return size of count parameter of TIFFSetField() and TIFFGetField() and also if it is required: 0=none, 2=uint16_t, 4=uint32_t

  **Call shape [`TIFFFieldSetGetCountSize`](../../docs/core_catalog/bindings/image.lm2#L81199):**

  ```lm2
  image\tiff\libtiff\TIFFFieldSetGetCountSize(input_arg1)
  ```

  **C implementation:** [tif_dirinfo.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-815)

  Source: [tif_dirinfo.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-811) · [tiffio.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-364) · [LMX adapter: image.lm2:81177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81177)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5230f1cf4da420d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldSetGetSize`](../../docs/core_catalog/bindings/image.lm2#L81207)

  Return internal storage size of TIFFSetGetFieldType in bytes. TIFFSetField() and TIFFGetField() have to provide the parameter accordingly. Replaces internal functions _TIFFDataSize() and _TIFFSetGetFieldSize() with now extern available function TIFFFieldSetGetSize().

  **Call shape [`TIFFFieldSetGetSize`](../../docs/core_catalog/bindings/image.lm2#L81207):**

  ```lm2
  image\tiff\libtiff\TIFFFieldSetGetSize(input_arg1)
  ```

  **C implementation:** [tif_dirinfo.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-731)

  Source: [tif_dirinfo.c:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-725) · [tiffio.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-362) · [LMX adapter: image.lm2:81177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81177)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e14f409ed493cebb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldTag`](../../docs/core_catalog/bindings/image.lm2#L81221)

  **Call shape [`TIFFFieldTag`](../../docs/core_catalog/bindings/image.lm2#L81221):**

  ```lm2
  image\tiff\libtiff\TIFFFieldTag(input_arg1)
  ```

  **C implementation:** [tif_dirinfo.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-955)

  Source: [tiffio.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-355) · [LMX adapter: image.lm2:81216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81216) · [tif_dirinfo.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-955)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_a32cf226c4f86d2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldWithName`](../../docs/core_catalog/bindings/image.lm2#L79786)

  **Call shape [`TIFFFieldWithName`](../../docs/core_catalog/bindings/image.lm2#L79786):**

  ```lm2
  image\tiff\libtiff\TIFFFieldWithName(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_dirinfo.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-944)

  Source: [tiffio.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-353) · [LMX adapter: image.lm2:79779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79779) · [tif_dirinfo.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-944)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2fc87dccb6479729).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldWithTag`](../../docs/core_catalog/bindings/image.lm2#L80082)

  **Call shape [`TIFFFieldWithTag`](../../docs/core_catalog/bindings/image.lm2#L80082):**

  ```lm2
  image\tiff\libtiff\TIFFFieldWithTag(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_dirinfo.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-933)

  Source: [tiffio.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-352) · [LMX adapter: image.lm2:80075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80075) · [tif_dirinfo.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-933)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_1945b6f1842bfd18).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFindField`](../../docs/core_catalog/bindings/image.lm2#L80187)

  **Call shape [`TIFFFindField`](../../docs/core_catalog/bindings/image.lm2#L80187):**

  ```lm2
  image\tiff\libtiff\TIFFFindField(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [tif_dirinfo.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-881)

  Source: [tiffio.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-351) · [LMX adapter: image.lm2:80178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80178) · [tif_dirinfo.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-881)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_bf185ab1a2612a30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetField`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2b008a5394fb44b1)

  **Call form `TIFFGetField`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_dir.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1607)

  Source: [tiffio.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-388) · [LMX description: knowledge_extra_libtiff.lmx:123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-123)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2b008a5394fb44b1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetFieldDefaulted`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b4fcd502ccb905ce)

  **Call form `TIFFGetFieldDefaulted`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_aux.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=en#line-477)

  Source: [tiffio.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-390) · [LMX description: knowledge_extra_libtiff.lmx:124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-124)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b4fcd502ccb905ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetTagListCount`](../../docs/core_catalog/bindings/image.lm2#L80859)

  * Stuff, related to tag handling and creating custom tags.

  **Call shape [`TIFFGetTagListCount`](../../docs/core_catalog/bindings/image.lm2#L80859):**

  ```lm2
  image\tiff\libtiff\TIFFGetTagListCount(input_arg1)
  ```

  <a id="worked-capi_1b9d32b0a518e2f2"></a>
  **LMX example · `TIFFGetTagListCount`**

  Compare the result of `TIFFGetTagListCount` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := image\tiff\libtiff\TIFFGetTagListCount(inputTIFF1)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  TIFF Library.

  Various routines support external extension of the tag set, and other
  application extension capabilities.

  </details>

  **C implementation:** [tif_extension.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-34)

  Source: [tif_extension.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-25) · [tiffio.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-335) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_1b9d32b0a518e2f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetTagListEntry`](../../docs/core_catalog/bindings/image.lm2#L79817)

  **Call shape [`TIFFGetTagListEntry`](../../docs/core_catalog/bindings/image.lm2#L79817):**

  ```lm2
  image\tiff\libtiff\TIFFGetTagListEntry(input_arg1 input_tag_index)
  ```

  **C implementation:** [tif_extension.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-42)

  Source: [tiffio.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-339) · [LMX adapter: image.lm2:79810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79810) · [tif_extension.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_6e8a6abc74f90ea2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFMergeFieldInfo`](../../docs/core_catalog/bindings/image.lm2#L79751)

  **Call shape [`TIFFMergeFieldInfo`](../../docs/core_catalog/bindings/image.lm2#L79751):**

  ```lm2
  image\tiff\libtiff\TIFFMergeFieldInfo(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [tif_dirinfo.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-1244)

  Source: [tiffio.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-666) · [LMX adapter: image.lm2:79742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79742) · [tif_dirinfo.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-1244)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ecc289faeb7dc23e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetWarnAboutUnknownTags`](../../docs/core_catalog/bindings/image.lm2#L79634)

  Whether a warning should be emitted when encountering a unknown tag. Default is FALSE since libtiff 4.7.1

  **Call shape [`TIFFOpenOptionsSetWarnAboutUnknownTags`](../../docs/core_catalog/bindings/image.lm2#L79634):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetWarnAboutUnknownTags(input_opts input_warn_about_unknown_tags)
  ```

  **C implementation:** [tif_open.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-115)

  Source: [tif_open.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-112) · [tiffio.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-526) · [LMX adapter: image.lm2:79627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79627)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_a6bef27d58dc8fcf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetField`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ab3690704a5f8f8a)

  **Call form `TIFFSetField`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_dir.c:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1167)

  Source: [tiffio.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-453) · [LMX description: knowledge_extra_libtiff.lmx:207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-207) · [tif_dir.c:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1167)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ab3690704a5f8f8a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetTagExtender`](../../docs/core_catalog/bindings/image.lm2#L79200)

  **Call shape [`TIFFSetTagExtender`](../../docs/core_catalog/bindings/image.lm2#L79200):**

  ```lm2
  image\tiff\libtiff\TIFFSetTagExtender(input_arg1)
  ```

  **C implementation:** [tif_dir.c:1716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1716)

  Source: [tiffio.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-556) · [LMX adapter: image.lm2:79195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79195) · [tif_dir.c:1716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1716)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0e36a2e402132539).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFUnsetField`](../../docs/core_catalog/bindings/image.lm2#L80071)

  Clear the contents of the field in the internal structure.

  **Call shape [`TIFFUnsetField`](../../docs/core_catalog/bindings/image.lm2#L80071):**

  ```lm2
  image\tiff\libtiff\TIFFUnsetField(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_dir.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1181)

  Source: [tif_dir.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1178) · [tiffio.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-455) · [LMX adapter: image.lm2:80063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80063)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_80116722000e87e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVGetField`](../../docs/core_catalog/bindings/image.lm2#L80519)

  Like TIFFGetField, but taking a varargs parameter list. This routine is useful for building higher-level interfaces on top of the library.

  **Call shape [`TIFFVGetField`](../../docs/core_catalog/bindings/image.lm2#L80519):**

  ```lm2
  image\tiff\libtiff\TIFFVGetField(input_tif input_tag input_ap)
  ```

  **C implementation:** [tif_dir.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1624)

  Source: [tif_dir.c:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1618) · [tiffio.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-389) · [LMX adapter: image.lm2:80508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80508)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_6e9f2e354f94add4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVGetFieldDefaulted`](../../docs/core_catalog/bindings/image.lm2#L80527)

  Like TIFFGetField, but return any default value if the tag is not present in the directory.

  **Call shape [`TIFFVGetFieldDefaulted`](../../docs/core_catalog/bindings/image.lm2#L80527):**

  ```lm2
  image\tiff\libtiff\TIFFVGetFieldDefaulted(input_tif input_tag input_ap)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NB:	We use the value in the directory, rather than
  explicit values so that defaults exist only one
  place in the library -- in TIFFDefaultDirectory.

  </details>

  **C implementation:** [tif_aux.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=en#line-308)

  Source: [tif_aux.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=en#line-300) · [tiffio.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-391) · [LMX adapter: image.lm2:80508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80508)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c10f304ef092d5dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVSetField`](../../docs/core_catalog/bindings/image.lm2#L80504)

  Like TIFFSetField, but taking a varargs parameter list. This routine is useful for building higher-level interfaces on top of the library.

  **Call shape [`TIFFVSetField`](../../docs/core_catalog/bindings/image.lm2#L80504):**

  ```lm2
  image\tiff\libtiff\TIFFVSetField(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [tif_dir.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1226)

  Source: [tif_dir.c:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1220) · [tiffio.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-454) · [LMX adapter: image.lm2:80493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80493)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e0de4c18a277a747).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldReadCount`](../../docs/core_catalog/bindings/image.lm2#L81192)

  **Call shape [`TIFFFieldReadCount`](../../docs/core_catalog/bindings/image.lm2#L81192):**

  ```lm2
  image\tiff\libtiff\TIFFFieldReadCount(input_arg1)
  ```

  **C implementation:** [tif_dirinfo.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-963)

  Source: [tiffio.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-359) · [LMX adapter: image.lm2:81177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81177) · [tif_dirinfo.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-963)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0c2100868675643c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldWriteCount`](../../docs/core_catalog/bindings/image.lm2#L81212)

  **Call shape [`TIFFFieldWriteCount`](../../docs/core_catalog/bindings/image.lm2#L81212):**

  ```lm2
  image\tiff\libtiff\TIFFFieldWriteCount(input_arg1)
  ```

  **C implementation:** [tif_dirinfo.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-965)

  Source: [tiffio.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-360) · [LMX adapter: image.lm2:81177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81177) · [tif_dirinfo.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-965)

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

- [`image\tiff\TIFFCheckpointDirectory`](../../docs/core_catalog/bindings/image.lm2#L80807)

  Similar to TIFFWriteDirectory(), writes the directory out but leaves all data structures in memory so that it can be written again. This will make a partially written TIFF file readable before it is successfully completed/closed.

  **Call shape [`TIFFCheckpointDirectory`](../../docs/core_catalog/bindings/image.lm2#L80807):**

  ```lm2
  image\tiff\libtiff\TIFFCheckpointDirectory(input_arg1)
  ```

  **C implementation:** [tif_dirwrite.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-292)

  Source: [tif_dirwrite.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-286) · [tiffio.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-458) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5ee4b887845d9bf6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCreateCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L79951)

  **Call shape [`TIFFCreateCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L79951):**

  ```lm2
  image\tiff\libtiff\TIFFCreateCustomDirectory(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_dir.c:1742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1742)

  Source: [tiffio.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-446) · [LMX adapter: image.lm2:79944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79944) · [tif_dir.c:1742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1742)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_6bf1c0aec1268038).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCreateDirectory`](../../docs/core_catalog/bindings/image.lm2#L80813)

  Setup for a new directory. Should we automatically call TIFFWriteDirectory() if the current one is dirty?

  **Call shape [`TIFFCreateDirectory`](../../docs/core_catalog/bindings/image.lm2#L80813):**

  ```lm2
  image\tiff\libtiff\TIFFCreateDirectory(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The newly created directory will not exist on the file till
  TIFFWriteDirectory(), TIFFFlush() or TIFFClose() is called.

  </details>

  **C implementation:** [tif_dir.c:1730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1730)

  Source: [tif_dir.c:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1723) · [tiffio.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-445) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_23b071c619d9eab0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCreateEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L80818)

  **Call shape [`TIFFCreateEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L80818):**

  ```lm2
  image\tiff\libtiff\TIFFCreateEXIFDirectory(input_arg1)
  ```

  **C implementation:** [tif_dir.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1767)

  Source: [tiffio.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-447) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_dir.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1767)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5a11271476b2fbd4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCreateGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L80824)

  Creates the EXIF GPS custom directory

  **Call shape [`TIFFCreateGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L80824):**

  ```lm2
  image\tiff\libtiff\TIFFCreateGPSDirectory(input_arg1)
  ```

  **C implementation:** [tif_dir.c:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1777)

  Source: [tif_dir.c:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1774) · [tiffio.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-448) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_38b3ee78405a08cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentDirOffset`](../../docs/core_catalog/bindings/image.lm2#L80996)

  Return file offset of the current directory.

  **Call shape [`TIFFCurrentDirOffset`](../../docs/core_catalog/bindings/image.lm2#L80996):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentDirOffset(input_arg1)
  ```

  **C implementation:** [tif_dir.c:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2260)

  Source: [tif_dir.c:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2257) · [tiffio.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-437) · [LMX adapter: image.lm2:80990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80990)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_20a04f8ee4e0230f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentDirectory`](../../docs/core_catalog/bindings/image.lm2#L80942)

  Return index of the current directory.

  **Call shape [`TIFFCurrentDirectory`](../../docs/core_catalog/bindings/image.lm2#L80942):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentDirectory(input_arg1)
  ```

  **C implementation:** [tif_open.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-876)

  Source: [tif_open.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-873) · [tiffio.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-435) · [LMX adapter: image.lm2:80936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80936)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_868688993e9bc2fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFreeDirectory`](../../docs/core_catalog/bindings/image.lm2#L81005)

  Release storage associated with a directory.

  **Call shape [`TIFFFreeDirectory`](../../docs/core_catalog/bindings/image.lm2#L81005):**

  ```lm2
  image\tiff\libtiff\TIFFFreeDirectory(input_arg1)
  ```

  **C implementation:** [tif_dir.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1659)

  Source: [tif_dir.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1656) · [tiffio.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-444) · [LMX adapter: image.lm2:81000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81000)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8689ece2a64e6379).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetStrileOffset`](../../docs/core_catalog/bindings/image.lm2#L80150)

  Return the value of the TileOffsets/StripOffsets array for the specified tile/strile

  **Call shape [`TIFFGetStrileOffset`](../../docs/core_catalog/bindings/image.lm2#L80150):**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileOffset(input_tif input_strile)
  ```

  <a id="worked-capi_7875a8ce1a075a56"></a>
  **LMX example · `TIFFGetStrileOffset`**

  Compare the result of `TIFFGetStrileOffset` with a reference value `expected` of the same type.

  ```lm2
  uint64_t: observed := image\tiff\libtiff\TIFFGetStrileOffset(tif strile)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [tif_dirread.c:8507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8507)

  Source: [tif_dirread.c:8505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8505) · [tiffio.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-605) · [LMX adapter: image.lm2:80135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80135)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_7875a8ce1a075a56).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetStrileOffsetWithErr`](../../docs/core_catalog/bindings/image.lm2#L80337)

  Return the value of the TileOffsets/StripOffsets array for the specified tile/strile

  **Call shape [`TIFFGetStrileOffsetWithErr`](../../docs/core_catalog/bindings/image.lm2#L80337):**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileOffsetWithErr(input_tif input_strile input_pbErr)
  ```

  **C implementation:** [tif_dirread.c:8514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8514)

  Source: [tif_dirread.c:8512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8512) · [tiffio.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-607) · [LMX adapter: image.lm2:80319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80319)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b4d8378c3f655c3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFLastDirectory`](../../docs/core_catalog/bindings/image.lm2#L80901)

  Return an indication of whether or not we are at the last directory in the file.

  **Call shape [`TIFFLastDirectory`](../../docs/core_catalog/bindings/image.lm2#L80901):**

  ```lm2
  image\tiff\libtiff\TIFFLastDirectory(input_arg1)
  ```

  **C implementation:** [tif_dir.c:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2266)

  Source: [tif_dir.c:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2262) · [tiffio.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-449) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_86ece1600e0f5b9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFPrintDirectory`](../../docs/core_catalog/bindings/image.lm2#L79847)

  Print the contents of the current directory to the specified stdio file stream.

  **Call shape [`TIFFPrintDirectory`](../../docs/core_catalog/bindings/image.lm2#L79847):**

  ```lm2
  image\tiff\libtiff\TIFFPrintDirectory(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [tif_print.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_print.c&lang=en#line-248)

  Source: [tif_print.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_print.c&lang=en#line-244) · [tiffio.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-474) · [LMX adapter: image.lm2:79838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79838)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f9e78e8d853eec90).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetDirectory`](../../docs/core_catalog/bindings/image.lm2#L79990)

  Set the n-th directory as the current directory. NB: Directories are numbered starting at 0.

  **Call shape [`TIFFSetDirectory`](../../docs/core_catalog/bindings/image.lm2#L79990):**

  ```lm2
  image\tiff\libtiff\TIFFSetDirectory(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_dir.c:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2094)

  Source: [tif_dir.c:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2090) · [tiffio.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-450) · [LMX adapter: image.lm2:79982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79982)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ab883e94cc4792b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetSubDirectory`](../../docs/core_catalog/bindings/image.lm2#L80541)

  Set the current directory to be the directory located at the specified file offset. This interface is used mainly to access directories linked with the SubIFD tag (e.g. thumbnail images).

  **Call shape [`TIFFSetSubDirectory`](../../docs/core_catalog/bindings/image.lm2#L80541):**

  ```lm2
  image\tiff\libtiff\TIFFSetSubDirectory(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_dir.c:2190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2190)

  Source: [tif_dir.c:2184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2184) · [tiffio.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-451) · [LMX adapter: image.lm2:80532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80532)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f7611985755f4d20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFUnlinkDirectory`](../../docs/core_catalog/bindings/image.lm2#L79998)

  Unlink the specified directory from the directory chain.

  **Call shape [`TIFFUnlinkDirectory`](../../docs/core_catalog/bindings/image.lm2#L79998):**

  ```lm2
  image\tiff\libtiff\TIFFUnlinkDirectory(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unlink the specified directory from the directory chain.

  Note: First directory starts with number dirn=1. This is different to TIFFSetDirectory() where the first directory starts with zero.

  </details>

  **C implementation:** [tif_dir.c:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2274)

  Source: [tif_dir.c:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2268) · [tiffio.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-452) · [LMX adapter: image.lm2:79982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79982)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8eda840c1ac7f599).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-directories-striles"></a>
### Strip and tile tables

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `strile`, `pbErr` | Strip/tile index and output error flag when reading its size. Defer/Force controls when this TIFF’s tables are written. |

- [`image\tiff\TIFFDeferStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L80833)

  This is an advanced writing function that must be used in a particular sequence, and generally together with TIFFForceStrileArrayWriting(), to make its intended effect. Its aim is to modify the location where the [Strip/Tile][Offsets/ByteCounts] arrays are located in the file. More precisely, when TIFFWriteCheck() will be called, the tag entries for those arrays will be written with type = count = offset = 0 as a temporary value.

  **Call shape [`TIFFDeferStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L80833):**

  ```lm2
  image\tiff\libtiff\TIFFDeferStrileArrayWriting(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Its effect is only valid for the current directory, and before
  TIFFWriteDirectory() is first called, and  will be reset when
  changing directory.

  The typical sequence of calls is:
  TIFFOpen()
  [ TIFFCreateDirectory(tif) ]
  Set fields with calls to TIFFSetField(tif, ...)
  TIFFDeferStrileArrayWriting(tif)
  TIFFWriteCheck(tif, ...)
  TIFFWriteDirectory(tif)
  ... potentially create other directories and come back to the above directory
  TIFFForceStrileArrayWriting(tif): emit the arrays at the end of file

  Returns 1 in case of success, 0 otherwise.

  </details>

  **C implementation:** [tif_dirwrite.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-268)

  Source: [tif_dirwrite.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-243) · [tiffio.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-460) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_3f451298305ee3fb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFForceStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L80847)

  This is an advanced writing function that must be used in a particular sequence, and together with TIFFDeferStrileArrayWriting(), to make its intended effect. Its aim is to force the writing of the [Strip/Tile][Offsets/ByteCounts] arrays at the end of the file, when they have not yet been rewritten.

  **Call shape [`TIFFForceStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L80847):**

  ```lm2
  image\tiff\libtiff\TIFFForceStrileArrayWriting(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The typical sequence of calls is:
  TIFFOpen()
  [ TIFFCreateDirectory(tif) ]
  Set fields with calls to TIFFSetField(tif, ...)
  TIFFDeferStrileArrayWriting(tif)
  TIFFWriteCheck(tif, ...)
  TIFFWriteDirectory(tif)
  ... potentially create other directories and come back to the above directory
  TIFFForceStrileArrayWriting(tif)

  Returns 1 in case of success, 0 otherwise.

  </details>

  **C implementation:** [tif_flush.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-76)

  Source: [tif_flush.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-57) · [tiffio.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-461) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b15fa1d0e83e876a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetStrileByteCount`](../../docs/core_catalog/bindings/image.lm2#L80143)

  Return the value of the TileByteCounts/StripByteCounts array for the specified tile/strile

  **Call shape [`TIFFGetStrileByteCount`](../../docs/core_catalog/bindings/image.lm2#L80143):**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileByteCount(input_tif input_strile)
  ```

  <a id="worked-capi_415a7315472816f7"></a>
  **LMX example · `TIFFGetStrileByteCount`**

  Compare the result of `TIFFGetStrileByteCount` with a threshold of 16, including the boundary.

  ```lm2
  uint64_t: measured := image\tiff\libtiff\TIFFGetStrileByteCount(tif strile)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [tif_dirread.c:8524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8524)

  Source: [tif_dirread.c:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8522) · [tiffio.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-606) · [LMX adapter: image.lm2:80135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80135)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_415a7315472816f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetStrileByteCountWithErr`](../../docs/core_catalog/bindings/image.lm2#L80329)

  Return the value of the TileByteCounts/StripByteCounts array for the specified tile/strile

  **Call shape [`TIFFGetStrileByteCountWithErr`](../../docs/core_catalog/bindings/image.lm2#L80329):**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileByteCountWithErr(input_tif input_strile input_pbErr)
  ```

  **C implementation:** [tif_dirread.c:8531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8531)

  Source: [tif_dirread.c:8529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8529) · [tiffio.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-609) · [LMX adapter: image.lm2:80319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80319)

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

- [`image\tiff\TIFFCheckTile`](../../docs/core_catalog/bindings/image.lm2#L80472)

  Check an (x,y,z,s) coordinate against the image bounds.

  **Call shape [`TIFFCheckTile`](../../docs/core_catalog/bindings/image.lm2#L80472):**

  ```lm2
  image\tiff\libtiff\TIFFCheckTile(input_tif input_x input_y input_z input_s)
  ```

  **C implementation:** [tif_tile.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-109)

  Source: [tif_tile.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-105) · [tiffio.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-559) · [LMX adapter: image.lm2:80460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80460)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_d7d9a70488e0fc69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFComputeStrip`](../../docs/core_catalog/bindings/image.lm2#L80385)

  Compute which strip a (row,sample) value is in.

  **Call shape [`TIFFComputeStrip`](../../docs/core_catalog/bindings/image.lm2#L80385):**

  ```lm2
  image\tiff\libtiff\TIFFComputeStrip(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [tif_strip.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-35)

  Source: [tif_strip.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-32) · [tiffio.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-566) · [LMX adapter: image.lm2:80375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80375)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_843d1824801f5d1f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFComputeTile`](../../docs/core_catalog/bindings/image.lm2#L80488)

  Compute which tile an (x,y,z,s) value is in.

  **Call shape [`TIFFComputeTile`](../../docs/core_catalog/bindings/image.lm2#L80488):**

  ```lm2
  image\tiff\libtiff\TIFFComputeTile(input_tif input_x input_y input_z input_s)
  ```

  **C implementation:** [tif_tile.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-35)

  Source: [tif_tile.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-32) · [tiffio.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-557) · [LMX adapter: image.lm2:80476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80476)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e7ff8f0f575ff3c8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentRow`](../../docs/core_catalog/bindings/image.lm2#L80968)

  Return current row being read/written.

  **Call shape [`TIFFCurrentRow`](../../docs/core_catalog/bindings/image.lm2#L80968):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentRow(input_arg1)
  ```

  **C implementation:** [tif_open.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-871)

  Source: [tif_open.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-868) · [tiffio.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-434) · [LMX adapter: image.lm2:80962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80962)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_7887e78c9af88c88).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentStrip`](../../docs/core_catalog/bindings/image.lm2#L80974)

  Return current strip.

  **Call shape [`TIFFCurrentStrip`](../../docs/core_catalog/bindings/image.lm2#L80974):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentStrip(input_arg1)
  ```

  **C implementation:** [tif_open.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-881)

  Source: [tif_open.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-878) · [tiffio.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-438) · [LMX adapter: image.lm2:80962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80962)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_30d158839436359e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentTile`](../../docs/core_catalog/bindings/image.lm2#L81067)

  Return current tile.

  **Call shape [`TIFFCurrentTile`](../../docs/core_catalog/bindings/image.lm2#L81067):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentTile(input_tif)
  ```

  **C implementation:** [tif_open.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-886)

  Source: [tif_open.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-883) · [tiffio.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-439) · [LMX adapter: image.lm2:81061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81061)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_271b4d4a42e5ff5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFDefaultStripSize`](../../docs/core_catalog/bindings/image.lm2#L80131)

  Compute a default strip size based on the image characteristics and a requested value. If the request is <1 then we choose a strip size according to certain heuristics.

  **Call shape [`TIFFDefaultStripSize`](../../docs/core_catalog/bindings/image.lm2#L80131):**

  ```lm2
  image\tiff\libtiff\TIFFDefaultStripSize(input_tif input_request)
  ```

  **C implementation:** [tif_strip.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-252)

  Source: [tif_strip.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-246) · [tiffio.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-413) · [LMX adapter: image.lm2:80122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80122)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_7f9680242e78a362).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFDefaultTileSize`](../../docs/core_catalog/bindings/image.lm2#L79965)

  Compute a default tile size based on the image characteristics and a requested value. If a request is <1 then we choose a size according to certain heuristics.

  **Call shape [`TIFFDefaultTileSize`](../../docs/core_catalog/bindings/image.lm2#L79965):**

  ```lm2
  image\tiff\libtiff\TIFFDefaultTileSize(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [tif_tile.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-260)

  Source: [tif_tile.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-254) · [tiffio.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-414) · [LMX adapter: image.lm2:79956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79956)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b1cf2f88c39b7d4e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetSizeProc`](../../docs/core_catalog/bindings/image.lm2#L80775)

  Return pointer to file size requesting method.

  **Call shape [`TIFFGetSizeProc`](../../docs/core_catalog/bindings/image.lm2#L80775):**

  ```lm2
  image\tiff\libtiff\TIFFGetSizeProc(input_arg1)
  ```

  **C implementation:** [tif_open.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-939)

  Source: [tif_open.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-936) · [tiffio.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-431) · [LMX adapter: image.lm2:80769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80769)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_792bd1bd025a65c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFNumberOfDirectories`](../../docs/core_catalog/bindings/image.lm2#L80948)

  Count the number of directories in a file.

  **Call shape [`TIFFNumberOfDirectories`](../../docs/core_catalog/bindings/image.lm2#L80948):**

  ```lm2
  image\tiff\libtiff\TIFFNumberOfDirectories(input_arg1)
  ```

  **C implementation:** [tif_dir.c:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2069)

  Source: [tif_dir.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2066) · [tiffio.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-436) · [LMX adapter: image.lm2:80936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80936)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c3255f8fc70ac1b8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFNumberOfStrips`](../../docs/core_catalog/bindings/image.lm2#L80980)

  Compute how many strips are in an image.

  **Call shape [`TIFFNumberOfStrips`](../../docs/core_catalog/bindings/image.lm2#L80980):**

  ```lm2
  image\tiff\libtiff\TIFFNumberOfStrips(input_arg1)
  ```

  **C implementation:** [tif_strip.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-76)

  Source: [tif_strip.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-73) · [tiffio.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-567) · [LMX adapter: image.lm2:80962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80962)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_d4b9df1ecb67ba36).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFNumberOfTiles`](../../docs/core_catalog/bindings/image.lm2#L80986)

  Compute how many tiles are in an image.

  **Call shape [`TIFFNumberOfTiles`](../../docs/core_catalog/bindings/image.lm2#L80986):**

  ```lm2
  image\tiff\libtiff\TIFFNumberOfTiles(input_arg1)
  ```

  **C implementation:** [tif_tile.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-146)

  Source: [tif_tile.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-143) · [tiffio.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-561) · [LMX adapter: image.lm2:80962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80962)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_fe0f060a176adfa4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRawStripSize`](../../docs/core_catalog/bindings/image.lm2#L80161)

  **Call shape [`TIFFRawStripSize`](../../docs/core_catalog/bindings/image.lm2#L80161):**

  ```lm2
  image\tiff\libtiff\TIFFRawStripSize(input_tif input_strip)
  ```

  **C implementation:** [tif_strip.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-202)

  Source: [tiffio.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-404) · [LMX adapter: image.lm2:80154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80154)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_3eac30a68537a58c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRawStripSize64`](../../docs/core_catalog/bindings/image.lm2#L80173)

  Compute the # bytes in a raw strip.

  **Call shape [`TIFFRawStripSize64`](../../docs/core_catalog/bindings/image.lm2#L80173):**

  ```lm2
  image\tiff\libtiff\TIFFRawStripSize64(input_tif input_strip)
  ```

  **C implementation:** [tif_strip.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-187)

  Source: [tif_strip.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-184) · [tiffio.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-403) · [LMX adapter: image.lm2:80165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80165)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_953253e1220d3ca5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L81042)

  **Call shape [`TIFFScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L81042):**

  ```lm2
  image\tiff\libtiff\TIFFScanlineSize(input_tif)
  ```

  **C implementation:** [tif_strip.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-377)

  Source: [tiffio.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-398) · [LMX adapter: image.lm2:81032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81032)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_041f379714864404).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L81092)

  Return the number of bytes to read/write in a call to one of the scanline-oriented i/o routines. Note that this number may be 1/samples-per-pixel if data is stored as separate planes. The ScanlineSize in case of YCbCrSubsampling is defined as the strip size divided by the strip height, i.e. the size of a pack of vertical subsampling lines divided by vertical subsampling. It should thus make sense when multiplied by a multiple of vertical subsampling.

  **Call shape [`TIFFScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L81092):**

  ```lm2
  image\tiff\libtiff\TIFFScanlineSize64(input_tif)
  ```

  **C implementation:** [tif_strip.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-291)

  Source: [tif_strip.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-281) · [tiffio.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-397) · [LMX adapter: image.lm2:81071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81071)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_1a6ec3c9113a2c9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetupStrips`](../../docs/core_catalog/bindings/image.lm2#L80914)

  **Call shape [`TIFFSetupStrips`](../../docs/core_catalog/bindings/image.lm2#L80914):**

  ```lm2
  image\tiff\libtiff\TIFFSetupStrips(input_arg1)
  ```

  **C implementation:** [tif_write.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-587)

  Source: [tiffio.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-442) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0a27f26c3b2c3576).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFStripSize`](../../docs/core_catalog/bindings/image.lm2#L81047)

  **Call shape [`TIFFStripSize`](../../docs/core_catalog/bindings/image.lm2#L81047):**

  ```lm2
  image\tiff\libtiff\TIFFStripSize(input_tif)
  ```

  **C implementation:** [tif_strip.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-238)

  Source: [tiffio.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-402) · [LMX adapter: image.lm2:81032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81032)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_41e4d8a19c0c0dc0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFStripSize64`](../../docs/core_catalog/bindings/image.lm2#L81098)

  Compute the # bytes in a (row-aligned) strip.

  **Call shape [`TIFFStripSize64`](../../docs/core_catalog/bindings/image.lm2#L81098):**

  ```lm2
  image\tiff\libtiff\TIFFStripSize64(input_tif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that if RowsPerStrip is larger than the
  recorded ImageLength, then the strip size is
  truncated to reflect the actual space required
  to hold the strip.

  </details>

  **C implementation:** [tif_strip.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-230)

  Source: [tif_strip.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-222) · [tiffio.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-401) · [LMX adapter: image.lm2:81071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81071)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_aae128034e23d557).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFTileRowSize`](../../docs/core_catalog/bindings/image.lm2#L81052)

  **Call shape [`TIFFTileRowSize`](../../docs/core_catalog/bindings/image.lm2#L81052):**

  ```lm2
  image\tiff\libtiff\TIFFTileRowSize(input_tif)
  ```

  **C implementation:** [tif_tile.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-215)

  Source: [tiffio.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-408) · [LMX adapter: image.lm2:81032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81032)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8b7337419c298b30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFTileRowSize64`](../../docs/core_catalog/bindings/image.lm2#L81104)

  Compute the # bytes in each row of a tile.

  **Call shape [`TIFFTileRowSize64`](../../docs/core_catalog/bindings/image.lm2#L81104):**

  ```lm2
  image\tiff\libtiff\TIFFTileRowSize64(input_tif)
  ```

  **C implementation:** [tif_tile.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-178)

  Source: [tif_tile.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-175) · [tiffio.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-407) · [LMX adapter: image.lm2:81071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81071)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8196b5263367e9b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFTileSize`](../../docs/core_catalog/bindings/image.lm2#L81057)

  **Call shape [`TIFFTileSize`](../../docs/core_catalog/bindings/image.lm2#L81057):**

  ```lm2
  image\tiff\libtiff\TIFFTileSize(input_tif)
  ```

  **C implementation:** [tif_tile.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-246)

  Source: [tiffio.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-410) · [LMX adapter: image.lm2:81032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81032)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f3d03e38144f0933).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFTileSize64`](../../docs/core_catalog/bindings/image.lm2#L81110)

  Compute the # bytes in a row-aligned tile.

  **Call shape [`TIFFTileSize64`](../../docs/core_catalog/bindings/image.lm2#L81110):**

  ```lm2
  image\tiff\libtiff\TIFFTileSize64(input_tif)
  ```

  <a id="worked-capi_1f5dab2d7c1602eb"></a>
  **LMX example · `TIFFTileSize64`**

  Compare the result of `TIFFTileSize64` with a threshold of 16, including the boundary.

  ```lm2
  uint64_t: measured := image\tiff\libtiff\TIFFTileSize64(tif)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [tif_tile.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-242)

  Source: [tif_tile.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-239) · [tiffio.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-409) · [LMX adapter: image.lm2:81071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81071)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_1f5dab2d7c1602eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVStripSize`](../../docs/core_catalog/bindings/image.lm2#L80093)

  **Call shape [`TIFFVStripSize`](../../docs/core_catalog/bindings/image.lm2#L80093):**

  ```lm2
  image\tiff\libtiff\TIFFVStripSize(input_tif input_nrows)
  ```

  **C implementation:** [tif_strip.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-176)

  Source: [tiffio.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-406) · [LMX adapter: image.lm2:80086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80086)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_58e8ca0381008125).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVStripSize64`](../../docs/core_catalog/bindings/image.lm2#L80111)

  Compute the # bytes in a variable height, row-aligned strip.

  **Call shape [`TIFFVStripSize64`](../../docs/core_catalog/bindings/image.lm2#L80111):**

  ```lm2
  image\tiff\libtiff\TIFFVStripSize64(input_tif input_nrows)
  ```

  **C implementation:** [tif_strip.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-171)

  Source: [tif_strip.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-168) · [tiffio.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-405) · [LMX adapter: image.lm2:80103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80103)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ca5bede6ba017b51).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVTileSize`](../../docs/core_catalog/bindings/image.lm2#L80099)

  **Call shape [`TIFFVTileSize`](../../docs/core_catalog/bindings/image.lm2#L80099):**

  ```lm2
  image\tiff\libtiff\TIFFVTileSize(input_tif input_nrows)
  ```

  **C implementation:** [tif_tile.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-231)

  Source: [tiffio.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-412) · [LMX adapter: image.lm2:80086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80086)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c80a3d2af5e14b65).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVTileSize64`](../../docs/core_catalog/bindings/image.lm2#L80118)

  Compute the # bytes in a variable length, row-aligned tile.

  **Call shape [`TIFFVTileSize64`](../../docs/core_catalog/bindings/image.lm2#L80118):**

  ```lm2
  image\tiff\libtiff\TIFFVTileSize64(input_tif input_nrows)
  ```

  **C implementation:** [tif_tile.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-226)

  Source: [tif_tile.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-223) · [tiffio.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-411) · [LMX adapter: image.lm2:80103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80103)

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

- [`image\tiff\TIFFCIELabToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L79578)

  Allocate conversion state structures and make look_up tables for the Yr,Yb,Yg <=> r,g,b conversions.

  **Call shape [`TIFFCIELabToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L79578):**

  ```lm2
  image\tiff\libtiff\TIFFCIELabToRGBInit(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [tif_color.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-135)

  Source: [tif_color.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-131) · [tiffio.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-637) · [LMX adapter: image.lm2:79568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79568)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2a83eef3b8fde6e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCIELabToXYZ`](../../docs/core_catalog/bindings/image.lm2#L79597)

  Convert color value from the CIE L*a*b* 1976 space to CIE XYZ.

  **Call shape [`TIFFCIELabToXYZ`](../../docs/core_catalog/bindings/image.lm2#L79597):**

  ```lm2
  image\tiff\libtiff\TIFFCIELabToXYZ(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **C implementation:** [tif_color.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-43)

  Source: [tif_color.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-40) · [tiffio.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-639) · [LMX adapter: image.lm2:79583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79583)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_600338a7ca3e5721).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRGBAImageBegin`](../../docs/core_catalog/bindings/image.lm2#L79678)

  **Call shape [`TIFFRGBAImageBegin`](../../docs/core_catalog/bindings/image.lm2#L79678):**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageBegin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [tif_getimage.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-311)

  Source: [tiffio.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-491) · [LMX adapter: image.lm2:79667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79667) · [tif_getimage.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-311)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_42836e305fd73d7b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRGBAImageEnd`](../../docs/core_catalog/bindings/image.lm2#L81154)

  **Call shape [`TIFFRGBAImageEnd`](../../docs/core_catalog/bindings/image.lm2#L81154):**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageEnd(input_arg1)
  ```

  **C implementation:** [tif_getimage.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-254)

  Source: [tiffio.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-494) · [LMX adapter: image.lm2:81150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81150) · [tif_getimage.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-254)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2372a73a4af01b09).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRGBAImageGet`](../../docs/core_catalog/bindings/image.lm2#L79693)

  **Call shape [`TIFFRGBAImageGet`](../../docs/core_catalog/bindings/image.lm2#L79693):**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageGet(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [tif_getimage.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-590)

  Source: [tiffio.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-492) · [LMX adapter: image.lm2:79683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79683) · [tif_getimage.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-590)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_327d51e00922fa33).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRGBAImageOK`](../../docs/core_catalog/bindings/image.lm2#L79737)

  **Call shape [`TIFFRGBAImageOK`](../../docs/core_catalog/bindings/image.lm2#L79737):**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageOK(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_getimage.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-84)

  Source: [tiffio.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-490) · [LMX adapter: image.lm2:79730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79730) · [tif_getimage.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-84)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c3b86d9dcf1f64f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReverseBits`](../../docs/core_catalog/bindings/image.lm2#L80649)

  **Call shape [`TIFFReverseBits`](../../docs/core_catalog/bindings/image.lm2#L80649):**

  ```lm2
  image\tiff\libtiff\TIFFReverseBits(input_cp input_n)
  ```

  **C implementation:** [tif_swab.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-310)

  Source: [tiffio.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-602) · [LMX adapter: image.lm2:80643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80643)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_141fc35b342c54e2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfDouble`](../../docs/core_catalog/bindings/image.lm2#L80565)

  **Call shape [`TIFFSwabArrayOfDouble`](../../docs/core_catalog/bindings/image.lm2#L80565):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfDouble(input_dp input_n)
  ```

  **C implementation:** [tif_swab.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-222)

  Source: [tiffio.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-601) · [LMX adapter: image.lm2:80559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80559)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c75172a049f460f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfFloat`](../../docs/core_catalog/bindings/image.lm2#L80605)

  **Call shape [`TIFFSwabArrayOfFloat`](../../docs/core_catalog/bindings/image.lm2#L80605):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfFloat(input_fp input_n)
  ```

  **C implementation:** [tif_swab.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-180)

  Source: [tiffio.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-600) · [LMX adapter: image.lm2:80599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80599)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_484c1f4b618834e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfLong`](../../docs/core_catalog/bindings/image.lm2#L80627)

  **Call shape [`TIFFSwabArrayOfLong`](../../docs/core_catalog/bindings/image.lm2#L80627):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfLong(input_lp input_n)
  ```

  **C implementation:** [tif_swab.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-117)

  Source: [tiffio.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-598) · [LMX adapter: image.lm2:80621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80621)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e4ee8b9e92d256d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfLong8`](../../docs/core_catalog/bindings/image.lm2#L80638)

  **Call shape [`TIFFSwabArrayOfLong8`](../../docs/core_catalog/bindings/image.lm2#L80638):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfLong8(input_lp input_n)
  ```

  **C implementation:** [tif_swab.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-138)

  Source: [tiffio.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-599) · [LMX adapter: image.lm2:80632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80632)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_516882ab55283a80).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfShort`](../../docs/core_catalog/bindings/image.lm2#L80616)

  **Call shape [`TIFFSwabArrayOfShort`](../../docs/core_catalog/bindings/image.lm2#L80616):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfShort(input_wp input_n)
  ```

  **C implementation:** [tif_swab.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-81)

  Source: [tiffio.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-596) · [LMX adapter: image.lm2:80610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80610)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_9d52ebecbf3326b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfTriples`](../../docs/core_catalog/bindings/image.lm2#L80659)

  **Call shape [`TIFFSwabArrayOfTriples`](../../docs/core_catalog/bindings/image.lm2#L80659):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfTriples(input_tp input_n)
  ```

  **C implementation:** [tif_swab.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-99)

  Source: [tiffio.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-597) · [LMX adapter: image.lm2:80653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80653) · [tif_swab.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-99)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_227d656ebd7432f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabDouble`](../../docs/core_catalog/bindings/image.lm2#L81230)

  **Call shape [`TIFFSwabDouble`](../../docs/core_catalog/bindings/image.lm2#L81230):**

  ```lm2
  image\tiff\libtiff\TIFFSwabDouble(input_arg1)
  ```

  **C implementation:** [tif_swab.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-201)

  Source: [tiffio.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-595) · [LMX adapter: image.lm2:81226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81226) · [tif_swab.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-201)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_cf72dd17e4edf009).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabFloat`](../../docs/core_catalog/bindings/image.lm2#L81239)

  **Call shape [`TIFFSwabFloat`](../../docs/core_catalog/bindings/image.lm2#L81239):**

  ```lm2
  image\tiff\libtiff\TIFFSwabFloat(input_arg1)
  ```

  **C implementation:** [tif_swab.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-165)

  Source: [tiffio.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-594) · [LMX adapter: image.lm2:81235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81235) · [tif_swab.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-165)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e2b5499b719023a9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabLong`](../../docs/core_catalog/bindings/image.lm2#L81258)

  **Call shape [`TIFFSwabLong`](../../docs/core_catalog/bindings/image.lm2#L81258):**

  ```lm2
  image\tiff\libtiff\TIFFSwabLong(input_arg1)
  ```

  **C implementation:** [tif_swab.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-45)

  Source: [tiffio.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-592) · [LMX adapter: image.lm2:81254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81254) · [tif_swab.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0b8054fd0565a9de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabLong8`](../../docs/core_catalog/bindings/image.lm2#L81267)

  **Call shape [`TIFFSwabLong8`](../../docs/core_catalog/bindings/image.lm2#L81267):**

  ```lm2
  image\tiff\libtiff\TIFFSwabLong8(input_arg1)
  ```

  **C implementation:** [tif_swab.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-60)

  Source: [tiffio.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-593) · [LMX adapter: image.lm2:81263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81263) · [tif_swab.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-60)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_4173a3c9b4de31e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabShort`](../../docs/core_catalog/bindings/image.lm2#L81249)

  TIFF Library Bit & Byte Swapping Support.

  **Call shape [`TIFFSwabShort`](../../docs/core_catalog/bindings/image.lm2#L81249):**

  ```lm2
  image\tiff\libtiff\TIFFSwabShort(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  XXX We assume short = 16-bits and long = 32-bits XXX

  </details>

  **C implementation:** [tif_swab.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-33)

  Source: [tif_swab.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-25) · [tiffio.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-591) · [LMX adapter: image.lm2:81244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81244)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_734fa8948d2118f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFXYZToRGB`](../../docs/core_catalog/bindings/image.lm2#L79563)

  Convert color value from the XYZ space to RGB.

  **Call shape [`TIFFXYZToRGB`](../../docs/core_catalog/bindings/image.lm2#L79563):**

  ```lm2
  image\tiff\libtiff\TIFFXYZToRGB(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **C implementation:** [tif_color.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-89)

  Source: [tif_color.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-86) · [tiffio.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-641) · [LMX adapter: image.lm2:79550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79550)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b89f3b03741355b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFYCbCrToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L79707)

  Initialize the YCbCr->RGB conversion tables. The conversion is done according to the 6.0 spec:

  **Call shape [`TIFFYCbCrToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L79707):**

  ```lm2
  image\tiff\libtiff\TIFFYCbCrToRGBInit(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  R = Y + Cr*(2 - 2*LumaRed)
  B = Y + Cb*(2 - 2*LumaBlue)
  G =   Y
  - LumaBlue*Cb*(2-2*LumaBlue)/LumaGreen
  - LumaRed*Cr*(2-2*LumaRed)/LumaGreen

  To avoid floating point arithmetic the fractional constants that
  come out of the equations are represented as fixed point values
  in the range 0...2^16.  We also eliminate multiplications by
  pre-calculating possible values indexed by Cb and Cr (this code
  assumes conversion is being done for 8-bit samples).

  </details>

  **C implementation:** [tif_color.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-251)

  Source: [tif_color.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-235) · [tiffio.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-644) · [LMX adapter: image.lm2:79698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79698)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_64f7e6315e64ab2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFYCbCrtoRGB`](../../docs/core_catalog/bindings/image.lm2#L79725)

  **Call shape [`TIFFYCbCrtoRGB`](../../docs/core_catalog/bindings/image.lm2#L79725):**

  ```lm2
  image\tiff\libtiff\TIFFYCbCrtoRGB(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **C implementation:** [tif_color.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-199)

  Source: [tiffio.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-645) · [LMX adapter: image.lm2:79712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79712) · [tif_color.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_03f7623eee27e85d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\XYZtoRGB24`](../../docs/core_catalog/bindings/image.lm2#L80594)

  **Call shape [`XYZtoRGB24`](../../docs/core_catalog/bindings/image.lm2#L80594):**

  ```lm2
  image\tiff\libtiff\XYZtoRGB24(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_luv.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-858)

  Source: [tiffio.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-618) · [LMX adapter: image.lm2:80588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80588) · [tif_luv.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-858)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_34f84cf4f4f0c972).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogL10fromY`](../../docs/core_catalog/bindings/image.lm2#L79511)

  **Call shape [`LogL10fromY`](../../docs/core_catalog/bindings/image.lm2#L79511):**

  ```lm2
  image\tiff\libtiff\LogL10fromY(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_luv.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-888)

  Source: [tiffio.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-630) · [LMX adapter: image.lm2:79504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79504) · [tif_luv.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-888)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_eeec952f04222238).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogL10toY`](../../docs/core_catalog/bindings/image.lm2#L79387)

  **LMX example:**

  ```lm2
  image\tiff\libtiff\LogL10toY(0)
  ```

  Expected result — `0.0`.

  **Call shape [`LogL10toY`](../../docs/core_catalog/bindings/image.lm2#L79387):**

  ```lm2
  image\tiff\libtiff\LogL10toY(input_arg1)
  ```

  **C implementation:** [tif_luv.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-878)

  Source: [tiffio.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-617) · [LMX adapter: image.lm2:79382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79382) · [tif_luv.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-878)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_a5bc24f63861b7ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogL16fromY`](../../docs/core_catalog/bindings/image.lm2#L79517)

  **Call shape [`LogL16fromY`](../../docs/core_catalog/bindings/image.lm2#L79517):**

  ```lm2
  image\tiff\libtiff\LogL16fromY(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_luv.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-810)

  Source: [tiffio.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-629) · [LMX adapter: image.lm2:79504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79504) · [tif_luv.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-810)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_6a8196a96eae671d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogL16toY`](../../docs/core_catalog/bindings/image.lm2#L79392)

  **Call shape [`LogL16toY`](../../docs/core_catalog/bindings/image.lm2#L79392):**

  ```lm2
  image\tiff\libtiff\LogL16toY(input_arg1)
  ```

  <a id="worked-capi_4fca2cdd7ed0edba"></a>
  **LMX example · `LogL16toY`**

  Measure how far the result of `LogL16toY` lies from `reference`.

  ```lm2
  double:
      observed := image\tiff\libtiff\LogL16toY(inputInt1)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [tif_luv.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-796)

  Source: [tiffio.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-616) · [LMX adapter: image.lm2:79382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79382) · [tif_luv.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-796)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_4fca2cdd7ed0edba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogLuv24fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L80577)

  **Call shape [`LogLuv24fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L80577):**

  ```lm2
  image\tiff\libtiff\LogLuv24fromXYZ(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_luv.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1057)

  Source: [tiffio.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-632) · [LMX adapter: image.lm2:80570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80570) · [tif_luv.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1057)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5db8d9a7cc3299ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogLuv24toXYZ`](../../docs/core_catalog/bindings/image.lm2#L80684)

  **Call shape [`LogLuv24toXYZ`](../../docs/core_catalog/bindings/image.lm2#L80684):**

  ```lm2
  image\tiff\libtiff\LogLuv24toXYZ(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_luv.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1027)

  Source: [tiffio.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-620) · [LMX adapter: image.lm2:80678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80678) · [tif_luv.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1027)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_106d81dd4e0dadd6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogLuv32fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L80583)

  **Call shape [`LogLuv32fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L80583):**

  ```lm2
  image\tiff\libtiff\LogLuv32fromXYZ(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_luv.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1198)

  Source: [tiffio.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-633) · [LMX adapter: image.lm2:80570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80570) · [tif_luv.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1198)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f4445094569745d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogLuv32toXYZ`](../../docs/core_catalog/bindings/image.lm2#L80690)

  **Call shape [`LogLuv32toXYZ`](../../docs/core_catalog/bindings/image.lm2#L80690):**

  ```lm2
  image\tiff\libtiff\LogLuv32toXYZ(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_luv.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1173)

  Source: [tiffio.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-621) · [LMX adapter: image.lm2:80678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80678) · [tif_luv.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1173)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5694797d6f607801).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="example-capi_a5bc24f63861b7ce"></a>
### LMX example · `LogL10toY`

TIFF LogL10 reserves code zero for black. Convert that code to linear luminance.

```lm2
BlackLuminance:
    return: double
    run:
        int: sample := 0
        return: image\tiff\libtiff\LogL10toY(sample)
```

The result is 0.0. The reserved code is distinct from the positive levels of the logarithmic scale.

[`LogL10toY`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_a5bc24f63861b7ce) · [Reference inputs](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lm2#L66)

**Practical examples**

- [Read a TIFF scanline](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#scenario-more_data_tiff_scanline)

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

- [`image\tiff\TIFFCleanup`](../../docs/core_catalog/bindings/image.lm2#L81121)

  Auxiliary function to free the TIFF structure. Given structure will be completely freed, so you should save opened file handle and pointer to the close procedure in external variables before calling _TIFFCleanup(), if you will need these ones to close the file.

  **Call shape [`TIFFCleanup`](../../docs/core_catalog/bindings/image.lm2#L81121):**

  ```lm2
  image\tiff\libtiff\TIFFCleanup(input_tif)
  ```

  **C implementation:** [tif_close.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=en#line-44)

  Source: [tif_close.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=en#line-35) · [tiffio.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-384) · [LMX adapter: image.lm2:81114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81114)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_dbb674a8e648e521).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFClientOpen`](../../docs/core_catalog/bindings/image.lm2#L79431)

  **Call shape [`TIFFClientOpen`](../../docs/core_catalog/bindings/image.lm2#L79431):**

  ```lm2
  image\tiff\libtiff\TIFFClientOpen(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10)
  ```

  **C implementation:** [tif_open.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-289)

  Source: [tiffio.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-547) · [LMX adapter: image.lm2:79410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79410) · [tif_open.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-289)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_af73a2540ee87539).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFClientOpenExt`](../../docs/core_catalog/bindings/image.lm2#L79459)

  **Call shape [`TIFFClientOpenExt`](../../docs/core_catalog/bindings/image.lm2#L79459):**

  ```lm2
  image\tiff\libtiff\TIFFClientOpenExt(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_opts)
  ```

  **C implementation:** [tif_open.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-300)

  Source: [tiffio.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-551) · [LMX adapter: image.lm2:79436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79436) · [tif_open.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-300)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_3ef190a6aebffb71).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFClientdata`](../../docs/core_catalog/bindings/image.lm2#L80958)

  Return open file's clientdata.

  **Call shape [`TIFFClientdata`](../../docs/core_catalog/bindings/image.lm2#L80958):**

  ```lm2
  image\tiff\libtiff\TIFFClientdata(input_arg1)
  ```

  **C implementation:** [tif_open.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-835)

  Source: [tif_open.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-832) · [tiffio.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-417) · [LMX adapter: image.lm2:80952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80952)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b4cedcf31d41fe72).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFClose`](../../docs/core_catalog/bindings/image.lm2#L81127)

  Close a previously opened TIFF file.

  **Call shape [`TIFFClose`](../../docs/core_catalog/bindings/image.lm2#L81127):**

  ```lm2
  image\tiff\libtiff\TIFFClose(input_tif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  TIFFClose closes a file that was previously opened with TIFFOpen().
  Any buffered data are flushed to the file, including the contents of
  the current directory (if modified); and all resources are reclaimed.

  </details>

  **C implementation:** [tif_close.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=en#line-155)

  Source: [tif_close.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=en#line-145) · [tiffio.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-385) · [LMX adapter: image.lm2:81114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81114)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_29dfd2be8f6a5fce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFdOpen`](../../docs/core_catalog/bindings/image.lm2#L79530)

  **Call shape [`TIFFFdOpen`](../../docs/core_catalog/bindings/image.lm2#L79530):**

  ```lm2
  image\tiff\libtiff\TIFFFdOpen(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [tif_unix.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-210) · [tif_win32.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-209)

  Source: [tiffio.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-544) · [LMX adapter: image.lm2:79522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79522)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b679ebb18f145e9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFdOpenExt`](../../docs/core_catalog/bindings/image.lm2#L79545)

  **Call shape [`TIFFFdOpenExt`](../../docs/core_catalog/bindings/image.lm2#L79545):**

  ```lm2
  image\tiff\libtiff\TIFFFdOpenExt(input_arg1 input_arg2 input_arg3 input_opts)
  ```

  **C implementation — source variants:** [tif_unix.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-215) · [tif_win32.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-214)

  Source: [tiffio.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-545) · [LMX adapter: image.lm2:79535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79535)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_409086e7d13acead).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFileName`](../../docs/core_catalog/bindings/image.lm2#L80795)

  Return open file's name.

  **Call shape [`TIFFFileName`](../../docs/core_catalog/bindings/image.lm2#L80795):**

  ```lm2
  image\tiff\libtiff\TIFFFileName(input_arg1)
  ```

  **C implementation:** [tif_open.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-805)

  Source: [tif_open.c:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-802) · [tiffio.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-496) · [LMX adapter: image.lm2:80789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80789)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_90a5af98a126e695).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFileno`](../../docs/core_catalog/bindings/image.lm2#L80839)

  Return open file's I/O descriptor.

  **Call shape [`TIFFFileno`](../../docs/core_catalog/bindings/image.lm2#L80839):**

  ```lm2
  image\tiff\libtiff\TIFFFileno(input_arg1)
  ```

  <a id="worked-capi_8529c80af56ed092"></a>
  **LMX example · `TIFFFileno`**

  A TIFF file was opened through file descriptor `original`. Check which descriptor is associated with `tiff`.

  ```lm2
  int:
      descriptor := image\tiff\libtiff\TIFFFileno(tiff)
      sameFileDescriptor := descriptor = original
  ```

  If the descriptor has not been changed since opening, the original number is returned and `sameFileDescriptor` equals 1.

  **C implementation:** [tif_open.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-820)

  Source: [tif_open.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-817) · [tiffio.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-415) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_8529c80af56ed092).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L79775)

  **Call shape [`TIFFGetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L79775):**

  ```lm2
  image\tiff\libtiff\TIFFGetClientInfo(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_extension.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-64)

  Source: [tiffio.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-381) · [LMX adapter: image.lm2:79768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79768) · [tif_extension.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-64)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2086fcb9db45882b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetCloseProc`](../../docs/core_catalog/bindings/image.lm2#L80729)

  Return pointer to file close method.

  **Call shape [`TIFFGetCloseProc`](../../docs/core_catalog/bindings/image.lm2#L80729):**

  ```lm2
  image\tiff\libtiff\TIFFGetCloseProc(input_arg1)
  ```

  **C implementation:** [tif_open.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-934)

  Source: [tif_open.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-931) · [tiffio.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-430) · [LMX adapter: image.lm2:80723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80723)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_187370964aacabcd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetMode`](../../docs/core_catalog/bindings/image.lm2#L80853)

  Return read/write mode.

  **Call shape [`TIFFGetMode`](../../docs/core_catalog/bindings/image.lm2#L80853):**

  ```lm2
  image\tiff\libtiff\TIFFGetMode(input_arg1)
  ```

  **C implementation:** [tif_open.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-850)

  Source: [tif_open.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-847) · [tiffio.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-419) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2ddc4c296b2d696d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpen`](../../docs/core_catalog/bindings/image.lm2#L79368)

  Open a TIFF file for read/writing.

  **Call shape [`TIFFOpen`](../../docs/core_catalog/bindings/image.lm2#L79368):**

  ```lm2
  image\tiff\libtiff\TIFFOpen(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [tif_unix.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-233) · [tif_win32.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-246)

  Source: [tif_unix.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-230) · [tiffio.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-537) · [LMX adapter: image.lm2:79361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79361)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_14f3b07949f990f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenExt`](../../docs/core_catalog/bindings/image.lm2#L79405)

  **Call shape [`TIFFOpenExt`](../../docs/core_catalog/bindings/image.lm2#L79405):**

  ```lm2
  image\tiff\libtiff\TIFFOpenExt(input_arg1 input_arg2 input_opts)
  ```

  **C implementation — source variants:** [tif_unix.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-238) · [tif_win32.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-251)

  Source: [tiffio.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-538) · [LMX adapter: image.lm2:79397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79397) · [tif_unix.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-238)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e1a1dc5ee55ded25).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsAlloc`](../../docs/core_catalog/bindings/image.lm2#L80718)

  **Call shape [`TIFFOpenOptionsAlloc`](../../docs/core_catalog/bindings/image.lm2#L80718):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsAlloc()
  ```

  **C implementation:** [tif_open.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-80)

  Source: [tiffio.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-517) · [LMX adapter: image.lm2:80713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80713)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_cc2c2737f00f8acd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsFree`](../../docs/core_catalog/bindings/image.lm2#L81145)

  **Call shape [`TIFFOpenOptionsFree`](../../docs/core_catalog/bindings/image.lm2#L81145):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsFree(input_arg1)
  ```

  **C implementation:** [tif_open.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-87)

  Source: [tiffio.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-518) · [LMX adapter: image.lm2:81141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81141) · [tif_open.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-87)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0d93ccd814d07697).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetErrorHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L79610)

  **Call shape [`TIFFOpenOptionsSetErrorHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L79610):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetErrorHandlerExtR(input_opts input_handler input_errorhandler_user_data)
  ```

  **C implementation:** [tif_open.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-121)

  Source: [tiffio.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-529) · [LMX adapter: image.lm2:79602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79602)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b6ed0ba09abd0ae8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L79648)

  Define a limit in bytes for the cumulated memory allocations done by libtiff on a given TIFF handle. If max_cumulated_mem_alloc is set to 0, which is the default, no other limit that the underlying _TIFFmalloc() or TIFFOpenOptionsSetMaxSingleMemAlloc() will be applied.

  **Call shape [`TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L79648):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc(input_opts input_max_cumulated_mem_alloc)
  ```

  **C implementation:** [tif_open.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-106)

  Source: [tif_open.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-100) · [tiffio.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-523) · [LMX adapter: image.lm2:79639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79639)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_50f31fb7d12463c3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetMaxSingleMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L79662)

  Define a limit in bytes for a single memory allocation done by libtiff. If max_single_mem_alloc is set to 0, which is the default, no other limit that the underlying _TIFFmalloc() or TIFFOpenOptionsSetMaxCumulatedMemAlloc() will be applied.

  **Call shape [`TIFFOpenOptionsSetMaxSingleMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L79662):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetMaxSingleMemAlloc(input_opts input_max_single_mem_alloc)
  ```

  **C implementation:** [tif_open.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-94)

  Source: [tif_open.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-89) · [tiffio.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-520) · [LMX adapter: image.lm2:79652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79652)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_70f4c4f33f29ecea).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetWarningHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L79622)

  **Call shape [`TIFFOpenOptionsSetWarningHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L79622):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetWarningHandlerExtR(input_opts input_handler input_warnhandler_user_data)
  ```

  **C implementation:** [tif_open.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-129)

  Source: [tiffio.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-533) · [LMX adapter: image.lm2:79614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79614)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_df072e46746d1476).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenW`](../../docs/core_catalog/bindings/image.lm2#L79472)

  Open a TIFF file with a Unicode filename, for read/writing.

  **Call shape [`TIFFOpenW`](../../docs/core_catalog/bindings/image.lm2#L79472):**

  ```lm2
  image\tiff\libtiff\TIFFOpenW(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [tif_unix.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-279) · [tif_win32.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-302)

  Source: [tif_unix.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-276) · [tiffio.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-540) · [LMX adapter: image.lm2:79464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79464)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0995f39b4a2e6f7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenWExt`](../../docs/core_catalog/bindings/image.lm2#L79486)

  **Call shape [`TIFFOpenWExt`](../../docs/core_catalog/bindings/image.lm2#L79486):**

  ```lm2
  image\tiff\libtiff\TIFFOpenWExt(input_arg1 input_arg2 input_opts)
  ```

  **C implementation — source variants:** [tif_unix.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-283) · [tif_win32.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-307)

  Source: [tiffio.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-541) · [LMX adapter: image.lm2:79477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79477) · [tif_unix.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-283)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_7c022437737fc613).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L79860)

  **Call shape [`TIFFSetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L79860):**

  ```lm2
  image\tiff\libtiff\TIFFSetClientInfo(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [tif_extension.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-78)

  Source: [tiffio.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-382) · [LMX adapter: image.lm2:79852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79852) · [tif_extension.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-78)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_be2bc553eb1ac087).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetClientdata`](../../docs/core_catalog/bindings/image.lm2#L80011)

  Set open file's clientdata, and return previous value.

  **Call shape [`TIFFSetClientdata`](../../docs/core_catalog/bindings/image.lm2#L80011):**

  ```lm2
  image\tiff\libtiff\TIFFSetClientdata(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_open.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-840)

  Source: [tif_open.c:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-837) · [tiffio.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-418) · [LMX adapter: image.lm2:80003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80003)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_93c995472fb61b11).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetFileName`](../../docs/core_catalog/bindings/image.lm2#L79764)

  Set the file name.

  **Call shape [`TIFFSetFileName`](../../docs/core_catalog/bindings/image.lm2#L79764):**

  ```lm2
  image\tiff\libtiff\TIFFSetFileName(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_open.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-810)

  Source: [tif_open.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-807) · [tiffio.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-497) · [LMX adapter: image.lm2:79756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79756)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c99669b805e2d0d7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetFileno`](../../docs/core_catalog/bindings/image.lm2#L79799)

  Set open file's I/O descriptor, and return previous value.

  **Call shape [`TIFFSetFileno`](../../docs/core_catalog/bindings/image.lm2#L79799):**

  ```lm2
  image\tiff\libtiff\TIFFSetFileno(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_open.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-825)

  Source: [tif_open.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-822) · [tiffio.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-416) · [LMX adapter: image.lm2:79791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79791)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_53024d794b1ce445).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetMode`](../../docs/core_catalog/bindings/image.lm2#L79806)

  Return read/write mode.

  **Call shape [`TIFFSetMode`](../../docs/core_catalog/bindings/image.lm2#L79806):**

  ```lm2
  image\tiff\libtiff\TIFFSetMode(input_arg1 input_arg2)
  ```

  **C implementation:** [tif_open.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-855)

  Source: [tif_open.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-852) · [tiffio.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-420) · [LMX adapter: image.lm2:79791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79791)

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

  Source: [tiffio.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-498) · [LMX description: knowledge_extra_libtiff.lmx:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-89) · [tif_error.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e592f8646a758913).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFErrorExt`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_44446e60d02774c0)

  **Call form `TIFFErrorExt`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_error.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-63)

  Source: [tiffio.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-500) · [LMX description: knowledge_extra_libtiff.lmx:90](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-90) · [tif_error.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-63)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_44446e60d02774c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFErrorExtR`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_41497ac628389a63)

  **Call form `TIFFErrorExtR`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_error.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-107)

  Source: [tiffio.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-513) · [LMX description: knowledge_extra_libtiff.lmx:91](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-91) · [tif_error.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-107)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_41497ac628389a63).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFindCODEC`](../../docs/core_catalog/bindings/image.lm2#L81336)

  **Call shape [`TIFFFindCODEC`](../../docs/core_catalog/bindings/image.lm2#L81336):**

  ```lm2
  image\tiff\libtiff\TIFFFindCODEC(input_arg1)
  ```

  **C implementation:** [tif_compress.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-214)

  Source: [tiffio.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-316) · [LMX adapter: image.lm2:81331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81331) · [tif_compress.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-214)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_76e0c4e696c94d70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetConfiguredCODECs`](../../docs/core_catalog/bindings/image.lm2#L80710)

  Get list of configured codecs, both built-in and registered by user. Caller is responsible to free this structure.

  **Result:** returns array of TIFFCodec records (the last record should be NULL)
  or NULL if function failed.

  **Call shape [`TIFFGetConfiguredCODECs`](../../docs/core_catalog/bindings/image.lm2#L80710):**

  ```lm2
  image\tiff\libtiff\TIFFGetConfiguredCODECs()
  ```

  **C implementation:** [tif_compress.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-285)

  Source: [tif_compress.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-277) · [tiffio.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-320) · [LMX adapter: image.lm2:80702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80702)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_581ba05e313b9013).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetVersion`](../../docs/core_catalog/bindings/image.lm2#L80699)

  **Call shape [`TIFFGetVersion`](../../docs/core_catalog/bindings/image.lm2#L80699):**

  ```lm2
  image\tiff\libtiff\TIFFGetVersion()
  ```

  <a id="worked-capi_e431c40c18f4fcd4"></a>
  **LMX example · `TIFFGetVersion`**

  Save the address returned by `TIFFGetVersion` and check it before accessing the data.

  ```lm2
  const: @char: address := image\tiff\libtiff\TIFFGetVersion()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [tif_version.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_version.c&lang=en#line-28)

  Source: [tiffio.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-314) · [LMX adapter: image.lm2:80694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80694)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e431c40c18f4fcd4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsCODECConfigured`](../../docs/core_catalog/bindings/image.lm2#L81327)

  Check whether we have working codec for the specific coding scheme.

  **Result:** returns 1 if the codec is configured and working. Otherwise
  0 will be returned.

  **Call shape [`TIFFIsCODECConfigured`](../../docs/core_catalog/bindings/image.lm2#L81327):**

  ```lm2
  image\tiff\libtiff\TIFFIsCODECConfigured(input_arg1)
  ```

  **C implementation:** [tif_codec.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_codec.c&lang=en#line-146)

  Source: [tif_codec.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_codec.c&lang=en#line-139) · [tiffio.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-319) · [LMX adapter: image.lm2:81320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81320)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f0701bb764382ae6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L80673)

  **Call shape [`TIFFRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L80673):**

  ```lm2
  image\tiff\libtiff\TIFFRegisterCODEC(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [tif_compress.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-228)

  Source: [tiffio.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-317) · [LMX adapter: image.lm2:80664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80664) · [tif_compress.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-228)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_0835b957c51240b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetErrorHandler`](../../docs/core_catalog/bindings/image.lm2#L79173)

  **Call shape [`TIFFSetErrorHandler`](../../docs/core_catalog/bindings/image.lm2#L79173):**

  ```lm2
  image\tiff\libtiff\TIFFSetErrorHandler(input_arg1)
  ```

  **C implementation:** [tif_error.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-32)

  Source: [tiffio.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-506) · [LMX adapter: image.lm2:79168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79168) · [tif_error.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ee236d3c225a9e82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetErrorHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L79158)

  **Call shape [`TIFFSetErrorHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L79158):**

  ```lm2
  image\tiff\libtiff\TIFFSetErrorHandlerExt(input_arg1)
  ```

  **C implementation:** [tif_error.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-39)

  Source: [tiffio.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-507) · [LMX adapter: image.lm2:79153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79153) · [tif_error.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-39)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_dc3f46e3ee5abb15).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetWarningHandler`](../../docs/core_catalog/bindings/image.lm2#L79178)

  **Call shape [`TIFFSetWarningHandler`](../../docs/core_catalog/bindings/image.lm2#L79178):**

  ```lm2
  image\tiff\libtiff\TIFFSetWarningHandler(input_arg1)
  ```

  **C implementation:** [tif_warning.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-32)

  Source: [tiffio.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-508) · [LMX adapter: image.lm2:79168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79168) · [tif_warning.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_687c3e87744108ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetWarningHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L79163)

  **Call shape [`TIFFSetWarningHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L79163):**

  ```lm2
  image\tiff\libtiff\TIFFSetWarningHandlerExt(input_arg1)
  ```

  **C implementation:** [tif_warning.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-39)

  Source: [tiffio.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-509) · [LMX adapter: image.lm2:79153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79153) · [tif_warning.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-39)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_98db305019e654b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFUnRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L81136)

  **Call shape [`TIFFUnRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L81136):**

  ```lm2
  image\tiff\libtiff\TIFFUnRegisterCODEC(input_arg1)
  ```

  **C implementation:** [tif_compress.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-256)

  Source: [tiffio.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-318) · [LMX adapter: image.lm2:81132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81132) · [tif_compress.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-256)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_465110cddc65ee67).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWarning`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_fed3a927e75c05ae)

  **Call form `TIFFWarning`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_warning.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-46)

  Source: [tiffio.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-502) · [LMX description: knowledge_extra_libtiff.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-248) · [tif_warning.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_fed3a927e75c05ae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWarningExt`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5b4acd641e597672)

  **Call form `TIFFWarningExt`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_warning.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-63)

  Source: [tiffio.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-504) · [LMX description: knowledge_extra_libtiff.lmx:249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-249) · [tif_warning.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-63)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5b4acd641e597672).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWarningExtR`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_3800512ee49a1863)

  **Call form `TIFFWarningExtR`:** variadic arguments require a finite typed specialization

  **C implementation:** [tif_warning.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-80)

  Source: [tiffio.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-511) · [LMX description: knowledge_extra_libtiff.lmx:250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-250) · [tif_warning.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-80)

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

- [`image\tiff\TIFFDataWidth`](../../docs/core_catalog/bindings/image.lm2#L79100)

  table of tag datatype widths within TIFF file.

  **Call shape [`TIFFDataWidth`](../../docs/core_catalog/bindings/image.lm2#L79100):**

  ```lm2
  image\tiff\libtiff\TIFFDataWidth(input_arg1)
  ```

  <a id="worked-capi_b8fc4b2cb6320a09"></a>
  **LMX example · `TIFFDataWidth`**

  Compare the result of `TIFFDataWidth` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := image\tiff\libtiff\TIFFDataWidth(inputTIFFDataType1)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  Return size of TIFFDataType within TIFF-file in bytes

  </details>

  **C implementation:** [tif_dirinfo.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-695)

  Source: [tif_dirinfo.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-692) · [tiffio.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-588) · [LMX adapter: image.lm2:79094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79094)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b8fc4b2cb6320a09).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetBitRevTable`](../../docs/core_catalog/bindings/image.lm2#L79378)

  **Call shape [`TIFFGetBitRevTable`](../../docs/core_catalog/bindings/image.lm2#L79378):**

  ```lm2
  image\tiff\libtiff\TIFFGetBitRevTable(input_arg1)
  ```

  **C implementation:** [tif_swab.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-305)

  Source: [tiffio.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-603) · [LMX adapter: image.lm2:79373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79373) · [tif_swab.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-305)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_4cf7b52b520f4da9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetMaxCompressionRatio`](../../docs/core_catalog/bindings/image.lm2#L81076)

  **Call shape [`TIFFGetMaxCompressionRatio`](../../docs/core_catalog/bindings/image.lm2#L81076):**

  ```lm2
  image\tiff\libtiff\TIFFGetMaxCompressionRatio(input_tif)
  ```

  **C implementation:** [tif_compress.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-195)

  Source: [tiffio.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-587) · [LMX adapter: image.lm2:81071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81071)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_d3fb917aa6d28da6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsBigEndian`](../../docs/core_catalog/bindings/image.lm2#L80865)

  Return nonzero if given file was written in big-endian order.

  **Call shape [`TIFFIsBigEndian`](../../docs/core_catalog/bindings/image.lm2#L80865):**

  ```lm2
  image\tiff\libtiff\TIFFIsBigEndian(input_arg1)
  ```

  **C implementation:** [tif_open.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-906)

  Source: [tif_open.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-903) · [tiffio.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-425) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_afdb2f613c7e81d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsBigTIFF`](../../docs/core_catalog/bindings/image.lm2#L80871)

  Return nonzero if given file is BigTIFF style.

  **Call shape [`TIFFIsBigTIFF`](../../docs/core_catalog/bindings/image.lm2#L80871):**

  ```lm2
  image\tiff\libtiff\TIFFIsBigTIFF(input_arg1)
  ```

  **C implementation:** [tif_open.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-914)

  Source: [tif_open.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-911) · [tiffio.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-426) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_155e1eadb483a51f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsByteSwapped`](../../docs/core_catalog/bindings/image.lm2#L80877)

  Return nonzero if the file has byte-swapped data.

  **Call shape [`TIFFIsByteSwapped`](../../docs/core_catalog/bindings/image.lm2#L80877):**

  ```lm2
  image\tiff\libtiff\TIFFIsByteSwapped(input_arg1)
  ```

  **C implementation:** [tif_open.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-891)

  Source: [tif_open.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-888) · [tiffio.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-422) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c64e1b49f4c3aff0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsMSB2LSB`](../../docs/core_catalog/bindings/image.lm2#L80883)

  Return nonzero if the data is returned in MSB-to-LSB bit order.

  **Call shape [`TIFFIsMSB2LSB`](../../docs/core_catalog/bindings/image.lm2#L80883):**

  ```lm2
  image\tiff\libtiff\TIFFIsMSB2LSB(input_arg1)
  ```

  **C implementation:** [tif_open.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-901)

  Source: [tif_open.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-898) · [tiffio.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-424) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c92fe91053e52bbf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsUpSampled`](../../docs/core_catalog/bindings/image.lm2#L80895)

  Return nonzero if the data is returned up-sampled.

  **Call shape [`TIFFIsUpSampled`](../../docs/core_catalog/bindings/image.lm2#L80895):**

  ```lm2
  image\tiff\libtiff\TIFFIsUpSampled(input_arg1)
  ```

  **C implementation:** [tif_open.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-896)

  Source: [tif_open.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-893) · [tiffio.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-423) · [LMX adapter: image.lm2:80799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_acbd6252251b79e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-resources-file-access"></a>
### File-access callbacks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1` | Open TIFF file whose seek, map or unmap callback is queried. |

- [`image\tiff\TIFFGetMapFileProc`](../../docs/core_catalog/bindings/image.lm2#L80739)

  Return pointer to memory mapping method.

  **Call shape [`TIFFGetMapFileProc`](../../docs/core_catalog/bindings/image.lm2#L80739):**

  ```lm2
  image\tiff\libtiff\TIFFGetMapFileProc(input_arg1)
  ```

  **C implementation:** [tif_open.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-944)

  Source: [tif_open.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-941) · [tiffio.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-432) · [LMX adapter: image.lm2:80733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80733)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_137116ccc523adf8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetSeekProc`](../../docs/core_catalog/bindings/image.lm2#L80765)

  Return pointer to file seek method.

  **Call shape [`TIFFGetSeekProc`](../../docs/core_catalog/bindings/image.lm2#L80765):**

  ```lm2
  image\tiff\libtiff\TIFFGetSeekProc(input_arg1)
  ```

  <a id="worked-capi_c19e78d8cd579d7f"></a>
  **LMX example · `TIFFGetSeekProc`**

  Collect the inputs of `TIFFGetSeekProc` in one method description.

  ```lm2
  ReadTIFFGetSeekProc:
      @image\tiff\libtiff\TIFF: inputTIFF1
      return: image\tiff\libtiff\TIFFSeekProc
      run:
          return: image\tiff\libtiff\TIFFGetSeekProc(inputTIFF1)
  ```

  Calling `run` yields a `TIFFSeekProc` value that another method of the same input type can receive.

  **C implementation:** [tif_open.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-929)

  Source: [tif_open.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-926) · [tiffio.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-429) · [LMX adapter: image.lm2:80759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80759)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_c19e78d8cd579d7f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetUnmapFileProc`](../../docs/core_catalog/bindings/image.lm2#L80785)

  Return pointer to memory unmapping method.

  **Call shape [`TIFFGetUnmapFileProc`](../../docs/core_catalog/bindings/image.lm2#L80785):**

  ```lm2
  image\tiff\libtiff\TIFFGetUnmapFileProc(input_arg1)
  ```

  **C implementation:** [tif_open.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-949)

  Source: [tif_open.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-946) · [tiffio.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-433) · [LMX adapter: image.lm2:80779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80779)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_f9b37096c068f4b2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

[All operator groups](../operators.en.md)
