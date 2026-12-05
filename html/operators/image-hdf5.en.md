# Images in HDF5

Images in HDF5 — the HDF5 library.

[All operator groups](../operators.en.md)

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

- `image\hdf5\H5IMget_image_info` — H5IMget_image_info() gets information about an image named dset_name attached to the file or group specified by the identifier loc_id.
- `image\hdf5\H5IMis_image` — H5IMis_image() inquires if a dataset named dset_name, attached to the file or group specified by the identifier loc_id, is an image based on the HDF5 Image and Palette Specification.
- `image\hdf5\H5IMmake_image_24bit` — H5IMmake_image_24bit() creates and writes a dataset named dset_name attached to the file or group specified by the identifier loc_id.
- `image\hdf5\H5IMmake_image_8bit` — H5IMmake_image_8bit() creates and writes a dataset named dset_name attached to the file or group specified by the identifier loc_id.
- `image\hdf5\H5IMread_image` — H5IMread_image() reads a dataset named dset_name attached to the file or group specified by the identifier loc_id.

<a id="purpose-palettes"></a>
## Palettes

A palette is a separate color dataset linked to an image. Each pixel index selects a palette row; an image can have multiple palette links.

An indexed image uses two colors: index 0 selects red and index 1 selects green. Palette entries and pixel indices are separate arrays.

```lmx
IndexedImage:
    [2][3]u8: palette [[255 0 0] [0 255 0]]
    [4]u8: pixels [0 1 1 0]
```

- `image\hdf5\H5IMget_npalettes` — H5IMget_npalettes() gets the number of palettes associated to an image specified by image_name.
- `image\hdf5\H5IMget_palette` — H5IMget_palette() gets the palette dataset identified by pal_number (a zero based index) associated to an image specified by image_name.
- `image\hdf5\H5IMget_palette_info` — H5IMget_palette_info() gets the dimensions of the palette dataset identified by pal_number (a zero based index) associated to an image specified by image_name.
- `image\hdf5\H5IMis_palette` — H5IMis_palette() inquires if a dataset named dset_name, attached to the file or group specified by the identifier loc_id, is a palette based on the HDF5 Image and Palette Specification.
- `image\hdf5\H5IMlink_palette` — H5IMlink_palette() attaches a palette named pal_name to an image specified by image_name.
- `image\hdf5\H5IMmake_palette` — H5IMmake_palette() creates and writes a dataset named pal_name.
- `image\hdf5\H5IMunlink_palette` — H5IMunlink_palette() detaches a palette from an image specified by image_name.

[All operator groups](../operators.en.md)
