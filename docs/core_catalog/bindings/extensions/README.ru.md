# Дополнения библиотечных адаптеров

[Каталог библиотек](../../README.ru.md)

Основные сценарии написаны на L3. Они вызывают методы LMX и получают библиотечные константы через методы соответствующего адаптера. Здесь находятся L2-обёртки для дополнительных входов C, callback-функций и точных нативных типов.

Каждый файл использует отдельное пространство имён библиотеки. Его можно подключить вместе с основным адаптером, не объявляя повторно корни `math`, `document` или `net`. Методы опубликованы через именованные сигнатуры, поэтому вызов сохраняет типы входов и результата.

Общие операции строк, памяти и файлов предоставляет [Standard](../standard.lm2). `sizeof` и `length` используются как обычные операции LMX. Данные примеров хранятся отдельно от адаптеров; например, небольшое изображение передаётся как массив байтов.

| Адаптер | Пространство имён |
| --- | --- |
| [acoustic_liquid_dsp](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Facoustic_liquid_dsp.lm2&lang=ru&ref=main#line-1) | `LiquidDspNative` |
| [archives_cmp](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Farchives_cmp.lm2&lang=ru&ref=main#line-1) | `CmpNative` |
| [archives_nanopb](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Farchives_nanopb.lm2&lang=ru&ref=main#line-1) | `NanopbNative` |
| [base_cmpfit](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_cmpfit.lm2&lang=ru&ref=main#line-1) | `CmpfitNative` |
| [base_cquadpack](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_cquadpack.lm2&lang=ru&ref=main#line-1) | `QuadpackNative` |
| [base_curl](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_curl.lm2&lang=ru&ref=main#line-1) | `CurlNative` |
| [base_decnumber](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_decnumber.lm2&lang=ru&ref=main#line-1) | `DecNumberNative` |
| [base_libsodium](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_libsodium.lm2&lang=ru&ref=main#line-1) | `SodiumNative` |
| [base_libtommath](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_libtommath.lm2&lang=ru&ref=main#line-1) | `LibTomMathNative` |
| [base_mbedtls](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_mbedtls.lm2&lang=ru&ref=main#line-1) | `MbedtlsNative` |
| [base_mpdecimal](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_mpdecimal.lm2&lang=ru&ref=main#line-1) | `MpDecimalNative` |
| [base_sljit](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_sljit.lm2&lang=ru&ref=main#line-1) | `SljitNative` |
| [base_tinyspline](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbase_tinyspline.lm2&lang=ru&ref=main#line-1) | `TinySplineNative` |
| [bundles_extra_cute_sound](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbundles_extra_cute_sound.lm2&lang=ru&ref=main#line-1) | `CuteSoundNative` |
| [bundles_extra_cute_spritebatch](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fbundles_extra_cute_spritebatch.lm2&lang=ru&ref=main#line-1) | `SpritebatchNative` |
| [channel_codes_libcorrect](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fchannel_codes_libcorrect.lm2&lang=ru&ref=main#line-1) | `CorrectNative` |
| [control_extra_coremqtt](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fcontrol_extra_coremqtt.lm2&lang=ru&ref=main#line-1) | `MqttNative` |
| [control_extra_libcanard](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fcontrol_extra_libcanard.lm2&lang=ru&ref=main#line-1) | `CanardNative` |
| [cwalk](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fcwalk.lm2&lang=ru&ref=main#line-1) | `CwalkNative` |
| [databases_hiredis](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fdatabases_hiredis.lm2&lang=ru&ref=main#line-1) | `HiredisNative` |
| [documents_cgltf](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fdocuments_cgltf.lm2&lang=ru&ref=main#line-1) | `CgltfNative` |
| [documents_gumbo](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fdocuments_gumbo.lm2&lang=ru&ref=main#line-1) | `GumboNative` |
| [documents_libyaml](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fdocuments_libyaml.lm2&lang=ru&ref=main#line-1) | `YamlNative` |
| [documents_md4c](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fdocuments_md4c.lm2&lang=ru&ref=main#line-1) | `Md4cNative` |
| [documents_pdfgen](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fdocuments_pdfgen.lm2&lang=ru&ref=main#line-1) | `PdfgenNative` |
| [embeddings_static_embeddings](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fembeddings_static_embeddings.lm2&lang=ru&ref=main#line-1) | `StaticEmbeddingsNative` |
| [extras_quirc](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fextras_quirc.lm2&lang=ru&ref=main#line-1) | `QuircNative` |
| [genann](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgenann.lm2&lang=ru&ref=main#line-1) | `GenannNative` |
| [geospatial_h3](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgeospatial_h3.lm2&lang=ru&ref=main#line-1) | `H3Native` |
| [geospatial_rtree](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgeospatial_rtree.lm2&lang=ru&ref=main#line-1) | `RtreeNative` |
| [geospatial_shapelib](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgeospatial_shapelib.lm2&lang=ru&ref=main#line-1) | `ShapelibNative` |
| [graphics_libspng](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgraphics_libspng.lm2&lang=ru&ref=main#line-1) | `SpngNative` |
| [graphics_microui](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgraphics_microui.lm2&lang=ru&ref=main#line-1) | `MicrouiNative` |
| [graphics_nanojpeg](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgraphics_nanojpeg.lm2&lang=ru&ref=main#line-1) | `NanojpegNative` |
| [graphics_qoi](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgraphics_qoi.lm2&lang=ru&ref=main#line-1) | `QoiNative` |
| [graphics_sokol](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgraphics_sokol.lm2&lang=ru&ref=main#line-1) | `SokolNative` |
| [graphics_tjpgdec](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fgraphics_tjpgdec.lm2&lang=ru&ref=main#line-1) | `TjpgNative` |
| [jansson](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fjansson.lm2&lang=ru&ref=main#line-1) | `JanssonNative` |
| [jsmn](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fjsmn.lm2&lang=ru&ref=main#line-1) | `JsmnNative` |
| [kann_kann](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fkann_kann.lm2&lang=ru&ref=main#line-1) | `KannNative` |
| [knowledge_extra_libdmtx](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fknowledge_extra_libdmtx.lm2&lang=ru&ref=main#line-1) | `DmtxNative` |
| [knowledge_extra_liblbfgs](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fknowledge_extra_liblbfgs.lm2&lang=ru&ref=main#line-1) | `LbfgsNative` |
| [knowledge_extra_libxls](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fknowledge_extra_libxls.lm2&lang=ru&ref=main#line-1) | `XlsNative` |
| [knowledge_extra_matio](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fknowledge_extra_matio.lm2&lang=ru&ref=main#line-1) | `MatioNative` |
| [knowledge_extra_pcre2](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fknowledge_extra_pcre2.lm2&lang=ru&ref=main#line-1) | `Pcre2Native` |
| [llhttp](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fllhttp.lm2&lang=ru&ref=main#line-1) | `LlhttpNative` |
| [lodepng](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Flodepng.lm2&lang=ru&ref=main#line-1) | `LodepngNative` |
| [media_TinySoundFont](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fmedia_TinySoundFont.lm2&lang=ru&ref=main#line-1) | `TinySoundFontNative` |
| [media_dr_wav](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fmedia_dr_wav.lm2&lang=ru&ref=main#line-1) | `DrWavNative` |
| [media_h264bsd](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fmedia_h264bsd.lm2&lang=ru&ref=main#line-1) | `H264bsdNative` |
| [media_miniaudio](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fmedia_miniaudio.lm2&lang=ru&ref=main#line-1) | `MiniaudioNative` |
| [media_minih264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fmedia_minih264.lm2&lang=ru&ref=main#line-1) | `Minih264Native` |
| [micro_mlp_afan_neural_network](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fmicro_mlp_afan_neural_network.lm2&lang=ru&ref=main#line-1) | `AfanNeuralNetworkNative` |
| [mpack](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fmpack.lm2&lang=ru&ref=main#line-1) | `MpackNative` |
| [netsurf_extra_libcss](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libcss.lm2&lang=ru&ref=main#line-1) | `CssNative` |
| [netsurf_extra_libdom](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libdom.lm2&lang=ru&ref=main#line-1) | `DomNative` |
| [netsurf_extra_libhubbub](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libhubbub.lm2&lang=ru&ref=main#line-1) | `HubbubNative` |
| [netsurf_extra_libnsbmp](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libnsbmp.lm2&lang=ru&ref=main#line-1) | `NsBmpNative` |
| [netsurf_extra_libnsgif](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libnsgif.lm2&lang=ru&ref=main#line-1) | `NsGifNative` |
| [netsurf_extra_libparserutils](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libparserutils.lm2&lang=ru&ref=main#line-1) | `ParserutilsNative` |
| [netsurf_extra_libsvgtiny](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libsvgtiny.lm2&lang=ru&ref=main#line-1) | `SvgtinyNative` |
| [netsurf_extra_libwapcaplet](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetsurf_extra_libwapcaplet.lm2&lang=ru&ref=main#line-1) | `WapcapletNative` |
| [network_extra_cares](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetwork_extra_cares.lm2&lang=ru&ref=main#line-1) | `CaresNative` |
| [network_extra_libevent](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnetwork_extra_libevent.lm2&lang=ru&ref=main#line-1) | `EventNative` |
| [nnabla_c_runtime_nnabla_c_runtime](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnnabla_c_runtime_nnabla_c_runtime.lm2&lang=ru&ref=main#line-1) | `NnablaNative` |
| [numeric_extra_cminpack](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnumeric_extra_cminpack.lm2&lang=ru&ref=main#line-1) | `CminpackNative` |
| [numeric_extra_imath](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnumeric_extra_imath.lm2&lang=ru&ref=main#line-1) | `ImathNative` |
| [numeric_extra_libbf](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnumeric_extra_libbf.lm2&lang=ru&ref=main#line-1) | `LibBfNative` |
| [numeric_extra_libfixmath](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnumeric_extra_libfixmath.lm2&lang=ru&ref=main#line-1) | `LibFixMathNative` |
| [numeric_extra_libtomfloat](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnumeric_extra_libtomfloat.lm2&lang=ru&ref=main#line-1) | `LibTomFloatNative` |
| [numeric_extra_pffft](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnumeric_extra_pffft.lm2&lang=ru&ref=main#line-1) | `PffftNative` |
| [numeric_extra_softfloat](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fnumeric_extra_softfloat.lm2&lang=ru&ref=main#line-1) | `SoftFloatNative` |
| [platform_extra_apr](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fplatform_extra_apr.lm2&lang=ru&ref=main#line-1) | `AprNative` |
| [platform_extra_apr_util](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fplatform_extra_apr_util.lm2&lang=ru&ref=main#line-1) | `AprUtilNative` |
| [postgresql_postgresql_libpq](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fpostgresql_postgresql_libpq.lm2&lang=ru&ref=main#line-1) | `LibpqNative` |
| [qrcodegen](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fqrcodegen.lm2&lang=ru&ref=main#line-1) | `QrcodeNative` |
| [science_extra_liblsoda](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fscience_extra_liblsoda.lm2&lang=ru&ref=main#line-1) | `LsodaNative` |
| [scientific_formats_hdf5](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fscientific_formats_hdf5.lm2&lang=ru&ref=main#line-1) | `Hdf5Native` |
| [scientific_formats_libxml2](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fscientific_formats_libxml2.lm2&lang=ru&ref=main#line-1) | `LibxmlNative` |
| [scientific_formats_netcdf](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fscientific_formats_netcdf.lm2&lang=ru&ref=main#line-1) | `NetcdfNative` |
| [scientific_formats_pnetcdf](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fscientific_formats_pnetcdf.lm2&lang=ru&ref=main#line-1) | `PnetcdfNative` |
| [sqlite3](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fsqlite3.lm2&lang=ru&ref=main#line-1) | `SqliteNative` |
| [storage_extra_fatfs](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fstorage_extra_fatfs.lm2&lang=ru&ref=main#line-1) | `FatfsNative` |
| [storage_extra_flashdb](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fstorage_extra_flashdb.lm2&lang=ru&ref=main#line-1) | `FlashdbNative` |
| [storage_extra_heatshrink](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fstorage_extra_heatshrink.lm2&lang=ru&ref=main#line-1) | `HeatshrinkNative` |
| [storage_extra_littlefs](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fstorage_extra_littlefs.lm2&lang=ru&ref=main#line-1) | `LittlefsNative` |
| [storage_extra_qcbor](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fstorage_extra_qcbor.lm2&lang=ru&ref=main#line-1) | `QcborNative` |
| [storage_extra_spiffs](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fstorage_extra_spiffs.lm2&lang=ru&ref=main#line-1) | `SpiffsNative` |
| [storage_extra_tinycbor](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fstorage_extra_tinycbor.lm2&lang=ru&ref=main#line-1) | `TinyCborNative` |
| [systems_dyad](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fsystems_dyad.lm2&lang=ru&ref=main#line-1) | `DyadNative` |
| [systems_enet](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fsystems_enet.lm2&lang=ru&ref=main#line-1) | `EnetNative` |
| [systems_libssh2](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fsystems_libssh2.lm2&lang=ru&ref=main#line-1) | `SshNative` |
| [systems_microtar](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fsystems_microtar.lm2&lang=ru&ref=main#line-1) | `MicrotarNative` |
| [systems_tinycthread](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fsystems_tinycthread.lm2&lang=ru&ref=main#line-1) | `TinycthreadNative` |
| [tensors_utensil](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Ftensors_utensil.lm2&lang=ru&ref=main#line-1) | `UtensilNative` |
| [text_hash_extra_inih](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Ftext_hash_extra_inih.lm2&lang=ru&ref=main#line-1) | `InihNative` |
| [text_hash_extra_libtess2](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Ftext_hash_extra_libtess2.lm2&lang=ru&ref=main#line-1) | `LibTess2Native` |
| [text_hash_extra_libunibreak](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Ftext_hash_extra_libunibreak.lm2&lang=ru&ref=main#line-1) | `UnibreakNative` |
| [xlsxio_expat](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fxlsxio_expat.lm2&lang=ru&ref=main#line-1) | `ExpatNative` |
| [xlsxio_minizip](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fxlsxio_minizip.lm2&lang=ru&ref=main#line-1) | `MinizipNative` |
| [xlsxio_xlsxio](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fxlsxio_xlsxio.lm2&lang=ru&ref=main#line-1) | `XlsxioNative` |
| [xxhash_modern](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fxxhash_modern.lm2&lang=ru&ref=main#line-1) | `XxhashNative` |
| [yxml](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fyxml.lm2&lang=ru&ref=main#line-1) | `YxmlNative` |
| [zstd](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fextensions%2Fzstd.lm2&lang=ru&ref=main#line-1) | `ZstdNative` |
