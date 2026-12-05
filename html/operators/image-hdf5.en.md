# Images in HDF5

Images in HDF5 — the HDF5 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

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

- [`image\hdf5\H5IMget_image_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13325) — H5IMget_image_info() gets information about an image named dset_name attached to the file or group specified by the identifier loc_id.
- [`image\hdf5\H5IMis_image`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13387) — H5IMis_image() inquires if a dataset named dset_name, attached to the file or group specified by the identifier loc_id, is an image based on the HDF5 Image and Palette Specification.
- [`image\hdf5\H5IMmake_image_24bit`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13427) — H5IMmake_image_24bit() creates and writes a dataset named dset_name attached to the file or group specified by the identifier loc_id.
- [`image\hdf5\H5IMmake_image_8bit`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13444) — H5IMmake_image_8bit() creates and writes a dataset named dset_name attached to the file or group specified by the identifier loc_id.
- [`image\hdf5\H5IMread_image`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13475) — H5IMread_image() reads a dataset named dset_name attached to the file or group specified by the identifier loc_id.

<a id="purpose-palettes"></a>
## Palettes

A palette is a separate color dataset linked to an image. Each pixel index selects a palette row; an image can have multiple palette links.

An indexed image uses two colors: index 0 selects red and index 1 selects green. Palette entries and pixel indices are separate arrays.

```lmx
IndexedImage:
    [2][3]u8: palette [[255 0 0] [0 255 0]]
    [4]u8: pixels [0 1 1 0]
```

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `loc_id`, `image_name`, `dset_name`, `pal_name` | HDF5 object and names of image and palette datasets. |
| `pal_data`, `pal_dims` | Color array and palette dimensions: entry count and color-component count. |
| `pal_number`, `npals` | Linked-palette index and output palette count. |

- [`image\hdf5\H5IMget_npalettes`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13343) — H5IMget_npalettes() gets the number of palettes associated to an image specified by image_name.
- [`image\hdf5\H5IMget_palette`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13357) — H5IMget_palette() gets the palette dataset identified by pal_number (a zero based index) associated to an image specified by image_name.
- [`image\hdf5\H5IMget_palette_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13372) — H5IMget_palette_info() gets the dimensions of the palette dataset identified by pal_number (a zero based index) associated to an image specified by image_name.
- [`image\hdf5\H5IMis_palette`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13400) — H5IMis_palette() inquires if a dataset named dset_name, attached to the file or group specified by the identifier loc_id, is a palette based on the HDF5 Image and Palette Specification.
- [`image\hdf5\H5IMlink_palette`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13413) — H5IMlink_palette() attaches a palette named pal_name to an image specified by image_name.
- [`image\hdf5\H5IMmake_palette`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13460) — H5IMmake_palette() creates and writes a dataset named pal_name.
- [`image\hdf5\H5IMunlink_palette`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13489) — H5IMunlink_palette() detaches a palette from an image specified by image_name.

[All operator groups](../operators.en.md)
