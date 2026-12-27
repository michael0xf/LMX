# Лицензии и вложенные зависимости C99

[Исходные сведения](SOURCES.json) · [Языки и инструменты](BUILD_LANGUAGES.ru.md) · [Пакеты исходников](portable/README.ru.md) · [Commander](../../docs/com.mtk.map/http/network/kit/DEPENDENCIES.ru.md)

В реестре 185 записей. Две из них, utf8proc и uthash, используют файлы из mongo-c-driver. Повторно хранить исходники для них не нужно. [Trilogy](vendor/trilogy/UPSTREAM.md) учтена отдельно. Ниже перечислены условия, которые легко упустить, если прочитать только название лицензии в корне библиотеки.

Для отбора рассматриваем разрешительные лицензии вместе с MIT, сохраняя условия каждого автора. Выбор одной из альтернатив обозначен в описании пакета. При сочетании лицензий остаются все применимые уведомления. Пометка об общественном достоянии воспроизводит заявление поставщика. Сводка помогает отбирать файлы для сборки и не меняет их лицензию.

## Что не включаем в компактную поставку автоматически

| Компонент | Как поступить |
|---|---|
| [Mint](vendor/mint/LICENSING_STATUS.txt), [afan Neural Network](vendor/afan_neural_network/LICENSING_STATUS.txt) | В закреплённых версиях нет найденного разрешения. Оба имеют `NOASSERTION`. Сборщик пакетов отклоняет такие записи. |
| [Cephes](vendor/cephes/readme) | В тексте разрешено свободное использование. Для распространения изменённых копий следует уточнить условия. |
| [c-ares для Apple](vendor/cares/src/lib/thirdparty/apple/dnsinfo.h) | Заголовок под APSL 2.0 нужен порту Apple. Из пакета `cares` исключены и заголовок, и использующая его реализация. На Mac у Commander по умолчанию системный DNS. |
| [Linmath](vendor/linmath/LICENCE), [libtomfloat](vendor/libtomfloat) | У первого WTFPL, у второго есть альтернатива с заявлением об общественном достоянии. Учитывать отдельно при выборе профиля поставки. |
| [Библиотеки Windows](prebuilt/windows-x86_64/runtime) | DLL winpthreads и libpq имеют собственные уведомления, в том числе об окружении MinGW. Готовые DLL в пакеты исходников не входят. |
| Шрифты | MIT у [растеризатора](vendor/stb/LICENSE) не определяет условия для файла TTF. Встроенный шрифт и его лицензию выбирает сборщик окна. |

## Где у одной библиотеки несколько наборов условий

