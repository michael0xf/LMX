# Images in HDF5

[All operator groups](../operators.en.md)

Group: `image\hdf5`.

<a id="library-scientific-formats-hdf5"></a>
## HDF5

Hierarchical scientific datasets distinguish dataspaces from stored arrays; a dataspace describes dimensional extents.

[Library help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) · [Operation catalog](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\hdf5\H5IMget_image_info`](../../third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L186) | H5IMget\_image\_info() gets information about an image named dset\_name attached to the file or group specified by the identifier loc\_id. `H5HL_DLL herr_t H5IMget_image_info ( hid_t loc_id , const char * dset_name , hsize_t * width , hsize_t * height , hsize_t * planes , char * interlace , hssize_t * npals )` |
| [`image\hdf5\H5IMget_npalettes`](../../third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L286) | H5IMget\_npalettes() gets the number of palettes associated to an image specified by image\_name. `H5HL_DLL herr_t H5IMget_npalettes ( hid_t loc_id , const char * image_name , hssize_t * npals )` |
| [`image\hdf5\H5IMget_palette`](../../third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L328) | H5IMget\_palette() gets the palette dataset identified by pal\_number (a zero based index) associated to an image specified by image\_name. `H5HL_DLL herr_t H5IMget_palette ( hid_t loc_id , const char * image_name , int pal_number , unsigned char * pal_data )` |
| [`image\hdf5\H5IMget_palette_info`](../../third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L307) | H5IMget\_palette\_info() gets the dimensions of the palette dataset identified by pal\_number (a zero based index) associated to an image specified by image\_name. `H5HL_DLL herr_t H5IMget_palette_info ( hid_t loc_id , const char * image_name , int pal_number , hsize_t * pal_dims )` |
| [`image\hdf5\H5IMis_image`](../../third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L348) | H5IMis\_image() inquires if a dataset named dset\_name, attached to the file or group specified by the identifier loc\_id, is an image based on the HDF5 Image and Palette Specification. `H5HL_DLL herr_t H5IMis_image ( hid_t loc_id , const char * dset_name )` |
| [`image\hdf5\H5IMis_palette`](../../third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L367) | H5IMis\_palette() inquires if a dataset named dset\_name, attached to the file or group specified by the identifier loc\_id, is a palette based on the HDF5 Image and Palette Specification. `H5HL_DLL herr_t H5IMis_palette ( hid_t loc_id , const char * dset_name )` |
| [`image\hdf5\H5IMlink_palette`](../../third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L250) | H5IMlink\_palette() attaches a palette named pal\_name to an image specified by image\_name. `H5HL_DLL herr_t H5IMlink_palette ( hid_t loc_id , const char * image_name , const char * pal_name )` |
| [`image\hdf5\H5IMmake_image_24bit`](../../third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L161) | H5IMmake\_image\_24bit() creates and writes a dataset named dset\_name attached to the file or group specified by the identifier loc\_id. `H5HL_DLL herr_t H5IMmake_image_24bit ( hid_t loc_id , const char * dset_name , hsize_t width , hsize_t height , const char * interlace , const unsigned char * buffer )` |
| [`image\hdf5\H5IMmake_image_8bit`](../../third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L121) | H5IMmake\_image\_8bit() creates and writes a dataset named dset\_name attached to the file or group specified by the identifier loc\_id. `H5HL_DLL herr_t H5IMmake_image_8bit ( hid_t loc_id , const char * dset_name , hsize_t width , hsize_t height , const unsigned char * buffer )` |
| [`image\hdf5\H5IMmake_palette`](../../third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L228) | H5IMmake\_palette() creates and writes a dataset named pal\_name. `H5HL_DLL herr_t H5IMmake_palette ( hid_t loc_id , const char * pal_name , const hsize_t * pal_dims , const unsigned char * pal_data )` |
| [`image\hdf5\H5IMread_image`](../../third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L206) | H5IMread\_image() reads a dataset named dset\_name attached to the file or group specified by the identifier loc\_id. `H5HL_DLL herr_t H5IMread_image ( hid_t loc_id , const char * dset_name , unsigned char * buffer )` |
| [`image\hdf5\H5IMunlink_palette`](../../third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L268) | H5IMunlink\_palette() detaches a palette from an image specified by image\_name. `H5HL_DLL herr_t H5IMunlink_palette ( hid_t loc_id , const char * image_name , const char * pal_name )` |

[All operator groups](../operators.en.md)
