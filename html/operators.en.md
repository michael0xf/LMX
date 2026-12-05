# Language operators

[Document catalog](catalog.en.md)

A reference to Lingvamyxa (LMX) operations, standard methods and C-library adapters. Names follow the groups in the project documentation. Large lists are divided by library and source header.

- **[Basic operators](operators/basic.en.md)** — expressions, assignment, arrays, calls and control forms.
- **[System operators](operators/sys.en.md)** — `sys\`: types, memory, names, compilation and serialization.

The lists below contain 33,256 C-catalog entries, 221 standard-method paths and 24 named matrix operations. Family variants are shown separately under their original names.

## Contents

- [Structures, calls and data processing](#theme-core)
- [Mathematics, numbers and computation](#theme-math)
- [Formats, databases and storage](#theme-data)
- [Graphics, audio and interfaces](#theme-media)
- [Networking and cryptography](#theme-network)
- [System, devices and tools](#theme-system)
- [Using C adapters](#c-adapter-use)

<a id="theme-core"></a>
## Structures, calls and data processing

### [Calls and method composition](operators/call.en.md)

`call` · Operations: 36.

### [Structures and graph](operators/graph.en.md)

`graph` · Operations: 26.

### [Optional values](operators/maybe.en.md)

`maybe` · Operations: 10.

### [Messages](operators/message.en.md)

`message` · Operations: 1.

### [Text patterns](operators/pattern.en.md)

`pattern` · Operations: 41.

### [Results and failures](operators/result.en.md)

`result` · Operations: 8.

### [Sequences](operators/seq.en.md)

`seq` · Operations: 541.

| Section | Operations |
| --- | ---: |
| [klib](operators/seq--base-klib.en.md) | 149 |
| [stb](operators/seq--base-stb.en.md) | 16 |
| [STC](operators/seq--base-stc.en.md) | 140 |
| [Embedded Artistry libc](operators/seq--bundles-extra-ea-libc.en.md) | 5 |
| [gb](operators/seq--bundles-extra-gb.en.md) | 5 |
| [APR](operators/seq--platform-extra-apr.en.md) | 47 |
| [APR-util](operators/seq--platform-extra-apr-util.en.md) | 76 |
| [SDL3](operators/seq--platform-extra-sdl3.en.md) | 25 |
| [netCDF](operators/seq--scientific-formats-netcdf.en.md) | 9 |

### [Text](operators/text.en.md)

`text` · Operations: 294.

### [Regular expressions](operators/text-regex.en.md)

`text\regex` · Operations: 241.

### [Text search](operators/text-search.en.md)

`text\search` · Operations: 18.

### [Unicode](operators/text-unicode.en.md)

`text\unicode` · Operations: 125.

<a id="theme-math"></a>
## Mathematics, numbers and computation

### [Astronomical calculations](operators/astro.en.md)

`astro` · Operations: 254.

### [Geometry and coordinates](operators/geo.en.md)

`geo` · Operations: 212.

### [Intersections and collisions](operators/geo-collision.en.md)

`geo\collision` · Operations: 119.

### [Tessellation](operators/geo-tessellation.en.md)

`geo\tessellation` · Operations: 11.

### [Mathematical operators](operators/math.en.md)

`math` · Operations: 225.

### [Filters](operators/math-filter.en.md)

`math\filter` · Operations: 31.

### [Curve fitting](operators/math-fit.en.md)

`math\fit` · Operations: 26.

### [Numerical integration](operators/math-integrate.en.md)

`math\integrate` · Operations: 367.

### [Linear algebra](operators/math-linear.en.md)

`math\linear` · Operations: 2474.

| Section | Operations |
| --- | ---: |
| [linmath](operators/math-linear--base-linmath.en.md) | 64 |
| [cglm — cglm/aabb2d.h … cglm/call/clipspace/persp_lh_no.h](operators/math-linear--extras-cglm--01.en.md) | 240 |
| [cglm — cglm/call/clipspace/persp_lh_zo.h … cglm/call/mat2.h](operators/math-linear--extras-cglm--02.en.md) | 246 |
| [cglm — cglm/call/mat2x3.h … cglm/call/vec2.h](operators/math-linear--extras-cglm--03.en.md) | 203 |
| [cglm — cglm/call/vec3.h … cglm/clipspace/persp_lh_zo.h](operators/math-linear--extras-cglm--04.en.md) | 247 |
| [cglm — cglm/clipspace/persp_rh_no.h … cglm/ivec4.h](operators/math-linear--extras-cglm--05.en.md) | 250 |
| [cglm — cglm/mat2.h … cglm/struct/clipspace/ortho_lh_no.h](operators/math-linear--extras-cglm--06.en.md) | 248 |
| [cglm — cglm/struct/clipspace/ortho_lh_zo.h … cglm/struct/ivec3.h](operators/math-linear--extras-cglm--07.en.md) | 224 |
| [cglm — cglm/struct/ivec4.h … cglm/struct/vec2-ext.h](operators/math-linear--extras-cglm--08.en.md) | 211 |
| [cglm — cglm/struct/vec2.h … cglm/util.h](operators/math-linear--extras-cglm--09.en.md) | 230 |
| [cglm — cglm/vec2-ext.h … cglm/vec4.h](operators/math-linear--extras-cglm--10.en.md) | 234 |
| [libfixmatrix](operators/math-linear--numeric-extra-libfixmatrix.en.md) | 53 |

### [Differential equations](operators/math-ode.en.md)

`math\ode` · Operations: 7.

### [Optimization](operators/math-optimize.en.md)

`math\optimize` · Operations: 5.

### [Splines](operators/math-spline.en.md)

`math\spline` · Operations: 89.

### [Signal transforms](operators/math-transform.en.md)

`math\transform` · Operations: 131.

### [Machine learning](operators/ml.en.md)

`ml` · Operations: 398.

### [Embeddings](operators/ml-embedding.en.md)

`ml\embedding` · Operations: 2.

### [NNabla operations](operators/ml-nnabla.en.md)

`ml\nnabla` · Operations: 213.

### [Arbitrary-precision integers](operators/number-bigint.en.md)

`number\bigint` · Operations: 284.

### [Decimal arithmetic](operators/number-decimal.en.md)

`number\decimal` · Operations: 618.

| Section | Operations |
| --- | ---: |
| [decnumber — decnumber/decContext.h … decnumber/decQuad.h](operators/number-decimal--base-decnumber--01.en.md) | 241 |
| [decnumber — decnumber/decSingle.h … decnumber/decimal64.h](operators/number-decimal--base-decnumber--02.en.md) | 39 |
| [mpdecimal — mpdecimal/libmpdec/mpdecimal.h.in: mpd_abs … mpd_qsqrt](operators/number-decimal--base-mpdecimal--01.en.md) | 250 |
| [mpdecimal — mpdecimal/libmpdec/mpdecimal.h.in: mpd_qsset_i32 … mpd_zerocoeff](operators/number-decimal--base-mpdecimal--02.en.md) | 88 |

### [Fixed-point arithmetic](operators/number-fixed.en.md)

`number\fixed` · Operations: 48.

### [Floating-point numbers](operators/number-float.en.md)

`number\float` · Operations: 232.

### [Real arithmetic](operators/number-real.en.md)

`number\real` · Operations: 206.

### [Orbits](operators/orbit.en.md)

`orbit` · Operations: 14.

### [Random numbers](operators/random.en.md)

`random` · Operations: 329.

### [Tensors](operators/tensor.en.md)

`tensor` · Operations: 154.

<a id="theme-data"></a>
## Formats, databases and storage

### [Archives and compression](operators/archive.en.md)

`archive` · Operations: 964.

| Section | Operations |
| --- | ---: |
| [Kuba ZIP](operators/archive--archives-kuba-zip.en.md) | 43 |
| [LZMA SDK — lzma_sdk/C/7z.h … lzma_sdk/C/SwapBytes.h](operators/archive--archives-lzma-sdk--01.en.md) | 229 |
| [LZMA SDK — lzma_sdk/C/Threads.h … lzma_sdk/C/XzEnc.h](operators/archive--archives-lzma-sdk--02.en.md) | 77 |
| [zstd](operators/archive--archives-zstd.en.md) | 186 |
| [zlib](operators/archive--base-zlib.en.md) | 96 |
| [heatshrink](operators/archive--storage-extra-heatshrink.en.md) | 12 |
| [lz4](operators/archive--systems-lz4.en.md) | 113 |
| [microtar](operators/archive--systems-microtar.en.md) | 14 |
| [miniz](operators/archive--systems-miniz.en.md) | 134 |
| [minizip](operators/archive--xlsxio-minizip.en.md) | 60 |

### [Data stores](operators/db.en.md)

`db` · Operations: 45.

### [Document databases](operators/db-document.en.md)

`db\document` · Operations: 936.

| Section | Operations |
| --- | ---: |
| [MongoDB C Driver — mongo_c_driver/src/libbson/src/bson/bson-bcon.h … mongo_c_driver/src/libmongoc/src/mongoc/mongoc-bulk-operation.h](operators/db-document--databases-mongo-c-driver--01.en.md) | 250 |
| [MongoDB C Driver — mongo_c_driver/src/libmongoc/src/mongoc/mongoc-bulkwrite.h … mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h](operators/db-document--databases-mongo-c-driver--02.en.md) | 231 |
| [MongoDB C Driver — mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client.h … mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-concern.h](operators/db-document--databases-mongo-c-driver--03.en.md) | 239 |
| [MongoDB C Driver — mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h … mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h](operators/db-document--databases-mongo-c-driver--04.en.md) | 216 |

### [Flash databases](operators/db-flash.en.md)

`db\flash` · Operations: 32.

### [Redis](operators/db-redis.en.md)

`db\redis` · Operations: 305.

### [SQL](operators/db-sql.en.md)

`db\sql` · Operations: 592.

| Section | Operations |
| --- | ---: |
| [SQLite — sqlite3/sqlite3.h: sqlite3_activate_cerod … sqlite3_strnicmp](operators/db-sql--base-sqlite3--01.en.md) | 250 |
| [SQLite — sqlite3/sqlite3.h: sqlite3_system_errno … sqlite3session_table_filter](operators/db-sql--base-sqlite3--02.en.md) | 117 |
| [APR-util](operators/db-sql--platform-extra-apr-util.en.md) | 32 |
| [postgresql-libpq](operators/db-sql--postgresql-postgresql-libpq.en.md) | 193 |

### [Vector search in SQL](operators/db-sql-vector.en.md)

`db\sql\vector` · Operations: 3.

### [Binary data formats](operators/document-binary.en.md)

`document\binary` · Operations: 1170.

| Section | Operations |
| --- | ---: |
| [cmp](operators/document-binary--archives-cmp.en.md) | 170 |
| [mpack — mpack/src/mpack/mpack-common.h … mpack/src/mpack/mpack-expect.h](operators/document-binary--archives-mpack--01.en.md) | 171 |
| [mpack — mpack/src/mpack/mpack-node.h … mpack/src/mpack/mpack-writer.h](operators/document-binary--archives-mpack--02.en.md) | 229 |
| [nanopb](operators/document-binary--archives-nanopb.en.md) | 39 |
| [APR](operators/document-binary--platform-extra-apr.en.md) | 24 |
| [APR-util](operators/document-binary--platform-extra-apr-util.en.md) | 6 |
| [SDL3](operators/document-binary--platform-extra-sdl3.en.md) | 4 |
| [qcbor — qcbor/inc/qcbor/UsefulBuf.h … qcbor/inc/qcbor/qcbor_decode.h](operators/document-binary--storage-extra-qcbor--01.en.md) | 107 |
| [qcbor — qcbor/inc/qcbor/qcbor_encode.h: QCBOREncode_AddB64Text … QCBOREncode_Tell](operators/document-binary--storage-extra-qcbor--02.en.md) | 200 |
| [qcbor — qcbor/inc/qcbor/qcbor_spiffy_decode.h: QCBORDecode_EnterArray … QCBORDecode_Rewind](operators/document-binary--storage-extra-qcbor--03.en.md) | 130 |
| [tinycbor](operators/document-binary--storage-extra-tinycbor.en.md) | 90 |

### [BSON](operators/document-bson.en.md)

`document\bson` · Operations: 322.

### [Configuration formats](operators/document-config.en.md)

`document\config` · Operations: 96.

### [HDF5](operators/document-hdf5.en.md)

`document\hdf5` · Operations: 1016.

| Section | Operations |
| --- | ---: |
| [HDF5 — hdf5/hl/src/H5DOpublic.h … hdf5/src/H5FDcore.h](operators/document-hdf5--scientific-formats-hdf5--01.en.md) | 223 |
| [HDF5 — hdf5/src/H5FDdevelop.h … hdf5/src/H5Mpublic.h](operators/document-hdf5--scientific-formats-hdf5--02.en.md) | 231 |
| [HDF5 — hdf5/src/H5Opublic.h … hdf5/src/H5PLpublic.h](operators/document-hdf5--scientific-formats-hdf5--03.en.md) | 58 |
| [HDF5 — hdf5/src/H5Ppublic.h: H5Padd_merge_committed_dtype_path … H5Punregister](operators/document-hdf5--scientific-formats-hdf5--04.en.md) | 227 |
| [HDF5 — hdf5/src/H5Rpublic.h … hdf5/src/H5VLnative.h](operators/document-hdf5--scientific-formats-hdf5--05.en.md) | 247 |
| [HDF5 — hdf5/src/H5VLpublic.h … hdf5/src/H5public.h](operators/document-hdf5--scientific-formats-hdf5--06.en.md) | 30 |

### [JSON](operators/document-json.en.md)

`document\json` · Operations: 214.

### [Map data](operators/document-map.en.md)

`document\map` · Operations: 9.

### [Document markup](operators/document-markup.en.md)

`document\markup` · Operations: 123.

### [Matrix files](operators/document-matrix.en.md)

`document\matrix` · Operations: 65.

### [netCDF](operators/document-netcdf.en.md)

`document\netcdf` · Operations: 1407.

| Section | Operations |
| --- | ---: |
| [netCDF — netcdf.h: nc__create … nc_put_vara](operators/document-netcdf--scientific-formats-netcdf--01.en.md) | 250 |
| [netCDF — netcdf.h: nc_put_vara_double … ncvarrename](operators/document-netcdf--scientific-formats-netcdf--02.en.md) | 101 |
| [netCDF — netcdf_aux.h … netcdf_vutils.h](operators/document-netcdf--scientific-formats-netcdf--03.en.md) | 132 |
| [PnetCDF — pnetcdf.h.in: cdl_hdr_close … ncmpi_get_varn_ulonglong_all](operators/document-netcdf--scientific-formats-pnetcdf--01.en.md) | 250 |
| [PnetCDF — pnetcdf.h.in: ncmpi_get_varn_ushort … ncmpi_mget_var1_uchar_all](operators/document-netcdf--scientific-formats-pnetcdf--02.en.md) | 250 |
| [PnetCDF — pnetcdf.h.in: ncmpi_mget_var1_uint … ncmpi_put_att_ubyte](operators/document-netcdf--scientific-formats-pnetcdf--03.en.md) | 250 |
| [PnetCDF — pnetcdf.h.in: ncmpi_put_att_uchar … ncmpi_wait_all](operators/document-netcdf--scientific-formats-pnetcdf--04.en.md) | 174 |

### [PDF](operators/document-pdf.en.md)

`document\pdf` · Operations: 247.

### [Data schemas](operators/document-schema.en.md)

`document\schema` · Operations: 99.

### [Spreadsheets](operators/document-sheet.en.md)

`document\sheet` · Operations: 67.

### [Tabular data](operators/document-table.en.md)

`document\table` · Operations: 19.

### [XML](operators/document-xml.en.md)

`document\xml` · Operations: 1073.

| Section | Operations |
| --- | ---: |
| [APR-util](operators/document-xml--platform-extra-apr-util.en.md) | 12 |
| [libxml2 — libxml/SAX2.h … libxml/nanohttp.h](operators/document-xml--scientific-formats-libxml2--01.en.md) | 220 |
| [libxml2 — libxml/parser.h … libxml/threads.h](operators/document-xml--scientific-formats-libxml2--02.en.md) | 223 |
| [libxml2 — libxml/tree.h … libxml/uri.h](operators/document-xml--scientific-formats-libxml2--03.en.md) | 188 |
| [libxml2 — libxml/valid.h … libxml/xmlmodule.h](operators/document-xml--scientific-formats-libxml2--04.en.md) | 202 |
| [libxml2 — libxml/xmlreader.h … libxml/xpointer.h](operators/document-xml--scientific-formats-libxml2--05.en.md) | 228 |

### [XPath](operators/document-xpath.en.md)

`document\xpath` · Operations: 158.

### [Hashing](operators/hash.en.md)

`hash` · Operations: 173.

<a id="theme-media"></a>
## Graphics, audio and interfaces

### [Audio](operators/audio.en.md)

`audio` · Operations: 1275.

| Section | Operations |
| --- | ---: |
| [cute_sound](operators/audio--bundles-extra-cute-sound.en.md) | 54 |
| [TinySoundFont](operators/audio--media-TinySoundFont.en.md) | 51 |
| [dr_flac](operators/audio--media-dr-flac.en.md) | 31 |
| [dr_mp3](operators/audio--media-dr-mp3.en.md) | 29 |
| [dr_wav](operators/audio--media-dr-wav.en.md) | 94 |
| [jo_mp1](operators/audio--media-jo-mp1.en.md) | 1 |
| [miniaudio — miniaudio/miniaudio.h: ma_aligned_free … ma_device_uninit](operators/audio--media-miniaudio--01.en.md) | 250 |
| [miniaudio — miniaudio/miniaudio.h: ma_duplex_rb_init … ma_noise_set_type](operators/audio--media-miniaudio--02.en.md) | 250 |
| [miniaudio — miniaudio/miniaudio.h: ma_noise_uninit … ma_sound_group_get_directional_attenuation_factor](operators/audio--media-miniaudio--03.en.md) | 250 |
| [miniaudio — miniaudio/miniaudio.h: ma_sound_group_get_doppler_factor … ma_waveform_uninit](operators/audio--media-miniaudio--04.en.md) | 184 |
| [minimp3](operators/audio--media-minimp3.en.md) | 23 |
| [SDL3](operators/audio--platform-extra-sdl3.en.md) | 58 |

### [Signal processing](operators/audio-dsp.en.md)

`audio\dsp` · Operations: 2390.

| Section | Operations |
| --- | ---: |
| [liquid-dsp — liquid.h: agc_crcf_copy … cpfskmod_create](operators/audio-dsp--acoustic-liquid-dsp--01.en.md) | 250 |
| [liquid-dsp — liquid.h: cpfskmod_create_gmsk … fft_run](operators/audio-dsp--acoustic-liquid-dsp--02.en.md) | 250 |
| [liquid-dsp — liquid.h: fft_shift … firpfb_crcf_create_default](operators/audio-dsp--acoustic-liquid-dsp--03.en.md) | 250 |
| [liquid-dsp — liquid.h: firpfb_crcf_create_drnyquist … iirdecim_rrrf_execute](operators/audio-dsp--acoustic-liquid-dsp--04.en.md) | 250 |
| [liquid-dsp — liquid.h: iirdecim_rrrf_execute_block … liquid_logger_close_file](operators/audio-dsp--acoustic-liquid-dsp--05.en.md) | 250 |
| [liquid-dsp — liquid.h: liquid_logger_create … msequence_advance](operators/audio-dsp--acoustic-liquid-dsp--06.en.md) | 250 |
| [liquid-dsp — liquid.h: msequence_copy … polyf_expandroots](operators/audio-dsp--acoustic-liquid-dsp--07.en.md) | 250 |
| [liquid-dsp — liquid.h: polyf_expandroots2 … resamp_rrrf_print](operators/audio-dsp--acoustic-liquid-dsp--08.en.md) | 250 |
| [liquid-dsp — liquid.h: resamp_rrrf_reset … symsync_crcf_get_tau](operators/audio-dsp--acoustic-liquid-dsp--09.en.md) | 250 |
| [liquid-dsp — liquid.h: symsync_crcf_is_locked … windowf_write](operators/audio-dsp--acoustic-liquid-dsp--10.en.md) | 140 |

### [Data over audio](operators/audio-modem.en.md)

`audio\modem` · Operations: 82.

### [CSS](operators/document-css.en.md)

`document\css` · Operations: 162.

### [DOM](operators/document-dom.en.md)

`document\dom` · Operations: 790.

| Section | Operations |
| --- | ---: |
| [libdom — dom/core/attr.h … libdom/bindings/xml/xmlparser.h](operators/document-dom--netsurf-extra-libdom--01.en.md) | 242 |
| [libdom — dom/html/html_area_element.h … dom/html/html_legend_element.h](operators/document-dom--netsurf-extra-libdom--02.en.md) | 249 |
| [libdom — dom/html/html_li_element.h … dom/html/html_tablecol_element.h](operators/document-dom--netsurf-extra-libdom--03.en.md) | 243 |
| [libdom — dom/html/html_tablerow_element.h … dom/walk.h](operators/document-dom--netsurf-extra-libdom--04.en.md) | 56 |

### [HTML](operators/document-html.en.md)

`document\html` · Operations: 70.

### [Images](operators/image.en.md)

`image` · Operations: 655.

| Section | Operations |
| --- | ---: |
| [stb](operators/image--base-stb.en.md) | 180 |
| [cute_png](operators/image--bundles-extra-cute-png.en.md) | 16 |
| [gifdec](operators/image--graphics-gifdec.en.md) | 6 |
| [libspng](operators/image--graphics-libspng.en.md) | 64 |
| [lodepng](operators/image--graphics-lodepng.en.md) | 76 |
| [msf_gif](operators/image--graphics-msf-gif.en.md) | 7 |
| [nanojpeg](operators/image--graphics-nanojpeg.en.md) | 8 |
| [olive](operators/image--graphics-olive.en.md) | 23 |
| [qoi](operators/image--graphics-qoi.en.md) | 4 |
| [tjpgdec](operators/image--graphics-tjpgdec.en.md) | 2 |
| [tpng](operators/image--graphics-tpng.en.md) | 1 |
| [jo_gif](operators/image--media-jo-gif.en.md) | 3 |
| [libwebp](operators/image--media-libwebp.en.md) | 148 |
| [libnsbmp](operators/image--netsurf-extra-libnsbmp.en.md) | 9 |
| [libnsgif](operators/image--netsurf-extra-libnsgif.en.md) | 14 |
| [SDL3](operators/image--platform-extra-sdl3.en.md) | 94 |

### [Barcodes](operators/image-barcode.en.md)

`image\barcode` · Operations: 81.

### [Image capture](operators/image-capture.en.md)

`image\capture` · Operations: 15.

### [QR codes](operators/image-code.en.md)

`image\code` · Operations: 24.

### [Graphics and GPU](operators/image-gpu.en.md)

`image\gpu` · Operations: 4018.

| Section | Operations |
| --- | ---: |
| [Sokol — lmx_sokol_backend.h … sokol/sokol_log.h](operators/image-gpu--graphics-sokol--01.en.md) | 244 |
| [Sokol — sokol/sokol_time.h … sokol/util/sokol_shape.h](operators/image-gpu--graphics-sokol--02.en.md) | 204 |
| [SDL3 — SDL3/SDL_blendmode.h … SDL3/SDL_egl.h](operators/image-gpu--platform-extra-sdl3--01.en.md) | 158 |
| [SDL3 — SDL3/SDL_gpu.h … SDL3/SDL_metal.h](operators/image-gpu--platform-extra-sdl3--02.en.md) | 100 |
| [SDL3 — SDL3/SDL_opengl.h: glAccum … glMultiTexCoord2i](operators/image-gpu--platform-extra-sdl3--03.en.md) | 250 |
| [SDL3 — SDL3/SDL_opengl.h: glMultiTexCoord2iARB … glViewport](operators/image-gpu--platform-extra-sdl3--04.en.md) | 204 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glAccumxOES … glConvolutionParameterxOES](operators/image-gpu--platform-extra-sdl3--05.en.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glConvolutionParameterxvOES … glFragmentLightModelfSGIX](operators/image-gpu--platform-extra-sdl3--06.en.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glFragmentLightModelfvSGIX … glGetPathColorGenfvNV](operators/image-gpu--platform-extra-sdl3--07.en.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glGetPathColorGenivNV … glIglooInterfaceSGIX](operators/image-gpu--platform-extra-sdl3--08.en.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glImageTransformParameterfHP … glMultiTexParameterivEXT](operators/image-gpu--platform-extra-sdl3--09.en.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glMultiTexRenderbufferEXT … glProgramUniform2i64vNV](operators/image-gpu--platform-extra-sdl3--10.en.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glProgramUniform2iEXT … glSignalSemaphoreui64NVX](operators/image-gpu--platform-extra-sdl3--11.en.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glSignalVkFenceNV … glUniform2ui64vARB](operators/image-gpu--platform-extra-sdl3--12.en.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glUniform2ui64vNV … glVertexAttrib4fvARB](operators/image-gpu--platform-extra-sdl3--13.en.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glVertexAttrib4fvNV … glWindowPos3iv](operators/image-gpu--platform-extra-sdl3--14.en.md) | 250 |
| [SDL3 — SDL3/SDL_opengl_glext.h: glWindowPos3ivARB … glWriteMaskEXT](operators/image-gpu--platform-extra-sdl3--15.en.md) | 18 |
| [SDL3 — SDL3/SDL_opengles2_gl2ext.h: glActiveShaderProgramEXT … glWaitSyncAPPLE](operators/image-gpu--platform-extra-sdl3--16.en.md) | 231 |
| [SDL3 — SDL3/SDL_render.h … SDL3/SDL_vulkan.h](operators/image-gpu--platform-extra-sdl3--17.en.md) | 109 |

### [Images in HDF5](operators/image-hdf5.en.md)

`image\hdf5` · Operations: 12.

### [Graphics scenes](operators/image-scene.en.md)

`image\scene` · Operations: 42.

### [Sprites](operators/image-sprite.en.md)

`image\sprite` · Operations: 16.

### [SVG](operators/image-svg.en.md)

`image\svg` · Operations: 3.

### [TIFF](operators/image-tiff.en.md)

`image\tiff` · Operations: 194.

### [Fonts](operators/text-font.en.md)

`text\font` · Operations: 64.

### [User interfaces](operators/ui.en.md)

`ui` · Operations: 702.

| Section | Operations |
| --- | ---: |
| [tinyfiledialogs](operators/ui--extras-tinyfiledialogs.en.md) | 24 |
| [microui](operators/ui--graphics-microui.en.md) | 63 |
| [Nuklear — nuklear/nuklear.h: nk__begin … nk_input_motion](operators/ui--graphics-nuklear--01.en.md) | 250 |
| [Nuklear — nuklear/nuklear.h: nk_input_mouse_clicked … nk_tooltipfv](operators/ui--graphics-nuklear--02.en.md) | 250 |
| [Nuklear — nuklear/nuklear.h: nk_tooltipfv_offset … nk_window_show_if](operators/ui--graphics-nuklear--03.en.md) | 67 |
| [SDL3](operators/ui--platform-extra-sdl3.en.md) | 48 |

### [Windows](operators/ui-window.en.md)

`ui\window` · Operations: 114.

### [Video](operators/video.en.md)

`video` · Operations: 251.

<a id="theme-network"></a>
## Networking and cryptography

### [Cryptography](operators/crypto.en.md)

`crypto` · Operations: 1610.

| Section | Operations |
| --- | ---: |
| [libsodium — sodium/core.h … sodium/crypto_generichash.h](operators/crypto--base-libsodium--01.en.md) | 248 |
| [libsodium — sodium/crypto_generichash_blake2b.h … sodium/crypto_pwhash_scryptsalsa208sha256.h](operators/crypto--base-libsodium--02.en.md) | 247 |
| [libsodium — sodium/crypto_scalarmult.h … sodium/utils.h](operators/crypto--base-libsodium--03.en.md) | 245 |
| [Mbed TLS — mbedtls/aes.h … mbedtls/dhm.h](operators/crypto--base-mbedtls--01.en.md) | 245 |
| [Mbed TLS — mbedtls/ecdh.h … mbedtls/pk.h](operators/crypto--base-mbedtls--02.en.md) | 249 |
| [Mbed TLS — mbedtls/pkcs12.h … psa/crypto_compat.h](operators/crypto--base-mbedtls--03.en.md) | 244 |
| [Mbed TLS — psa/crypto_extra.h … psa/crypto_values.h](operators/crypto--base-mbedtls--04.en.md) | 52 |
| [APR-util](operators/crypto--platform-extra-apr-util.en.md) | 21 |
| [monocypher](operators/crypto--systems-monocypher.en.md) | 59 |

### [Certificates](operators/crypto-certificate.en.md)

`crypto\certificate` · Operations: 77.

### [Network operations](operators/net.en.md)

`net` · Operations: 868.

| Section | Operations |
| --- | ---: |
| [curl](operators/net--base-curl.en.md) | 156 |
| [Mbed TLS](operators/net--base-mbedtls.en.md) | 13 |
| [cute_net](operators/net--bundles-extra-cute-net.en.md) | 42 |
| [lwIP — lwip/acd.h … lwip/nd6.h](operators/net--control-extra-lwip--01.en.md) | 250 |
| [lwIP — lwip/netbuf.h … lwip/timeouts.h](operators/net--control-extra-lwip--02.en.md) | 235 |
| [lwIP — lwip/udp.h: udp_bind … udp_sendto_if_src_chksum](operators/net--control-extra-lwip--03.en.md) | 20 |
| [APR](operators/net--platform-extra-apr.en.md) | 44 |
| [APR-util](operators/net--platform-extra-apr-util.en.md) | 4 |
| [dyad](operators/net--systems-dyad.en.md) | 29 |
| [enet](operators/net--systems-enet.en.md) | 75 |

### [CAN](operators/net-can.en.md)

`net\can` · Operations: 26.

### [Network service discovery](operators/net-discovery.en.md)

`net\discovery` · Operations: 44.

### [DNS](operators/net-dns.en.md)

`net\dns` · Operations: 139.

### [Network events](operators/net-event.en.md)

`net\event` · Operations: 479.

| Section | Operations |
| --- | ---: |
| [libevent — event2/buffer.h … event2/event.h](operators/net-event--network-extra-libevent--01.en.md) | 250 |
| [libevent — event2/event_compat.h … event2/util.h](operators/net-event--network-extra-libevent--02.en.md) | 211 |
| [APR](operators/net-event--platform-extra-apr.en.md) | 18 |

### [HTTP](operators/net-http.en.md)

`net\http` · Operations: 38.

### [Modbus](operators/net-modbus.en.md)

`net\modbus` · Operations: 29.

### [MQTT](operators/net-mqtt.en.md)

`net\mqtt` · Operations: 108.

### [SSH](operators/net-ssh.en.md)

`net\ssh` · Operations: 138.

### [TLS](operators/net-tls.en.md)

`net\tls` · Operations: 160.

<a id="theme-system"></a>
## System, devices and tools

### [Error-correcting codes](operators/code-channel.en.md)

`code\channel` · Operations: 42.

### [Machine-code generation](operators/code-jit.en.md)

`code\jit` · Operations: 96.

### [Program testing](operators/code-test.en.md)

`code\test` · Operations: 75.

### [Control systems](operators/control.en.md)

`control` · Operations: 2.

### [Files and directories](operators/fs.en.md)

`fs` · Operations: 264.

### [Input and output](operators/io.en.md)

`io` · Operations: 59.

### [Devices](operators/io-device.en.md)

`io\device` · Operations: 23.

### [Input devices](operators/io-input.en.md)

`io\input` · Operations: 235.

### [Operating system](operators/os.en.md)

`os` · Operations: 316.

### [Memory](operators/os-memory.en.md)

`os\memory` · Operations: 158.

### [Filesystem paths](operators/os-path.en.md)

`os\path` · Operations: 42.

### [Threads and synchronization](operators/os-thread.en.md)

`os\thread` · Operations: 327.

### [Time](operators/os-time.en.md)

`os\time` · Operations: 35.

### [Sensors](operators/sensor.en.md)

`sensor` · Operations: 70.

### [Terminal](operators/ui-terminal.en.md)

`ui\terminal` · Operations: 156.

<a id="c-adapter-use"></a>
## Using C adapters

A C group lists its catalog names and native signatures. The adjacent LMX adapter specifies its LMX inputs and result. Use the library with its matching native profile and retain the owners of buffers, resources and callbacks for the required lifetime.

The examples are copied from the adapter help. A request parameter supplies a prepared CallRequest with the native arguments described next to the listing. Direct scalar adapters accept their declared arguments. Briefs from C headers and native fixture descriptions retain their original wording.

[C-adapter contracts](../docs/core_catalog/CATALOG_FORMAT.ru.md) · [Examples and request layout](../docs/core_catalog/help/FORMAT.md) · [Standard-method catalog](../docs/core_catalog/core/inventory.lmx)

[Document catalog](catalog.en.md)