| Вход | Что ещё входит |
|---|---|
| [c-ares](vendor/cares/LICENSE.md) | MIT, уведомления ISC в [inet_ntop](vendor/cares/src/lib/inet_ntop.c) и [inet_net_pton](vendor/cares/src/lib/inet_net_pton.c), BSD-3-Clause в [сортировке адресов](vendor/cares/src/lib/ares_sortaddrinfo.c). Для Apple см. выше. |
| [libcurl](vendor/curl/COPYING), [libsodium](vendor/libsodium/LICENSE) | В curl отдельные уведомления в преобразованиях адресов и MD4/MD5. В libsodium кроме ISC есть BSD у SHA-256, CC0 у Argon2 и BLAKE2 и отдельные авторские указания. [Сборщик уведомлений](../../docs/com.mtk.map/http/network/kit/licenses.sh) перечисляет файлы. |
| [Mbed TLS](vendor/mbedtls/LICENSE), [OpenSSL 3](vendor/openssl/LICENSE.txt) | Apache-2.0. У Mbed TLS проверять выбранные реализации в `3rdparty`. Исходники OpenSSL сохраняют авторские уведомления. Сборщик комплекта использует приложенную лицензию. Для изменённых исходников отметить изменения и сохранить относящиеся к ним уведомления. |
| [MongoDB](vendor/mongo_c_driver/THIRD_PARTY_NOTICES) | У [libbson](vendor/mongo_c_driver/src/libbson/THIRD_PARTY_NOTICES) и [libmongoc](vendor/mongo_c_driver/src/libmongoc/THIRD_PARTY_NOTICES) собственные перечни. В дереве также есть jsonsl, uthash, utf8proc и zlib 1.3.1. В комплекте Commander для компрессии подключена отдельная zlib. |
| [libpq](vendor/postgresql/THIRD_PARTY_NOTICES.txt), [Trilogy](vendor/trilogy/LICENSE) | У libpq кроме PostgreSQL есть вспомогательный код под ISC и BSD. У Trilogy основная лицензия MIT. Во всех трёх сетевых клиентах Commander к этому добавляется OpenSSL 3. |
| [WebP](vendor/libwebp/COPYING) | К BSD прилагается [патентное разрешение](vendor/libwebp/PATENTS). Сохраняются оба текста. |
| [utf8proc](vendor/mongo_c_driver/src/utf8proc-2.11.3/LICENSE.md), [libunibreak](vendor/libunibreak/UNICODE_LICENSE.txt) | Отдельные условия действуют на таблицы Unicode. У [libvterm](vendor/libvterm/src/unicode.c) и [isocline](vendor/isocline/src/wcwidth.c) есть разрешение Markus Kuhn на код определения ширины символов. |
| [MINPACK и CMPFIT](vendor/cmpfit/DISCLAIMER) | При распространении учитывать требование об упоминании Чикагского университета. У CMINPACK см. его отдельное уведомление ниже. |
| [Zstandard](vendor/zstd/LICENSE), [Monocypher](vendor/monocypher/LICENCE.md), [stb](vendor/stb/LICENSE), [dr_libs](vendor/dr_libs/LICENSE) | Для пакетов выбраны соответственно BSD-3-Clause, BSD-2-Clause, MIT и MIT-0. Альтернативы и исходные комментарии сохранены. |
| [HDF5](vendor/hdf5/LICENSE), PnetCDF, netCDF, MATIO, TIFF, PCRE2 | Учитывать встроенные реализации, Unicode, условия упоминания и исключения для отдельных файлов. У HDF5 отдельно указан сгенерированный каркас Bison. |
| Сценарии сборки | Лицензии `configure`, config.guess и других вспомогательных файлов надо учитывать, если их распространяют. Сведения о них есть в `build_script_licensing` и `embedded_notices` реестра. В компактные пакеты эти сценарии не входят. |

## Реестр по группам

Значки ссылок в таблице ведут к сохранённым лицензиям или сведениям о статусе. Полные адреса исходников, версии, коммиты, хеши известных архивов и дополнительные уведомления находятся в [SOURCES.json](SOURCES.json). Текст строки относится к полной исходной записи. Для конкретного архива проверяйте также `UPSTREAM.url` и заголовки выбранных файлов.

