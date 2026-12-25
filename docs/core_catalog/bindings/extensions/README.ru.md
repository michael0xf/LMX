# Дополнения библиотечных адаптеров

[Каталог библиотек](../../README.ru.md)

Основные сценарии написаны на L3. Они вызывают методы LMX и получают библиотечные константы через методы соответствующего адаптера. Здесь находятся L2-обёртки для дополнительных входов C, callback-функций и точных нативных типов.

Каждый файл использует отдельное пространство имён библиотеки. Его можно подключить вместе с основным адаптером, не объявляя повторно корни `math`, `document` или `net`. Методы опубликованы через именованные сигнатуры, поэтому вызов сохраняет типы входов и результата.

Общие операции строк, памяти и файлов предоставляет [standard](../standard.lm2). `sizeof` и `length` используются как обычные операции LMX. Данные примеров хранятся отдельно от адаптеров; например, небольшое изображение передаётся как массив байтов.

| Адаптер | Пространство имён |
| --- | --- |
| [acoustic_liquid_dsp](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Facoustic_liquid_dsp.lm2&lang=ru&ref=main#line-1) | `acoustic_liquid_dsp` |
| [archives_cmp](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Farchives_cmp.lm2&lang=ru&ref=main#line-1) | `archives_cmp` |
| [archives_nanopb](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Farchives_nanopb.lm2&lang=ru&ref=main#line-1) | `archives_nanopb` |
| [base_cmpfit](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_cmpfit.lm2&lang=ru&ref=main#line-1) | `base_cmpfit` |
| [base_cquadpack](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_cquadpack.lm2&lang=ru&ref=main#line-1) | `base_cquadpack` |
| [base_curl](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_curl.lm2&lang=ru&ref=main#line-1) | `base_curl` |
| [base_decnumber](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_decnumber.lm2&lang=ru&ref=main#line-1) | `base_decnumber` |
| [base_libsodium](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_libsodium.lm2&lang=ru&ref=main#line-1) | `base_libsodium` |
| [base_libtommath](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_libtommath.lm2&lang=ru&ref=main#line-1) | `base_libtommath` |
| [base_mbedtls](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_mbedtls.lm2&lang=ru&ref=main#line-1) | `base_mbedtls` |
| [base_mpdecimal](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_mpdecimal.lm2&lang=ru&ref=main#line-1) | `base_mpdecimal` |
| [base_sljit](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_sljit.lm2&lang=ru&ref=main#line-1) | `base_sljit` |
| [base_tinyspline](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_tinyspline.lm2&lang=ru&ref=main#line-1) | `base_tinyspline` |
| [bundles_extra_cute_sound](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbundles_extra_cute_sound.lm2&lang=ru&ref=main#line-1) | `bundles_extra_cute_sound` |
| [bundles_extra_cute_spritebatch](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbundles_extra_cute_spritebatch.lm2&lang=ru&ref=main#line-1) | `bundles_extra_cute_spritebatch` |
| [channel_codes_libcorrect](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fchannel_codes_libcorrect.lm2&lang=ru&ref=main#line-1) | `channel_codes_libcorrect` |
| [control_extra_coremqtt](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fcontrol_extra_coremqtt.lm2&lang=ru&ref=main#line-1) | `control_extra_coremqtt` |
| [control_extra_libcanard](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fcontrol_extra_libcanard.lm2&lang=ru&ref=main#line-1) | `control_extra_libcanard` |
| [cwalk](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fcwalk.lm2&lang=ru&ref=main#line-1) | `cwalk` |
| [databases_hiredis](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fdatabases_hiredis.lm2&lang=ru&ref=main#line-1) | `databases_hiredis` |
| [documents_cgltf](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fdocuments_cgltf.lm2&lang=ru&ref=main#line-1) | `documents_cgltf` |
| [documents_gumbo](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fdocuments_gumbo.lm2&lang=ru&ref=main#line-1) | `documents_gumbo` |
| [documents_libyaml](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fdocuments_libyaml.lm2&lang=ru&ref=main#line-1) | `documents_libyaml` |
| [documents_md4c](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fdocuments_md4c.lm2&lang=ru&ref=main#line-1) | `documents_md4c` |
| [documents_pdfgen](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fdocuments_pdfgen.lm2&lang=ru&ref=main#line-1) | `documents_pdfgen` |
| [embeddings_static_embeddings](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fembeddings_static_embeddings.lm2&lang=ru&ref=main#line-1) | `embeddings_static_embeddings` |
| [extras_quirc](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fextras_quirc.lm2&lang=ru&ref=main#line-1) | `extras_quirc` |
| [genann](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgenann.lm2&lang=ru&ref=main#line-1) | `genann` |
| [geospatial_h3](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgeospatial_h3.lm2&lang=ru&ref=main#line-1) | `geospatial_h3` |
| [geospatial_rtree](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgeospatial_rtree.lm2&lang=ru&ref=main#line-1) | `geospatial_rtree` |
| [geospatial_shapelib](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgeospatial_shapelib.lm2&lang=ru&ref=main#line-1) | `geospatial_shapelib` |
| [graphics_libspng](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgraphics_libspng.lm2&lang=ru&ref=main#line-1) | `graphics_libspng` |
| [graphics_microui](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgraphics_microui.lm2&lang=ru&ref=main#line-1) | `graphics_microui` |
| [graphics_nanojpeg](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgraphics_nanojpeg.lm2&lang=ru&ref=main#line-1) | `graphics_nanojpeg` |
| [graphics_qoi](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgraphics_qoi.lm2&lang=ru&ref=main#line-1) | `graphics_qoi` |
| [graphics_sokol](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgraphics_sokol.lm2&lang=ru&ref=main#line-1) | `graphics_sokol` |
| [graphics_tjpgdec](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgraphics_tjpgdec.lm2&lang=ru&ref=main#line-1) | `graphics_tjpgdec` |
| [jansson](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fjansson.lm2&lang=ru&ref=main#line-1) | `jansson` |
| [jsmn](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fjsmn.lm2&lang=ru&ref=main#line-1) | `jsmn` |
| [kann_kann](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fkann_kann.lm2&lang=ru&ref=main#line-1) | `kann_kann` |
| [knowledge_extra_libdmtx](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fknowledge_extra_libdmtx.lm2&lang=ru&ref=main#line-1) | `knowledge_extra_libdmtx` |
| [knowledge_extra_liblbfgs](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fknowledge_extra_liblbfgs.lm2&lang=ru&ref=main#line-1) | `knowledge_extra_liblbfgs` |
| [knowledge_extra_libxls](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fknowledge_extra_libxls.lm2&lang=ru&ref=main#line-1) | `knowledge_extra_libxls` |
| [knowledge_extra_matio](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fknowledge_extra_matio.lm2&lang=ru&ref=main#line-1) | `knowledge_extra_matio` |
| [knowledge_extra_pcre2](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fknowledge_extra_pcre2.lm2&lang=ru&ref=main#line-1) | `knowledge_extra_pcre2` |
| [llhttp](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fllhttp.lm2&lang=ru&ref=main#line-1) | `llhttp` |
| [lodepng](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Flodepng.lm2&lang=ru&ref=main#line-1) | `lodepng` |
| [media_tinysoundfont](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fmedia_tinysoundfont.lm2&lang=ru&ref=main#line-1) | `media_tinysoundfont` |
| [media_dr_wav](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fmedia_dr_wav.lm2&lang=ru&ref=main#line-1) | `media_dr_wav` |
| [media_h264bsd](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fmedia_h264bsd.lm2&lang=ru&ref=main#line-1) | `media_h264bsd` |
| [media_miniaudio](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fmedia_miniaudio.lm2&lang=ru&ref=main#line-1) | `media_miniaudio` |
| [media_minih264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fmedia_minih264.lm2&lang=ru&ref=main#line-1) | `media_minih264` |
| [micro_mlp_afan_neural_network](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fmicro_mlp_afan_neural_network.lm2&lang=ru&ref=main#line-1) | `micro_mlp_afan_neural_network` |
| [mpack](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fmpack.lm2&lang=ru&ref=main#line-1) | `mpack` |
| [netsurf_extra_libcss](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libcss.lm2&lang=ru&ref=main#line-1) | `netsurf_extra_libcss` |
| [netsurf_extra_libdom](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libdom.lm2&lang=ru&ref=main#line-1) | `netsurf_extra_libdom` |
| [netsurf_extra_libhubbub](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libhubbub.lm2&lang=ru&ref=main#line-1) | `netsurf_extra_libhubbub` |
| [netsurf_extra_libnsbmp](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libnsbmp.lm2&lang=ru&ref=main#line-1) | `netsurf_extra_libnsbmp` |
| [netsurf_extra_libnsgif](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libnsgif.lm2&lang=ru&ref=main#line-1) | `netsurf_extra_libnsgif` |
| [netsurf_extra_libparserutils](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libparserutils.lm2&lang=ru&ref=main#line-1) | `netsurf_extra_libparserutils` |
| [netsurf_extra_libsvgtiny](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libsvgtiny.lm2&lang=ru&ref=main#line-1) | `netsurf_extra_libsvgtiny` |
| [netsurf_extra_libwapcaplet](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libwapcaplet.lm2&lang=ru&ref=main#line-1) | `netsurf_extra_libwapcaplet` |
| [network_extra_cares](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetwork_extra_cares.lm2&lang=ru&ref=main#line-1) | `network_extra_cares` |
| [network_extra_libevent](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetwork_extra_libevent.lm2&lang=ru&ref=main#line-1) | `network_extra_libevent` |
| [nnabla_c_runtime_nnabla_c_runtime](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnnabla_c_runtime_nnabla_c_runtime.lm2&lang=ru&ref=main#line-1) | `nnabla_c_runtime_nnabla_c_runtime` |
| [numeric_extra_cminpack](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnumeric_extra_cminpack.lm2&lang=ru&ref=main#line-1) | `numeric_extra_cminpack` |
| [numeric_extra_imath](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnumeric_extra_imath.lm2&lang=ru&ref=main#line-1) | `numeric_extra_imath` |
| [numeric_extra_libbf](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnumeric_extra_libbf.lm2&lang=ru&ref=main#line-1) | `numeric_extra_libbf` |
| [numeric_extra_libfixmath](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnumeric_extra_libfixmath.lm2&lang=ru&ref=main#line-1) | `numeric_extra_libfixmath` |
| [numeric_extra_libtomfloat](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnumeric_extra_libtomfloat.lm2&lang=ru&ref=main#line-1) | `numeric_extra_libtomfloat` |
| [numeric_extra_pffft](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnumeric_extra_pffft.lm2&lang=ru&ref=main#line-1) | `numeric_extra_pffft` |
| [numeric_extra_softfloat](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnumeric_extra_softfloat.lm2&lang=ru&ref=main#line-1) | `numeric_extra_softfloat` |
| [platform_extra_apr](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fplatform_extra_apr.lm2&lang=ru&ref=main#line-1) | `platform_extra_apr` |
| [platform_extra_apr_util](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fplatform_extra_apr_util.lm2&lang=ru&ref=main#line-1) | `platform_extra_apr_util` |
| [postgresql_postgresql_libpq](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fpostgresql_postgresql_libpq.lm2&lang=ru&ref=main#line-1) | `postgresql_postgresql_libpq` |
| [qrcodegen](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fqrcodegen.lm2&lang=ru&ref=main#line-1) | `qrcodegen` |
| [science_extra_liblsoda](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fscience_extra_liblsoda.lm2&lang=ru&ref=main#line-1) | `science_extra_liblsoda` |
| [scientific_formats_hdf5](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fscientific_formats_hdf5.lm2&lang=ru&ref=main#line-1) | `scientific_formats_hdf5` |
| [scientific_formats_libxml2](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fscientific_formats_libxml2.lm2&lang=ru&ref=main#line-1) | `scientific_formats_libxml2` |
| [scientific_formats_netcdf](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fscientific_formats_netcdf.lm2&lang=ru&ref=main#line-1) | `scientific_formats_netcdf` |
| [scientific_formats_pnetcdf](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fscientific_formats_pnetcdf.lm2&lang=ru&ref=main#line-1) | `scientific_formats_pnetcdf` |
| [sqlite3](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fsqlite3.lm2&lang=ru&ref=main#line-1) | `sqlite3` |
| [storage_extra_fatfs](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fstorage_extra_fatfs.lm2&lang=ru&ref=main#line-1) | `storage_extra_fatfs` |
| [storage_extra_flashdb](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fstorage_extra_flashdb.lm2&lang=ru&ref=main#line-1) | `storage_extra_flashdb` |
| [storage_extra_heatshrink](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fstorage_extra_heatshrink.lm2&lang=ru&ref=main#line-1) | `storage_extra_heatshrink` |
| [storage_extra_littlefs](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fstorage_extra_littlefs.lm2&lang=ru&ref=main#line-1) | `storage_extra_littlefs` |
| [storage_extra_qcbor](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fstorage_extra_qcbor.lm2&lang=ru&ref=main#line-1) | `storage_extra_qcbor` |
| [storage_extra_spiffs](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fstorage_extra_spiffs.lm2&lang=ru&ref=main#line-1) | `storage_extra_spiffs` |
| [storage_extra_tinycbor](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fstorage_extra_tinycbor.lm2&lang=ru&ref=main#line-1) | `storage_extra_tinycbor` |
| [systems_dyad](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fsystems_dyad.lm2&lang=ru&ref=main#line-1) | `systems_dyad` |
| [systems_enet](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fsystems_enet.lm2&lang=ru&ref=main#line-1) | `systems_enet` |
| [systems_libssh2](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fsystems_libssh2.lm2&lang=ru&ref=main#line-1) | `systems_libssh2` |
| [systems_microtar](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fsystems_microtar.lm2&lang=ru&ref=main#line-1) | `systems_microtar` |
| [systems_tinycthread](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fsystems_tinycthread.lm2&lang=ru&ref=main#line-1) | `systems_tinycthread` |
| [tensors_utensil](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Ftensors_utensil.lm2&lang=ru&ref=main#line-1) | `tensors_utensil` |
| [text_hash_extra_inih](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Ftext_hash_extra_inih.lm2&lang=ru&ref=main#line-1) | `text_hash_extra_inih` |
| [text_hash_extra_libtess2](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Ftext_hash_extra_libtess2.lm2&lang=ru&ref=main#line-1) | `text_hash_extra_libtess2` |
| [text_hash_extra_libunibreak](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Ftext_hash_extra_libunibreak.lm2&lang=ru&ref=main#line-1) | `text_hash_extra_libunibreak` |
| [xlsxio_expat](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fxlsxio_expat.lm2&lang=ru&ref=main#line-1) | `xlsxio_expat` |
| [xlsxio_minizip](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fxlsxio_minizip.lm2&lang=ru&ref=main#line-1) | `xlsxio_minizip` |
| [xlsxio_xlsxio](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fxlsxio_xlsxio.lm2&lang=ru&ref=main#line-1) | `xlsxio_xlsxio` |
| [xxhash_modern](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fxxhash_modern.lm2&lang=ru&ref=main#line-1) | `xxhash_modern` |
| [yxml](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fyxml.lm2&lang=ru&ref=main#line-1) | `yxml` |
| [zstd](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fzstd.lm2&lang=ru&ref=main#line-1) | `zstd` |
