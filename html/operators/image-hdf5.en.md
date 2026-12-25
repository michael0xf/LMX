# Images in HDF5

Images in HDF5 — the HDF5 library.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L63827) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

## Contents

- [Image reading and creation](#purpose-images)
- [Palettes](#purpose-palettes)

<a id="purpose-images"></a>
## Image reading and creation

HDF5 stores an image as a dataset with conventions for dimensions and color representation. Create an eight-bit indexed image or a 24-bit RGB image, then read its pixels and format information.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `loc_id`, `dset_name` | Open HDF5 object and image-dataset name relative to it. |
| `buffer` | Pixels: input when creating an image and output when reading it. |
| `width`, `height`, `planes`, `interlace`, `npals` | Dimensions, component-plane count, component layout and number of linked palettes. Information queries fill these outputs. |

- [`image.hdf5\H5IMget_image_info`](../../docs/core_catalog/bindings/image.lm2#L64029)

  ------------------------------------------------------------------------- H5IMget_image_info() gets information about an image named `dset_name` attached to the file or group specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Call shape [`H5IMget_image_info`](../../docs/core_catalog/bindings/image.lm2#L64029):**

  ```lm2
  image.hdf5\hdf5\H5IMget_image_info(input_loc_id input_dset_name input_width input_height input_planes input_interlace input_npals)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5IMget_image_info

  Purpose: Gets information about an image dataset (dimensions, interlace mode
  and number of associated palettes).

  </details>

  **C implementation:** [H5IM.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-200)

  Source: [H5IM.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-186) · [H5IMpublic.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=en#line-164) · [LMX adapter: image.lm2:64010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64010)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6f8c147afed5cdb).

  <a id="reading-method-capi_c6f8c147afed5cdb"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`image.hdf5\H5IMis_image`](../../docs/core_catalog/bindings/image.lm2#L63853)

  -------------------------------------------------------------------------- H5IMis_image() inquires if a dataset named `dset_name`, attached to the file or group specified by the identifier loc_id, is an image based on the HDF5 Image and Palette Specification.

  **Result:** \htri_t

  true, false, fail

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Call shape [`H5IMis_image`](../../docs/core_catalog/bindings/image.lm2#L63853):**

  ```lm2
  image.hdf5\hdf5\H5IMis_image(input_loc_id input_dset_name)
  ```

  <a id="worked-capi_93f9ecfbec992cf9"></a>
  **LMX example · `H5IMis_image`**

  Check the HDF5 status after `H5IMis_image`.

  ```lm2
  status :image.hdf5\hdf5\H5HL_DLL_herr_t image.hdf5\hdf5\H5IMis_image(loc_id dset_name)
  failed :int (status < 0)
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5IMis_image

  Purpose:

  </details>

  **C implementation:** [H5IM.c:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-1078)

  Source: [H5IM.c:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-1064) · [H5IMpublic.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=en#line-331) · [LMX adapter: image.lm2:63841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-63841)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_93f9ecfbec992cf9).

  <a id="reading-method-capi_93f9ecfbec992cf9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`image.hdf5\H5IMmake_image_24bit`](../../docs/core_catalog/bindings/image.lm2#L63921)

  -------------------------------------------------------------------------- H5IMmake_image_24bit() creates and writes a dataset named dset_name attached to the file or group specified by the identifier `loc_id.` This function defines a true color image conforming to the HDF5 Image and Palette specification. The function assumes that the image data is of the type #H5T_NATIVE_UCHAR.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  Interlace Mode Dimensions in the Dataspace
  INTERLACE_PIXEL [height][width][pixel components]
  INTERLACE_PLANE [pixel components][height][width]

  -------------------------------------------------------------------------

  **Call shape [`H5IMmake_image_24bit`](../../docs/core_catalog/bindings/image.lm2#L63921):**

  ```lm2
  image.hdf5\hdf5\H5IMmake_image_24bit(input_loc_id input_dset_name input_width input_height input_interlace input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A true color image is an image where the pixel storage contains
  several color planes. In a 24 bit RGB color model, these planes
  are red, green and blue. In a true color image the stream of bytes
  can be stored in several different ways, thus defining the
  interlace (or interleaving) mode.

  The 2 most used types of interlace mode
  are interlace by pixel and interlace by plane. In the 24 bit RGB color
  model example, interlace by plane means all the red components for the
  entire dataset are stored first, followed by all the green components,
  and then by all the blue components. Interlace by pixel in this example
  means that for each pixel the sequence red, green, blue is defined.

  In this function, the interlace mode is defined in the parameter
  interlace, a string that can have the values INTERLACE_PIXEL
  or INTERLACE_PLANE.

  -------------------------------------------------------------------------
  Function: H5IMmake_image_24bit

  Purpose:

  </details>

  **C implementation:** [H5IM.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-80)

  Source: [H5IM.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-62) · [H5IMpublic.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=en#line-124) · [LMX adapter: image.lm2:63900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-63900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0ade78b2fc615dd0).

  <a id="reading-method-capi_0ade78b2fc615dd0"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`image.hdf5\H5IMmake_image_8bit`](../../docs/core_catalog/bindings/image.lm2#L63943)

  -------------------------------------------------------------------------- H5IMmake_image_8bit() creates and writes a dataset named dset_name attached to the file or group specified by the identifier `loc_id.` Attributes conforming to the HDF5 Image and Palette specification for an indexed image are attached to the dataset, thus identifying it as an image. The image data is of the type #H5T_NATIVE_UCHAR. An indexed image is an image in which each each pixel information storage is an index to a table palette.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Call shape [`H5IMmake_image_8bit`](../../docs/core_catalog/bindings/image.lm2#L63943):**

  ```lm2
  image.hdf5\hdf5\H5IMmake_image_8bit(input_loc_id input_dset_name input_width input_height input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5IMmake_image_8bit

  Purpose: Creates and writes an image an 8 bit image

  </details>

  **C implementation:** [H5IM.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-30)

  Source: [H5IM.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-16) · [H5IMpublic.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=en#line-97) · [LMX adapter: image.lm2:63926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-63926)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e7e8d2ae6af030b7).

  <a id="reading-method-capi_e7e8d2ae6af030b7"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`image.hdf5\H5IMread_image`](../../docs/core_catalog/bindings/image.lm2#L64065)

  -------------------------------------------------------------------------- H5IMread_image() reads a dataset named `dset_name` attached to the file or group specified by the identifier `loc_id.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Call shape [`H5IMread_image`](../../docs/core_catalog/bindings/image.lm2#L64065):**

  ```lm2
  image.hdf5\hdf5\H5IMread_image(input_loc_id input_dset_name input_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5IMread_image

  Purpose: Reads image data from disk.

  </details>

  **C implementation:** [H5IM.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-362)

  Source: [H5IM.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-348) · [H5IMpublic.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=en#line-189) · [LMX adapter: image.lm2:64052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64052)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_441d85ed98a0c408).

  <a id="reading-method-capi_441d85ed98a0c408"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

<a id="purpose-palettes"></a>
## Palettes

A palette is a separate color dataset linked to an image. Each pixel index selects a palette row; an image can have multiple palette links.

An indexed image uses two colors: index 0 selects red and index 1 selects green. Palette entries and pixel indices are separate arrays.

```lmx
IndexedImage:
    palette :[2][3]u8 [[255 0 0] [0 255 0]]
    pixels :[4]u8 [0 1 1 0]
```

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `loc_id`, `image_name`, `dset_name`, `pal_name` | HDF5 object and names of image and palette datasets. |
| `pal_data`, `pal_dims` | Color array and palette dimensions: entry count and color-component count. |
| `pal_number`, `npals` | Linked-palette index and output palette count. |

- [`image.hdf5\H5IMget_npalettes`](../../docs/core_catalog/bindings/image.lm2#L64047)

  -------------------------------------------------------------------------- H5IMget_npalettes() gets the number of palettes associated to an image specified by `image_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Call shape [`H5IMget_npalettes`](../../docs/core_catalog/bindings/image.lm2#L64047):**

  ```lm2
  image.hdf5\hdf5\H5IMget_npalettes(input_loc_id input_image_name input_npals)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5IMget_npalettes

  Purpose: Gets the number of palettes associated to an image

  </details>

  **C implementation:** [H5IM.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-704)

  Source: [H5IM.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-691) · [H5IMpublic.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=en#line-270) · [LMX adapter: image.lm2:64034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64034)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_82be4e1d59d7de7a).

  <a id="reading-method-capi_82be4e1d59d7de7a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`image.hdf5\H5IMget_palette`](../../docs/core_catalog/bindings/image.lm2#L63984)

  -------------------------------------------------------------------------- H5IMget_palette() gets the palette dataset identified by `pal_number` (a zero based index) associated to an image specified by `image_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Call shape [`H5IMget_palette`](../../docs/core_catalog/bindings/image.lm2#L63984):**

  ```lm2
  image.hdf5\hdf5\H5IMget_palette(input_loc_id input_image_name input_pal_number input_pal_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5IMget_palette

  Purpose: Read palette

  </details>

  **C implementation:** [H5IM.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-887)

  Source: [H5IM.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-873) · [H5IMpublic.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=en#line-309) · [LMX adapter: image.lm2:63969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-63969)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_33ab86ca06620dbb).

  <a id="reading-method-capi_33ab86ca06620dbb"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`image.hdf5\H5IMget_palette_info`](../../docs/core_catalog/bindings/image.lm2#L63964)

  -------------------------------------------------------------------------- H5IMget_palette_info() gets the dimensions of the palette dataset identified by `pal_number` (a zero based index) associated to an image specified by `image_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Call shape [`H5IMget_palette_info`](../../docs/core_catalog/bindings/image.lm2#L63964):**

  ```lm2
  image.hdf5\hdf5\H5IMget_palette_info(input_loc_id input_image_name input_pal_number input_pal_dims)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5IMget_palette_info

  Purpose: Get palette information

  </details>

  **C implementation:** [H5IM.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-784)

  Source: [H5IM.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-770) · [H5IMpublic.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=en#line-288) · [LMX adapter: image.lm2:63948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-63948)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_60999b6b8980e7b8).

  <a id="reading-method-capi_60999b6b8980e7b8"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`image.hdf5\H5IMis_palette`](../../docs/core_catalog/bindings/image.lm2#L63864)

  -------------------------------------------------------------------------- H5IMis_palette() inquires if a dataset named `dset_name`, attached to the file or group specified by the identifier `loc_id`, is a palette based on the HDF5 Image and Palette Specification.

  **Result:** \htri_t

  true, false, fail

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Call shape [`H5IMis_palette`](../../docs/core_catalog/bindings/image.lm2#L63864):**

  ```lm2
  image.hdf5\hdf5\H5IMis_palette(input_loc_id input_dset_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5IMis_palette

  Purpose:

  </details>

  **C implementation:** [H5IM.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-1097)

  Source: [H5IM.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-1083) · [H5IMpublic.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=en#line-350) · [LMX adapter: image.lm2:63841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-63841)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8a10d797a735c6e4).

  <a id="reading-method-capi_8a10d797a735c6e4"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`image.hdf5\H5IMlink_palette`](../../docs/core_catalog/bindings/image.lm2#L63884)

  -------------------------------------------------------------------------- H5IMlink_palette() attaches a palette named `pal_name` to an image specified by `image_name.` The image dataset may or not already have an attached palette. If it has, the array of palette references is extended to hold the reference to the new palette.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  An image (dataset) within an HDF5 file may optionally specify an array of
  palettes to be viewed with. The dataset will have an attribute
  which contains an array of object reference pointers which refer to palettes in the file.

  -------------------------------------------------------------------------

  **Call shape [`H5IMlink_palette`](../../docs/core_catalog/bindings/image.lm2#L63884):**

  ```lm2
  image.hdf5\hdf5\H5IMlink_palette(input_loc_id input_image_name input_pal_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5IMlink_palette

  Purpose: This function attaches a palette to an existing image dataset

  </details>

  **C implementation:** [H5IM.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-453)

  Source: [H5IM.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-435) · [H5IMpublic.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=en#line-231) · [LMX adapter: image.lm2:63869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-63869)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2e0dcca600760f4b).

  <a id="reading-method-capi_2e0dcca600760f4b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`image.hdf5\H5IMmake_palette`](../../docs/core_catalog/bindings/image.lm2#L64005)

  -------------------------------------------------------------------------- H5IMmake_palette() creates and writes a dataset named `pal_name.` Attributes conforming to the HDF5 Image and Palette specification are attached to the dataset, thus identifying it as a palette. The palette data is of the type #H5T_NATIVE_UCHAR.

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Call shape [`H5IMmake_palette`](../../docs/core_catalog/bindings/image.lm2#L64005):**

  ```lm2
  image.hdf5\hdf5\H5IMmake_palette(input_loc_id input_pal_name input_pal_dims input_pal_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5IMmake_palette

  Purpose: Creates and writes a palette.

  </details>

  **C implementation:** [H5IM.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-403)

  Source: [H5IM.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-389) · [H5IMpublic.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=en#line-208) · [LMX adapter: image.lm2:63989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-63989)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9e808d7952fd6799).

  <a id="reading-method-capi_9e808d7952fd6799"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`image.hdf5\H5IMunlink_palette`](../../docs/core_catalog/bindings/image.lm2#L63895)

  -------------------------------------------------------------------------- H5IMunlink_palette() detaches a palette from an image specified by `image_name.`

  **Result:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Call shape [`H5IMunlink_palette`](../../docs/core_catalog/bindings/image.lm2#L63895):**

  ```lm2
  image.hdf5\hdf5\H5IMunlink_palette(input_loc_id input_image_name input_pal_name)
  ```

  <a id="worked-capi_0a3a5a9b334a19e2"></a>
  **LMX example · `H5IMunlink_palette`**

  Check the HDF5 status after `H5IMunlink_palette`.

  ```lm2
  status :image.hdf5\hdf5\H5HL_DLL_herr_t image.hdf5\hdf5\H5IMunlink_palette(loc_id image_name pal_name)
  failed :int (status < 0)
  ```

  Negative values indicate an error. Zero and positive values pass this check.

  <details>
  <summary>Details from the library documentation</summary>

  -------------------------------------------------------------------------
  Function: H5IMunlink_palette

  Purpose: This function detaches a palette from an existing image dataset

  </details>

  **C implementation:** [H5IM.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-614)

  Source: [H5IM.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=en#line-600) · [H5IMpublic.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=en#line-252) · [LMX adapter: image.lm2:63869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-63869)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0a3a5a9b334a19e2).

  <a id="reading-method-capi_0a3a5a9b334a19e2"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

[All operator groups](../operators.en.md)