| Условия по реестру | Записей | Библиотеки |
|---|---:|---|
| MIT | 66 | [cglm](vendor/cglm/LICENSE), [cgltf](vendor/cgltf/LICENSE), [cjson](vendor/cjson/LICENSE), [cmp](vendor/cmp/LICENSE), [coremqtt](vendor/coremqtt/LICENSE), [cquadpack](vendor/cquadpack/LICENSE), [cwalk](vendor/cwalk/LICENSE.md), [dyad](vendor/dyad/LICENSE), [enet](vendor/enet/LICENSE), [ezxml](vendor/ezxml/license.txt), [fast_obj](vendor/fast_obj/LICENSE), [fixkalman](vendor/fixkalman/LICENSE), [fp16](vendor/fp16/LICENSE), [fusion](vendor/fusion/LICENSE.md), [geodesic](vendor/geodesic/LICENSE.txt), [imath](vendor/imath/LICENSE), [jsmn](vendor/jsmn/LICENSE), [kann](vendor/kann/LICENSE.txt), [libbf](vendor/libbf/LICENSE), [libcss](vendor/libcss/COPYING), [libdivsufsort](vendor/libdivsufsort/LICENSE), [libdom](vendor/libdom/COPYING), [libfixmath](vendor/libfixmath/LICENSE), [libfixmatrix](vendor/libfixmatrix/LICENSE), [libhubbub](vendor/libhubbub/COPYING), [liblbfgs](vendor/liblbfgs/COPYING), [liblsoda](vendor/liblsoda/LICENSE), [libnsbmp](vendor/libnsbmp/COPYING), [libnsgif](vendor/libnsgif/COPYING), [libparserutils](vendor/libparserutils/COPYING), [libsvgtiny](vendor/libsvgtiny/COPYING), [libwapcaplet](vendor/libwapcaplet/COPYING), [libxml2](vendor/libxml2/Copyright), [libyaml](vendor/libyaml/License), [liquid_dsp](vendor/liquid_dsp/LICENSE), [llhttp](vendor/llhttp/LICENSE), [md4c](vendor/md4c/LICENSE.md), [microtar](vendor/microtar/LICENSE), [microui](vendor/microui/LICENSE), [miniz](vendor/miniz/LICENSE), [minmea](vendor/minmea/LICENSE.MIT), [mpack](vendor/mpack/LICENSE), [nanojpeg](vendor/nanojpeg/LICENSE_NOTICE.txt), [nanomodbus](vendor/nanomodbus/LICENSE), [olive](vendor/olive/LICENSE), [pid](vendor/pid/LICENSE), [pl_mpeg](vendor/pl_mpeg/LICENSE_DECLARATION.txt), [qoi](vendor/qoi/LICENSE), [qrcodegen](vendor/qrcodegen/LICENSE_NOTICE.txt), [rtree](vendor/rtree/LICENSE), [shapelib](vendor/shapelib/LICENSE-MIT), [sobol](vendor/sobol/LICENSE_DECLARATION.txt), [sparse_grid_hw](vendor/sparse_grid_hw/LICENSE_DECLARATION.txt), [spiffs](vendor/spiffs/LICENSE), [sqlite_vec](vendor/sqlite_vec_amalgamation/LICENSE-MIT), [static_embeddings](extensions/embeddings/LICENSE), [stc](vendor/stc/LICENSE), [stroud_rule](vendor/stroud_rule/LICENSE_DECLARATION.txt), [tinn](vendor/tinn/LICENSE), [tinycbor](vendor/tinycbor/LICENSE), [tinyspline](vendor/tinyspline/LICENSE), [tomlc99](vendor/tomlc99/LICENSE), [trilogy](vendor/trilogy/LICENSE), [whereami](vendor/whereami/LICENSE.MIT), [xlsxio](vendor/xlsxio/LICENSE.txt), [yxml](vendor/yxml/COPYING) |
| BSD-3-Clause | 13 | [hiredis](vendor/hiredis/COPYING), [inih](vendor/inih/LICENSE.txt), [kissfft](vendor/kissfft/COPYING), [libccd](vendor/libccd/BSD-LICENSE), [libcorrect](vendor/libcorrect/LICENSE), [libssh2](vendor/libssh2/COPYING), [littlefs](vendor/littlefs/LICENSE.md), [qcbor](vendor/qcbor/LICENSE), [quiet](vendor/quiet/LICENSE), [softfloat](vendor/softfloat/COPYING.txt), [tlsf](vendor/tlsf/LICENSE_NOTICE.txt), [wavelib](vendor/wavelib/COPYRIGHT), [zstd](vendor/zstd/LICENSE) |
| Apache-2.0 | 9 | [flashdb](vendor/flashdb/LICENSE), [gumbo](vendor/gumbo/COPYING), [h3](vendor/h3/LICENSE), [mbedtls](vendor/mbedtls/LICENSE), [nnabla_c_runtime](vendor/nnabla_c_runtime/LICENSE), [nnom](vendor/nnom/LICENSE), [openssl](vendor/openssl/LICENSE.txt), [ryu](vendor/ryu/LICENSE-Apache2), [utensil](vendor/utensil/LICENSE) |
| BSD-2-Clause | 8 | [libdmtx](vendor/libdmtx/LICENSE), [libspng](vendor/libspng/LICENSE), [libxls](vendor/libxls/LICENSE), [lz4](vendor/lz4/lib/LICENSE), [mpdecimal](vendor/mpdecimal/COPYRIGHT.txt), [sljit](vendor/sljit/LICENSE), [tinydir](vendor/tinydir/COPYING), [xxhash_modern](vendor/xxhash/LICENSE) |
| zlib (selected alternative, public-domain alternative also retained) | 7 | [cute_aseprite](vendor/cute_headers/LICENSE), [cute_c2](vendor/cute_headers/LICENSE), [cute_png](vendor/cute_headers/LICENSE), [cute_sound](vendor/cute_headers/LICENSE), [cute_spritebatch](vendor/cute_headers/LICENSE), [cute_sync](vendor/cute_headers/LICENSE), [cute_tiled](vendor/cute_headers/LICENSE) |
| Unlicense | 6 | [libtommath](vendor/libtommath/LICENSE), [mdns](vendor/mdns/LICENSE), [pdfgen](vendor/pdfgen/LICENSE), [sgp4](vendor/sgp4/LICENSE), [tiny_regex_c](vendor/tiny_regex_c/LICENSE), [utf8](vendor/utf8/LICENSE) |
| ISC | 4 | [heatshrink](vendor/heatshrink/LICENSE), [libsodium](vendor/libsodium/LICENSE), [nestegg](vendor/nestegg/LICENSE), [quirc](vendor/quirc/LICENSE) |
| Unlicense OR MIT-0 | 4 | [dr_flac](vendor/dr_libs/LICENSE), [dr_mp3](vendor/dr_libs/LICENSE), [dr_wav](vendor/dr_libs/LICENSE), [miniaudio](vendor/miniaudio/LICENSE) |
| Zlib | 4 | [genann](vendor/genann/LICENSE), [nanopb](vendor/nanopb/LICENSE.txt), [tinycthread](vendor/tinycthread/LICENSE_NOTICE.txt), [tinyfiledialogs](vendor/tinyfiledialogs/LICENSE_NOTICE.txt) |
| LicenseRef-Public-Domain-Jon-Olick | 3 | [jo_gif](vendor/jo_gif/PUBLIC_DOMAIN_NOTICE.txt), [jo_mp1](vendor/jo_mp1/PUBLIC_DOMAIN_NOTICE.txt), [jo_mpeg](vendor/jo_mpeg/PUBLIC_DOMAIN_NOTICE.txt) |
| Apache-2.0, bundled permissive notices retained | 2 | [apr](vendor/apr/LICENSE), [apr_util](vendor/apr-util/LICENSE) |
| CC0-1.0 | 2 | [minih264](vendor/minih264/LICENSE), [minimp3](vendor/minimp3/LICENSE) |
| MIT AND LicenseRef-Markus-Kuhn-wcwidth-permissive | 2 | [isocline](vendor/isocline/LICENSE), [libvterm](vendor/libvterm/LICENSE) |
| MIT OR Unlicense | 2 | [msf_gif](vendor/msf_gif/LICENSE_NOTICE.txt), [nuklear](vendor/nuklear/LICENSE) |
| NOASSERTION | 2 | [afan_neural_network](vendor/afan_neural_network/LICENSING_STATUS.txt), [mint](vendor/mint/LICENSING_STATUS.txt) |
| zlib | 2 | [lodepng](vendor/lodepng/LICENSE), [sokol](vendor/sokol/LICENSE) |
| Apache-2.0 AND MIT | 1 | [h264bsd](vendor/h264bsd/LICENSE.md) |
| Apache-2.0 OR MIT | 1 | [pcg-c](vendor/pcg-c/LICENSE-MIT.txt) |
| Apache-2.0 plus bundled third-party notices | 1 | [mongo_c_driver](vendor/mongo_c_driver/COPYING) |
| Apache-2.0 with optional exceptions, embedded MD5 Zlib-style and SHA-256 BSD-3-Clause notices, CC0-1.0 ICC data | 1 | [pdfio](vendor/pdfio/LICENSE) |
| BSD-1-Clause | 1 | [uthash](vendor/mongo_c_driver/src/uthash/uthash-2.3.0/LICENSE) |
| BSD-2-Clause AND CC0-1.0 AND LicenseRef-snprintf-permissive | 1 | [matio](vendor/matio/COPYING) |
| BSD-2-Clause OR CC0-1.0 | 1 | [monocypher](vendor/monocypher/LICENCE.md) |
| BSD-3-Clause (ERFA/SOFA-derived notice retained) | 1 | [erfa](vendor/erfa/LICENSE) |
| BSD-3-Clause + ISC/BSD | 1 | [libevent](vendor/libevent/LICENSE) |
| BSD-3-Clause AND LicenseRef-WebM-Patent-Grant | 1 | [libwebp](vendor/libwebp/COPYING) |
| BSD-3-Clause WITH PCRE2-exception, retained JIT source notices BSD-2-Clause | 1 | [pcre2](vendor/pcre2/LICENCE.md) |
| BSD-3-Clause, HL generated Bison parser skeleton with explicit exception | 1 | [hdf5](vendor/hdf5/LICENSE) |
| BSD-3-Clause, required ppp_impl.h also retains permissive MBSI/Global Election Systems notice | 1 | [lwip](vendor/lwip/COPYING) |
| BSD-like NCAR/UCAR (3 conditions) | 1 | [pffft](vendor/pffft/LICENSE.txt) |
| ChaN permissive notice | 1 | [tjpgdec](vendor/tjpgdec/LICENSE_NOTICE.txt) |
| curl, COPYING retained | 1 | [curl](vendor/curl/COPYING) |
| ICU License (ICU 1.8.1 and later) | 1 | [decnumber](vendor/decnumber/ICU-license.html) |
| LicenseRef-Cephes-Netlib | 1 | [cephes](vendor/cephes/readme) |
| LicenseRef-FatFs-ChaN | 1 | [fatfs](vendor/fatfs/LICENSE.txt) |
| LicenseRef-Markwardt-and-MINPACK | 1 | [cmpfit](vendor/cmpfit/DISCLAIMER) |
| LicenseRef-Public-Domain-and-Permissive | 1 | [xoshiro](vendor/xoshiro/XOSHIRO_NOTICE.txt) |
| MINPACK permissive (University of Chicago acknowledgment required) | 1 | [cminpack](vendor/cminpack/CopyrightMINPACK.txt) |
| MIT (library), upstream-declared KDE BSD buildsystem license for CMake files | 1 | [expat](vendor/expat/COPYING) |
| MIT (TinySoundFont), Zlib (TinyMidiLoader, embedded in tml.h) | 1 | [TinySoundFont](vendor/tinysoundfont/LICENSE) |
| MIT AND BSD-2-Clause AND BSD-3-Clause AND ISC AND TCL | 1 | [ea_libc](vendor/ea_libc/LICENSE) |
| MIT AND CC0-1.0 (embedded splitmix64 algorithm) | 1 | [libcanard](vendor/libcanard/LICENSE) |
| MIT AND LicenseRef-Lucent-dtoa-permissive AND LicenseRef-lookup3-Public-Domain | 1 | [jansson](vendor/jansson/LICENSE) |
| MIT AND Unicode data notice | 1 | [utf8proc](vendor/mongo_c_driver/src/utf8proc-2.11.3/LICENSE.md) |
| MIT including tinfl notices | 1 | [tpng](vendor/tpng/LICENSE) |
| MIT OR public-domain dedication, оба варианта сохранены | 1 | [stb](vendor/stb/LICENSE) |
| MIT with ISC and BSD-3-Clause notices. Apple dnsinfo.h is APSL-2.0 and excluded from the portable package. | 1 | [cares](vendor/cares/LICENSE.md) |
| MIT, bundled miniz retains MIT and Unlicense notices | 1 | [kuba_zip](vendor/kuba_zip/LICENSE.txt) |
| MIT, LICENSE.txt and per-file notices retained | 1 | [klib](vendor/klib/LICENSE.txt) |
| NetCDF-style permissive PnetCDF license AND MIT AND Unicode data notice (embedded utf8proc) | 1 | [pnetcdf](vendor/pnetcdf/COPYRIGHT) |
| PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp) | 1 | [postgresql-libpq](vendor/postgresql/COPYRIGHT) |
| Public domain | 1 | [gb](vendor/gb/gb.h) |
| Public Domain OR WTFPL-2.0 (upstream dual license) | 1 | [libtomfloat](vendor/libtomfloat/LICENSE) |
| Public domain with explicit unrestricted SDK permission grant | 1 | [lzma_sdk](vendor/lzma_sdk/LICENSE_NOTICE.txt) |
| Public-Domain | 1 | [sqlite3](vendor/sqlite3/PUBLIC_DOMAIN_NOTICE.txt) |
| Public-domain dedication in upstream README | 1 | [gifdec](vendor/gifdec/PUBLIC_DOMAIN_NOTICE.txt) |
| SGI-B-2.0 | 1 | [libtess2](vendor/libtess2/LICENSE.txt) |
| TIFF permissive license and Berkeley permissive notices with acknowledgment requirement for LZW, port/getopt BSD-3-Clause | 1 | [libtiff](vendor/libtiff/LICENSE.md) |
| UCAR/Unidata permissive AND MIT AND Unicode-DFS-2015 AND Zlib AND bzip2-1.0.6 (retained embedded C components) | 1 | [netcdf](vendor/netcdf/COPYRIGHT) |
| WTFPL-2.0 | 1 | [linmath](vendor/linmath/LICENCE) |
| Zlib AND Info-ZIP | 1 | [minizip](vendor/zlib/contrib/minizip/LICENSE.Info-Zip) |
| zlib AND ISC AND MIT (zlib selected for cute code, embedded libhydrogen/STROBE notices retained) | 1 | [cute_net](vendor/cute_headers/LICENSE) |
| Zlib AND Unicode-3.0 | 1 | [libunibreak](vendor/libunibreak/LICENCE) |
| Zlib, bundled permissive notices retained | 1 | [sdl3](vendor/sdl3/LICENSE.txt) |
| zlib, LICENSE retained | 1 | [zlib](vendor/zlib/LICENSE) |
