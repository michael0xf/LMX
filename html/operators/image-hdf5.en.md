# Images in HDF5

Images in HDF5 — the HDF5 library.

[All operator groups](../operators.en.md)

Group: `image\hdf5`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | [Catalog](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx) |

## Contents

- [Image reading and creation](#purpose-images)
- [Palettes](#purpose-palettes)

<a id="purpose-images"></a>
## Image reading and creation

- [`image\hdf5\H5IMget_image_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L772) — H5IMget_image_info() gets information about an image named dset_name attached to the file or group specified by the identifier loc_id.
- [`image\hdf5\H5IMis_image`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L776) — H5IMis_image() inquires if a dataset named dset_name, attached to the file or group specified by the identifier loc_id, is an image based on the HDF5 Image and Palette Specification.
- [`image\hdf5\H5IMmake_image_24bit`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L779) — H5IMmake_image_24bit() creates and writes a dataset named dset_name attached to the file or group specified by the identifier loc_id.
- [`image\hdf5\H5IMmake_image_8bit`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L780) — H5IMmake_image_8bit() creates and writes a dataset named dset_name attached to the file or group specified by the identifier loc_id.
- [`image\hdf5\H5IMread_image`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L782) — H5IMread_image() reads a dataset named dset_name attached to the file or group specified by the identifier loc_id.

<a id="purpose-palettes"></a>
## Palettes

- [`image\hdf5\H5IMget_npalettes`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L773) — H5IMget_npalettes() gets the number of palettes associated to an image specified by image_name.
- [`image\hdf5\H5IMget_palette`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L774) — H5IMget_palette() gets the palette dataset identified by pal_number (a zero based index) associated to an image specified by image_name.
- [`image\hdf5\H5IMget_palette_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L775) — H5IMget_palette_info() gets the dimensions of the palette dataset identified by pal_number (a zero based index) associated to an image specified by image_name.
- [`image\hdf5\H5IMis_palette`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L777) — H5IMis_palette() inquires if a dataset named dset_name, attached to the file or group specified by the identifier loc_id, is a palette based on the HDF5 Image and Palette Specification.
- [`image\hdf5\H5IMlink_palette`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L778) — H5IMlink_palette() attaches a palette named pal_name to an image specified by image_name.
- [`image\hdf5\H5IMmake_palette`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L781) — H5IMmake_palette() creates and writes a dataset named pal_name.
- [`image\hdf5\H5IMunlink_palette`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L783) — H5IMunlink_palette() detaches a palette from an image specified by image_name.

[All operator groups](../operators.en.md)
