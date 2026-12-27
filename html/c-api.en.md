# Embeddable library API

You can use all LMX capabilities in your application. In particular, you can [launch an LMX microservice](read.html?doc=microservice&lang=en) directly from the embeddable library, store data in LMX format, and more.

[Fields](#fields) · [LMX tables](#tables) · [Mix documents](#mix) · [Document operations](#recipes) · [Networking and the loader](#loader) · [Optional functions](#optional) · [Calling a method](#methods) · [Library catalog](#catalog) · [Python](#python)

<a id="fields"></a>
## Reading and updating fields

`lmx_read` parses a document in memory without executing code. `lmx_get` looks up a field by name, `lmx_put_long` writes an integer and `lmx_write` returns the document as UTF-8 bytes. This example increments the `count` field by one.

```c
static const char input[] = "count: 0\n";
doc = lmx_read(c, input, sizeof input - 1);
if (!doc) goto error;
field = lmx_get(doc, "count");
if (!field || lmx_as_long(field, &count) != LMX_OK)
    goto error;
if (count == LONG_MAX) goto overflow;
if (lmx_put_long(doc, "count", count + 1) != LMX_OK)
    goto error;
text = lmx_write(doc);
if (!text) goto error;
```

The result is `count: 1`. The call to `lmx_open(LMX_ABI_1)` creates context `c`. The constant `LMX_ABI_1` selects the version of the application binary interface (ABI) shared by the application and the library. The [complete C example](c-api/example.c) covers context creation, error handling and cleanup. [lmx.h](c-api/lmx.h) declares all the functions.

`lmx_view` returns the buffer address and length. The buffer remains valid until you release `text`. Call `lmx_release` once for each handle you obtain, then close the context with `lmx_close(c)`. [Data lifetime](reading/memory.en.md#reading-content) · [Portable C](reading/portable-c.en.md#reading-content).

### Lookup by name and index

- `lmx_get` looks for a single field. If no field matches, `lmx_status(c)` returns `LMX_NOT_FOUND`. If several match, it returns `LMX_AMBIGUOUS`. Zero, an empty string and an empty structure such as `count:` are distinct values. A lookup succeeds for all three.
- `lmx_nth(doc, "tag", 3, 1)` selects the second `tag` field. The name is 3 bytes long and the occurrence index is 1, counting from zero.
- Use `lmx_count`, `lmx_key` and `lmx_at` to traverse all fields in their original order, including unnamed fields.
- `lmx_put` creates or replaces a field, `lmx_append` adds an occurrence and `lmx_erase` removes a field by index. After an edit, look up the child fields you need again.

[Fields and paths](operators/graph.en.md#base-field-paths) · [Missing values](operators/maybe.en.md) · [Key lookup](reading/maps-hashes.en.md#reading-content).

<a id="tables"></a>
## LMX tables

This table comes from the harvest report in the [LMX grammar](read.html?doc=grammar&lang=en#one-notation-for-data-and-marks).

```lmx
table:
    columns: (serial "id") region           crop    (real "tons") (decimal "moisture")
    rows:
             1             "north field"    wheat   12.50         0.14
             2             "south field"    corn    8.75          0.19
             3             "east ridge"     barley  10.00         0.16
             4             "river lowland"  rice    21.30         0.22
```

`columns` contains five column descriptors. The group `(real "tons")` occupies one position. The `rows` field holds four rows of five cells each. Extra spaces align the columns. [LMX table profile](read.html?doc=semantics&lang=en#registries).

### Reading a cell

After `lmx_read` parses this fragment, the `table` field is at the root of `doc`. With zero-based indexing, the `region` cell in the second row has index `1 × 5 + 1 = 6`.

```c
sheet = lmx_get(doc, "table");
if (!sheet) goto error;
rows = lmx_get(sheet, "rows");
if (!rows) goto error;
region = lmx_at(rows, 6);
if (!region || lmx_view(region, &p, &n) != LMX_OK)
    goto error;
```

`p` points to the text `south field`, which is `n = 11` bytes long. Call `lmx_write(doc)` to retrieve the entire document in LMX format.

### Selecting rows and summing a column

`lmx_do` takes a context, an operation name, an input value and options. `table.open` checks the table structure and maps column names to indices without copying rows. To calculate the total harvest, pass the column name `tons` in the options for `table.sum`.

```c
static const char column[] = "column: \"tons\"\n";
t = lmx_do(c, "table.open", sheet, NULL);
if (!t) goto error;
opt = lmx_read(c, column, sizeof column - 1);
if (!opt) goto error;
sum = lmx_do(c, "table.sum", t, opt);
if (!sum || lmx_as_double(sum, &total) != LMX_OK)
    goto error;
```

The `double` variable `total` now holds the total harvest of **52.55 tonnes**.

- `table.find` uses the first column, `id`, as the key. Key `2` matches row index `1`.
- `table.cell` returns `8.75` for row `1` and column `tons`. `table.column` returns the entire column.
- With `column: "tons"`, `op: "ge"` and `value: 10.00`, `table.where` selects rows `0, 2, 3`. Pass these indices to `table.select` and apply `table.sum` to the selection to obtain **43.80 tonnes**.
- Sorting by `tons` in ascending order with `table.order` returns the indices `1, 2, 0, 3`. The original table retains its row order.

[Tables and queries by example](read.html?doc=guide&lang=en#tables-and-registries) · [Indexed access](operators/seq.en.md#base-array-access) · [Arrays and lists](reading/arrays-lists.en.md#reading-content).

<a id="mix"></a>
## Mix documents

A Mix document stores data and markup together. Marks define ranges that can overlap. In this frame description, the first two fields are bold and the last two are blue.

```lmx
{style: bold}
target: "M31"
{color: blue}
filter: "L"
{end: bold}
seconds: 60
{end: blue}
```

Both marks apply to `filter`. Only the color applies to `seconds`. A data processing application reads three fields. An editor can also retrieve the range boundaries and contents.

- `mix.open` opens a document in memory. `mix.at` returns the marks at a given position, and `mix.ranges` returns a table of ranges.
- `mix.cursor` places a bookmark between cells. When `mix.splice` inserts content at the bookmark, the cursor’s affinity determines whether the bookmark stays before or after the insertion.
- `mix.mark` adds a mark between two cursors. `mix.slice` copies a fragment along with the portions of each range that fall inside it. `mix.write` saves the document with its markup.

These operations run locally. A cell can itself hold a document. Its [cell address](read.html?doc=semantics&lang=en#worldwide) identifies its position in the tree, and a field path selects a value within the document. [Example in LMX Commander](read.html?doc=commander&lang=en#document).

[Mix marks](read.html?doc=grammar&lang=en#mix) · [Overlapping ranges](read.html?doc=semantics&lang=en#mix) · [Text and encodings](reading/unicode-text.en.md#reading-content).

<a id="recipes"></a>
## Document operations

- **Settings.** `path.get` selects a value by a sequence of names and indices. `data.overlay` applies user settings over shared defaults, and `data.origin` identifies the source of a value. [Configuration files](reading/configuration.en.md#reading-content).
- **Validation.** `schema.check` returns paths to missing fields and values of the wrong type. `data.pick` retains the specified fields.
- **Changes.** `data.diff` compares two revisions. `data.patch` checks the original values and applies the changes or reports the path to a conflict. `data.invert` builds the reverse patch.
- **References.** `graph.walk` visits document nodes, and `graph.refs` finds all paths to a given node. [Copying and links](operators/graph.en.md#operator-copy).
- **Text positions.** `text.lines` lists the offsets of line starts. `text.position` maps an offset to a line and column. [Text operations](operators/text.en.md).
- **Tables.** `table.index` builds a key index. `table.join` joins the table to a field directory, `table.group` groups rows by crop and `table.transpose` swaps rows and columns.
- **Reuse.** `plan.make` saves a sequence of operations and their options. `plan.run` applies the sequence to another document with the same field names.

<a id="loader"></a>
## Networking and the loader

The distribution includes the LMX kernel, a loader with built-in [libcurl](operators/net.en.md) and tools to verify and unpack files.

- `http.get` returns the status code, headers and response body. Check the status code before parsing the document. `http.download` writes the data to a file with a size limit. [HTTP](reading/http.en.md#reading-content).
- `module.list` lists available versions for the selected platform. `module.plan` reports the source, installation directory, dependencies and download size. The local list is sufficient to prepare a plan.
- `module.apply` executes an approved installation plan. The loader verifies the signature on the list and checks the file size and checksum. It can retrieve files from GitHub, a GitLab mirror or a local directory. [Checksums](reading/checksums.en.md#reading-content).
- `module.find` locates an installed version, `module.attach` attaches the module and `module.detach` detaches it.

The full build of LMX Commander bundles the LMX modules. Compilers and Python are separate installations. [How the loader works](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/README.md).

<a id="optional"></a>
## Optional functions

### How much does a comma weigh?

I’m scratching my head. I need to read a report, find the departments that sent fewer than five letters and print a barcode label for each of them. I ask an agent for help. The agent thinks for a moment and suggests downloading a gigabyte.

“What’s in it?”

“Everything we need.”

“How much of that do we already have?”

For the first time the agent and I consult the same [book](#catalog). We read the report at the beginning of the chapter. We’ve even found Reception. All we’re missing is the barcode.

Embedded LMX takes up about **9 MB**, including the kernel graph and the loader. What else you need to download depends on the job.

Even if you download every library in the LMX catalog, the complete set takes up **less than 50 MB**. That includes [satellite orbit calculations](operators/orbit.en.md) and [support for the netCDF-5 (CDF-5) format](operators/document-netcdf.en.md). Compilers and Python are installed separately.

### Finding a function in the catalog

The LMX kernel handles table operations directly. To find an additional function such as a satellite orbit calculator, search for `orbit`.

```c
query = lmx_text(c, "orbit", 5);
if (!query) goto error;
offers = lmx_do(c, "catalog.find", query, NULL);
if (!offers) goto error;
```

`catalog.find` returns a table of operations with method names, libraries and availability. `catalog.describe` describes the arguments and result. Use `catalog.available` to determine whether you can call a method immediately, need to attach an installed module or need to download it first. Searching and planning leave the installation unchanged.

<a id="methods"></a>
### Calling a method

The [operator reference](operators.html?lang=en) describes library calls from LMX. A C or Python application uses the same [adapter](operators.en.md#adapter-use) to access a function by its LMX name. The adapter handles type conversions and argument order.

Once you attach the [toy example module](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/toy/toy.lm2), you can call `decimal\half\of` to halve an integer.

```c
half = lmx_bind(toy, "decimal\\half\\of");
if (!half) goto error;
ten = lmx_long(c, 10);
if (!ten) goto error;
five = lmx_invoke(half, 1, &ten, NULL);
if (!five) goto error;
```

`lmx_bind` looks up the method in the specified module. `lmx_invoke` takes the method handle, the number of positional arguments, an array of those arguments and a structure of named arguments. This call returns `5`. You can reuse the method handle for subsequent calls.

[Methods and arguments](operators/call.en.md#base-call-forms) · [Message passing](operators/message.en.md#base-message-operations) · [Events and waiting](reading/events-async.en.md#reading-content).

### Examples of optional operations

- **Data exchange.** After you attach the [JSON module](operators/document-json.en.md), `json.read` converts input bytes to LMX values. `json.write` performs the reverse conversion for values that JSON can represent. [JSON format](reading/json.en.md#reading-content).
- **Collaborative editing.** In [WorldWideMix](operators/basic.en.md#wwm-api), `wwm.open` starts a session with its own cursor. `wwm.edit` sends an edit with the revision number. If a conflict occurs, the application rereads the affected range. [Collaboration in Commander](read.html?doc=commander&lang=en#wwm).
- **Archives.** `archive.list` returns a table of file names and sizes. `archive.read` extracts the selected file. [Operators](operators/archive.en.md) · [Data compression](reading/compression.en.md#reading-content).
- **Labels.** `db.query` retrieves a sample record, `barcode.encode` encodes the sample ID and `pdf.page` places the barcode on a page. [SQL queries](reading/sql.en.md#reading-content) · [Barcodes](reading/barcodes.en.md#reading-content) · [Printing](reading/pdf-print.en.md#reading-content).
- **Images.** `image.info` returns image dimensions, `image.resize` scales the image and `image.canvas` changes the canvas size. [LMX Paint](read.html?doc=paint&lang=en#canvas) · [Pixels](reading/pixels.en.md#reading-content).
- **Audio.** `audio.decode` decodes a recording, and `signal.spectrum` computes its frequency spectrum. [Fourier transform](reading/fourier.en.md#reading-content).
- **Coordinates.** `geo.distance` calculates the distance between consecutive points along a route. `table.sum` adds the segment lengths. [Geodesy](reading/geodesy.en.md#reading-content).
- **Telemetry.** `sensor.read` takes a reading, and `series.window` selects the last ten values. When a specified condition holds, the application sends a message via `mqtt.publish`. [MQTT](reading/mqtt.en.md#reading-content).

<a id="catalog"></a>
### Library catalog

Each task links to the relevant [language operators](operators.html?lang=en). Each library name links to a sample call. The final link in each row opens an article in [Reading for the Curious](read.html?doc=html/reading/index.en.md&lang=en). The catalog also lists built-in libraries.

<a id="catalog-groups"></a>

<details>
<summary>Networks, data transfer and connection security</summary>

- [Download a file, send a packet or open a connection](operators/net.en.md) — [libcurl](../docs/core_catalog/bindings/help/base_curl.md#example), [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [cute_net](../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#example), [Dyad](../docs/core_catalog/bindings/help/systems_dyad.md#example), [ENet](../docs/core_catalog/bindings/help/systems_enet.md#example), [lwIP](../docs/core_catalog/bindings/help/control_extra_lwip.md#example), [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.md#example) · [TCP and UDP compared](reading/sockets.en.md#reading-content)
- [Parse an HTTP request as it arrives](operators/net-http.en.md) — [llhttp](../docs/core_catalog/bindings/help/http_parser_llhttp.md#example) · [Requests and responses](reading/http.en.md#reading-content)
- [Look up a host by name with DNS](operators/net-dns.en.md) — [c-ares](../docs/core_catalog/bindings/help/network_extra_cares.md#example) · [Who answers a DNS query?](reading/names-addresses.en.md#reading-content)
- [Discover services on the local network](operators/net-discovery.en.md) — [mdns](../docs/core_catalog/bindings/help/network_extra_mdns.md#example) · [Finding neighbours with mDNS](reading/names-addresses.en.md#reading-content)
- [Wait for data on several connections](operators/net-event.en.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.md#example), [Libevent](../docs/core_catalog/bindings/help/network_extra_libevent.md#example) · [The event loop](reading/events-async.en.md#reading-content)
- [Open an SSH session](operators/net-ssh.en.md) — [libssh2](../docs/core_catalog/bindings/help/systems_libssh2.md#example) · [How the client recognises the server](reading/ssh-files.en.md#reading-content)
- [Establish a TLS connection](operators/net-tls.en.md) — [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.md#example) · [Why hostnames matter](reading/ssh-files.en.md#reading-content)
- [Read and verify a certificate](operators/crypto-certificate.en.md) — [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.md#example) · [What a signature proves](reading/public-key.en.md#reading-content)
- [Encrypt a message or verify a signature](operators/crypto.en.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [libsodium](../docs/core_catalog/bindings/help/base_libsodium.md#example), [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.md#example), [Monocypher](../docs/core_catalog/bindings/help/systems_monocypher.md#example) · [What stays in plain sight?](reading/encryption.en.md#reading-content)
- [Hash a block of data](operators/hash.en.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example), [xxHash](../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#example) · [How a hash speeds up lookup](reading/maps-hashes.en.md#reading-content)
- [Subscribe to an MQTT topic](operators/net-mqtt.en.md) — [coreMQTT](../docs/core_catalog/bindings/help/control_extra_coremqtt.md#example) · [Who gets the last message?](reading/mqtt.en.md#reading-content)
- [Send a message over the CAN bus](operators/net-can.en.md) — [libcanard](../docs/core_catalog/bindings/help/control_extra_libcanard.md#example) · [Who gets the bus first?](reading/fieldbus.en.md#reading-content)
- [Read a device register over Modbus](operators/net-modbus.en.md) — [nanoMODBUS](../docs/core_catalog/bindings/help/control_extra_nanomodbus.md#example) · [How devices interpret bytes](reading/fieldbus.en.md#reading-content)
- [Correct transmission errors](operators/code-channel.en.md) — [libcorrect](../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#example) · [Sending bits through noise](reading/modems.en.md#reading-content)

</details>

<details>
<summary>Files, archives and databases</summary>

- [List a directory or open a file on flash storage](operators/fs.en.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.md#example), [FatFs](../docs/core_catalog/bindings/help/storage_extra_fatfs.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.md#example), [littlefs](../docs/core_catalog/bindings/help/storage_extra_littlefs.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example), [SPIFFS](../docs/core_catalog/bindings/help/storage_extra_spiffs.md#example) · [Where the bytes go after a write](reading/files-paths.en.md#reading-content)
- [Join paths or locate the program directory](operators/os-path.en.md) — [cwalk](../docs/core_catalog/bindings/help/text_paths_cwalk.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.md#example), [tinydir](../docs/core_catalog/bindings/help/systems_tinydir.md#example), [whereami](../docs/core_catalog/bindings/help/extras_whereami.md#example) · [Where a file extension begins](reading/files-paths.en.md#reading-content)
- [Compress a block of data or pack and unpack files](operators/archive.en.md) — [heatshrink](../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#example), [LZ4](../docs/core_catalog/bindings/help/systems_lz4.md#example), [LZMA SDK](../docs/core_catalog/bindings/help/archives_lzma_sdk.md#example), [microtar](../docs/core_catalog/bindings/help/systems_microtar.md#example), [miniz](../docs/core_catalog/bindings/help/systems_miniz.md#example), [MiniZip](../docs/core_catalog/bindings/help/xlsxio_minizip.md#example), [zip](../docs/core_catalog/bindings/help/archives_kuba_zip.md#example), [zlib](../docs/core_catalog/bindings/help/base_zlib.md#example), [Zstandard](../docs/core_catalog/bindings/help/archives_zstd.md#example) · [Inside an archive](reading/archives.en.md#reading-content)
- [Look up a record by key](operators/db.en.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) · [When two keys are equal](reading/maps-hashes.en.md#reading-content)
- [Read three different databases with the same loop](operators/db-client.en.md) — [MySQL](operators/db-mysql.en.md#example), [PostgreSQL](operators/db-postgresql.en.md#example), [MongoDB](operators/db-mongodb.en.md#example) · [Reading results one row at a time](reading/sql.en.md#reading-content)
- [Run an SQL query](operators/db-sql.en.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [libpq](../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#example), [SQLite](../docs/core_catalog/bindings/help/base_sqlite3.md#example) · [Why transactions matter](reading/sql.en.md#reading-content)
- [Find the nearest vectors in SQLite](operators/db-sql-vector.en.md) — [sqlite-vec](../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.md#example) · [Measuring similarity](reading/embeddings.en.md#reading-content)
- [Retrieve a value from Redis](operators/db-redis.en.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [hiredis](../docs/core_catalog/bindings/help/databases_hiredis.md#example) · [Two requests before the first reply](reading/key-value.en.md#reading-content)
- [Select documents from a MongoDB collection](operators/db-document.en.md) — [MongoDB C Driver](../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) · [Embed a record or link to it?](reading/document-database.en.md#reading-content)
- [Record readings in flash memory](operators/db-flash.en.md) — [FlashDB](../docs/core_catalog/bindings/help/storage_extra_flashdb.md#example) · [What to store together](reading/key-value.en.md#reading-content)
- [Read settings from YAML, TOML or INI](operators/document-config.en.md) — [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.md#example), [inih](../docs/core_catalog/bindings/help/text_hash_extra_inih.md#example), [LibYAML](../docs/core_catalog/bindings/help/documents_libyaml.md#example), [tomlc99](../docs/core_catalog/bindings/help/documents_tomlc99.md#example) · [Which setting wins?](reading/configuration.en.md#reading-content)
- [Parse a JSON document](operators/document-json.en.md) — [cJSON](../docs/core_catalog/bindings/help/systems_cjson.md#example), [Jansson](../docs/core_catalog/bindings/help/acoustic_jansson.md#example), [jsmn](../docs/core_catalog/bindings/help/systems_jsmn.md#example), [netCDF](../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) · [Zero, null and missing fields](reading/json.en.md#reading-content)
- [Read the fields of a binary BSON document](operators/document-bson.en.md) — [libbson](../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) · [Where field types live](reading/binary-messages.en.md#reading-content)
- [Pack data into MessagePack, CBOR or Protocol Buffers](operators/document-binary.en.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [CMP](../docs/core_catalog/bindings/help/archives_cmp.md#example), [MPack](../docs/core_catalog/bindings/help/archives_mpack.md#example), [Nanopb](../docs/core_catalog/bindings/help/archives_nanopb.md#example), [QCBOR](../docs/core_catalog/bindings/help/storage_extra_qcbor.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example), [TinyCBOR](../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#example) · [Turning a record into bytes](reading/binary-messages.en.md#reading-content)

</details>

<details>
<summary>Text, web pages, spreadsheets and printing</summary>

- [Format a number or parse text](operators/text.en.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.md#example), [LibWapcaplet](../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#example), [Ryū](../docs/core_catalog/bindings/help/core_helpers_ryu.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example), [stb](../docs/core_catalog/bindings/help/base_stb.md#example), [tiny-regex-c](../docs/core_catalog/bindings/help/extras_tiny_regex_c.md#example), [utf8.h](../docs/core_catalog/bindings/help/text_paths_utf8.md#example) · [Five bytes for four letters](reading/unicode-text.en.md#reading-content)
- [Find word and line breaks in Unicode text](operators/text-unicode.en.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.md#example), [LibParserUtils](../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#example), [libunibreak](../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) · [What counts as one character?](reading/unicode-text.en.md#reading-content)
- [Index a long text for fast searches](operators/text-search.en.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [libdivsufsort](../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.md#example) · [Two ways to write one letter](reading/unicode-text.en.md#reading-content)
- [Match a regular expression](operators/text-regex.en.md) — [PCRE2](../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#example) · [The anatomy of a pattern](reading/patterns-parsing.en.md#reading-content)
- [Read glyph outlines from a font file](operators/text-font.en.md) — [stb](../docs/core_catalog/bindings/help/base_stb.md#example) · [Letters and glyphs](reading/fonts.en.md#reading-content)
- [Parse Markdown, HTML or XML markup](operators/document-markup.en.md) — [Expat](../docs/core_catalog/bindings/help/xlsxio_expat.md#example), [ezXML](../docs/core_catalog/bindings/help/documents_ezxml.md#example), [Gumbo](../docs/core_catalog/bindings/help/documents_gumbo.md#example), [MD4C](../docs/core_catalog/bindings/help/documents_md4c.md#example), [yxml](../docs/core_catalog/bindings/help/documents_yxml.md#example) · [How Markdown marks structure](reading/markdown.en.md#reading-content)
- [Read a web page as an HTML document](operators/document-html.en.md) — [Hubbub](../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.md#example), [libxml2](../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) · [What the tags tell us](reading/html-dom.en.md#reading-content)
- [Walk the page’s document tree](operators/document-dom.en.md) — [LibDOM](../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#example) · [Where an event takes place](reading/html-dom.en.md#reading-content)
- [Match CSS styles to an element](operators/document-css.en.md) — [LibCSS](../docs/core_catalog/bindings/help/netsurf_extra_libcss.md#example) · [From markup to layout](reading/html-dom.en.md#reading-content)
- [Read or write XML](operators/document-xml.en.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [libxml2](../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) · [A tree or a stream of events?](reading/xml.en.md#reading-content)
- [Validate a document against a schema](operators/document-schema.en.md) — [libxml2](../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) · [What syntax alone cannot check](reading/xml.en.md#reading-content)
- [Select nodes with XPath](operators/document-xpath.en.md) — [libxml2](../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) · [Finding a branch in the tree](reading/xml.en.md#reading-content)
- [Read rows from an XLS or XLSX worksheet](operators/document-sheet.en.md) — [libxls](../docs/core_catalog/bindings/help/knowledge_extra_libxls.md#example), [XLSX I/O](../docs/core_catalog/bindings/help/xlsxio_xlsxio.md#example) · [Which cells feed a formula?](reading/spreadsheets.en.md#reading-content)
- [Create a report or read PDF objects](operators/document-pdf.en.md) — [PDFGen](../docs/core_catalog/bindings/help/documents_pdfgen.md#example), [PDFio](../docs/core_catalog/bindings/help/pdf_extra_pdfio.md#example) · [Text position and reading order](reading/pdf-print.en.md#reading-content)

</details>

<details>
<summary>Numbers, matrices, signal processing and neural networks</summary>

- [Compute a factorial larger than a machine word](operators/number-bigint.en.md) — [imath](../docs/core_catalog/bindings/help/numeric_extra_imath.md#example), [LibTomMath](../docs/core_catalog/bindings/help/base_libtommath.md#example) · [Making room for more digits](reading/big-integers.en.md#reading-content)
- [Calculate in decimal](operators/number-decimal.en.md) — [decNumber](../docs/core_catalog/bindings/help/base_decnumber.md#example), [mpdecimal](../docs/core_catalog/bindings/help/base_mpdecimal.md#example) · [Adding decimal fractions](reading/floating-point.en.md#reading-content)
- [Use fixed-point arithmetic](operators/number-fixed.en.md) — [libfixmath](../docs/core_catalog/bindings/help/numeric_extra_libfixmath.md#example) · [Choosing a step size](reading/floating-point.en.md#reading-content)
- [Convert floating-point numbers](operators/number-float.en.md) — [Berkeley SoftFloat](../docs/core_catalog/bindings/help/numeric_extra_softfloat.md#example), [FP16](../docs/core_catalog/bindings/help/numeric_extra_fp16.md#example) · [Writing 1.5 in binary16](reading/floating-point.en.md#reading-content)
- [Choose the precision of real numbers](operators/number-real.en.md) — [libbf](../docs/core_catalog/bindings/help/numeric_extra_libbf.md#example), [LibTomFloat](../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#example) · [When rounding changes the result](reading/floating-point.en.md#reading-content)
- [Take a square root or calculate a sine](operators/math.en.md) — [Cephes](../docs/core_catalog/bindings/help/base_cephes.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example), [stb](../docs/core_catalog/bindings/help/base_stb.md#example) · [From an angle to coordinates](reading/elementary-functions.en.md#reading-content)
- [Rotate a vector or multiply matrices](operators/math-linear.en.md) — [cglm](../docs/core_catalog/bindings/help/extras_cglm.md#example), [libfixmatrix](../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#example), [linmath.h](../docs/core_catalog/bindings/help/base_linmath.md#example) · [How a matrix transforms coordinates](reading/vectors-transforms.en.md#reading-content)
- [Fit a curve to measurements](operators/math-fit.en.md) — [CMinpack](../docs/core_catalog/bindings/help/numeric_extra_cminpack.md#example), [CMPFIT](../docs/core_catalog/bindings/help/base_cmpfit.md#example) · [Measuring the error](reading/optimization.en.md#reading-content)
- [Draw a smooth curve using control points](operators/math-spline.en.md) — [TinySpline](../docs/core_catalog/bindings/help/base_tinyspline.md#example) · [Joining curve segments](reading/splines.en.md#reading-content)
- [Refine an estimate from sensor readings](operators/math-filter.en.md) — [libfixkalman](../docs/core_catalog/bindings/help/control_extra_fixkalman.md#example) · [How a reading corrects a prediction](reading/sensor-fusion.en.md#reading-content)
- [Find the area under a curve or integrate over a region](operators/math-integrate.en.md) — [CQUADPACK](../docs/core_catalog/bindings/help/base_cquadpack.md#example), [Sparse Grid HW](../docs/core_catalog/bindings/help/base_sparse_grid_hw.md#example), [Stroud Rule](../docs/core_catalog/bindings/help/base_stroud_rule.md#example) · [What one trapezoid tells us](reading/integration.en.md#reading-content)
- [Solve a system of differential equations](operators/math-ode.en.md) — [liblsoda](../docs/core_catalog/bindings/help/science_extra_liblsoda.md#example) · [Why change the step size?](reading/differential-equations.en.md#reading-content)
- [Minimise a function](operators/math-optimize.en.md) — [libLBFGS](../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.md#example) · [Why the search stopped](reading/optimization.en.md#reading-content)
- [Decompose a signal into frequencies or wavelets](operators/math-transform.en.md) — [KISS FFT](../docs/core_catalog/bindings/help/base_kissfft.md#example), [PFFFT](../docs/core_catalog/bindings/help/numeric_extra_pffft.md#example), [wavelib](../docs/core_catalog/bindings/help/base_wavelib.md#example) · [From an index to a frequency](reading/fourier.en.md#reading-content)
- [Generate random numbers or a Sobol sequence](operators/random.en.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.md#example), [libsodium](../docs/core_catalog/bindings/help/base_libsodium.md#example), [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.md#example), [PCG](../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example), [Sobol](../docs/core_catalog/bindings/help/base_sobol.md#example), [xoshiro / xoroshiro](../docs/core_catalog/bindings/help/base_xoshiro.md#example) · [Where the next number comes from](reading/random-sampling.en.md#reading-content)
- [Work with multidimensional arrays](operators/tensor.en.md) — [mint](../docs/core_catalog/bindings/help/tensors_mint.md#example), [utensil](../docs/core_catalog/bindings/help/tensors_utensil.md#example) · [Tensors and layers](reading/neural-networks.en.md#reading-content)
- [Train a small neural network or make a prediction](operators/ml.en.md) — [Genann](../docs/core_catalog/bindings/help/genann_genann.md#example), [KANN](../docs/core_catalog/bindings/help/kann_kann.md#example), [Neural Network (afan0918)](../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.md#example), [NNoM](../docs/core_catalog/bindings/help/nnom_nnom.md#example), [Tinn](../docs/core_catalog/bindings/help/micro_mlp_tinn.md#example) · [How a network learns from errors](reading/neural-networks.en.md#reading-content)
- [Represent words as vectors](operators/ml-embedding.en.md) — [LMX Static Embeddings](../docs/core_catalog/bindings/help/embeddings_static_embeddings.md#example) · [How a word gets coordinates](reading/embeddings.en.md#reading-content)
- [Run a trained NNabla model](operators/ml-nnabla.en.md) — [NNabla C Runtime](../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.md#example) · [From inputs to predictions](reading/neural-networks.en.md#reading-content)

</details>

<details>
<summary>Maps, measurements, scientific data and orbits</summary>

- [Measure a distance on Earth or find an object on a map](operators/geo.en.md) — [GeographicLib C](../docs/core_catalog/bindings/help/geospatial_geodesic.md#example), [H3](../docs/core_catalog/bindings/help/geospatial_h3.md#example), [minmea](../docs/core_catalog/bindings/help/geospatial_minmea.md#example), [rtree.c](../docs/core_catalog/bindings/help/geospatial_rtree.md#example), [Shapelib](../docs/core_catalog/bindings/help/geospatial_shapelib.md#example) · [How long is one degree?](reading/geodesy.en.md#reading-content)
- [Test two shapes for intersection](operators/geo-collision.en.md) — [cute_c2](../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#example), [libccd](../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#example) · [Narrowing the search](reading/spatial-index.en.md#reading-content)
- [Split a polygon into triangles](operators/geo-tessellation.en.md) — [libtess2](../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#example) · [Why split an outline into parts?](reading/collisions.en.md#reading-content)
- [Read a map from the Tiled editor](operators/document-map.en.md) — [cute_tiled](../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md#example) · [Building a world from tiles](reading/tilemaps.en.md#reading-content)
- [Combine gyroscope and accelerometer readings](operators/sensor.en.md) — [Fusion](../docs/core_catalog/bindings/help/control_extra_fusion.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) · [Combining different measurements](reading/sensor-fusion.en.md#reading-content)
- [Adjust a system to track a target value](operators/control.en.md) — [PID](../docs/core_catalog/bindings/help/control_extra_pid.md#example) · [Why a controller needs feedback](reading/feedback-control.en.md#reading-content)
- [Read a matrix from a MAT file](operators/document-matrix.en.md) — [Matio](../docs/core_catalog/bindings/help/knowledge_extra_matio.md#example) · [What array dimensions tell us](reading/scientific-arrays.en.md#reading-content)
- [Open a dataset in an HDF5 hierarchy](operators/document-hdf5.en.md) — [HDF5](../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#example) · [Data and metadata](reading/scientific-arrays.en.md#reading-content)
- [Select rows and columns of an HDF5 table](operators/document-table.en.md) — [HDF5](../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#example) · [Why split an array into chunks?](reading/scientific-arrays.en.md#reading-content)
- [Extract an image and its palette from HDF5](operators/image-hdf5.en.md) — [HDF5](../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#example) · [Representing a pixel’s colour](reading/pixels.en.md#reading-content)
- [Read a slice of a multidimensional array from netCDF](operators/document-netcdf.en.md) — [netCDF](../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example), [PnetCDF](../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#example) · [Locating a layer](reading/scientific-arrays.en.md#reading-content)
- [Convert time and coordinates for an observing site](operators/astro.en.md) — [ERFA](../docs/core_catalog/bindings/help/science_extra_erfa.md#example) · [One instant on different time scales](reading/astronomy.en.md#reading-content)
- [Calculate a satellite’s orbital position](operators/orbit.en.md) — [SGP4](../docs/core_catalog/bindings/help/orbits_sgp4.md#example) · [Modelling satellite motion](reading/astronomy.en.md#reading-content)

</details>

<details>
<summary>Images, graphics, audio and video</summary>

- [Read, draw or save an image](operators/image.en.md) — [cute_png](../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#example), [gifdec](../docs/core_catalog/bindings/help/graphics_gifdec.md#example), [jo_gif](../docs/core_catalog/bindings/help/media_jo_gif.md#example), [LibNSBMP](../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#example), [LibNSGIF](../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#example), [libspng](../docs/core_catalog/bindings/help/graphics_libspng.md#example), [libwebp](../docs/core_catalog/bindings/help/media_libwebp.md#example), [LodePNG](../docs/core_catalog/bindings/help/graphics_lodepng.md#example), [msf_gif](../docs/core_catalog/bindings/help/graphics_msf_gif.md#example), [NanoJPEG](../docs/core_catalog/bindings/help/graphics_nanojpeg.md#example), [Olive.c](../docs/core_catalog/bindings/help/graphics_olive.md#example), [QOI](../docs/core_catalog/bindings/help/graphics_qoi.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example), [stb](../docs/core_catalog/bindings/help/base_stb.md#example), [TJpgDec](../docs/core_catalog/bindings/help/graphics_tjpgdec.md#example), [tPNG](../docs/core_catalog/bindings/help/graphics_tpng.md#example) · [How much space does an image need?](reading/pixels.en.md#reading-content)
- [Generate a QR code or read one from a photo](operators/image-code.en.md) — [QR Code Generator](../docs/core_catalog/bindings/help/extras_qrcodegen.md#example), [quirc](../docs/core_catalog/bindings/help/extras_quirc.md#example) · [Straightening a tilted code](reading/barcodes.en.md#reading-content)
- [Read a Data Matrix code](operators/image-barcode.en.md) — [libdmtx](../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.md#example) · [Turning cells into a message](reading/barcodes.en.md#reading-content)
- [Capture a camera frame](operators/image-capture.en.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) · [How long is a frame?](reading/video-frames.en.md#reading-content)
- [Parse paths in an SVG drawing](operators/image-svg.en.md) — [LibSVGTiny](../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.md#example) · [How much of a pixel is covered?](reading/raster-vector.en.md#reading-content)
- [Open a multipage TIFF file](operators/image-tiff.en.md) — [LibTIFF](../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#example) · [Lossy and lossless compression](reading/compression.en.md#reading-content)
- [Load sprites and batch them for drawing](operators/image-sprite.en.md) — [cute_aseprite](../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md#example), [cute_spritebatch](../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#example) · [Why use a texture atlas?](reading/sprites.en.md#reading-content)
- [Read a glTF scene or an OBJ model](operators/image-scene.en.md) — [cgltf](../docs/core_catalog/bindings/help/documents_cgltf.md#example), [fast_obj](../docs/core_catalog/bindings/help/documents_fast_obj.md#example) · [Describing an object’s position](reading/vectors-transforms.en.md#reading-content)
- [Send drawing commands to the GPU](operators/image-gpu.en.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example), [Sokol](../docs/core_catalog/bindings/help/graphics_sokol.md#example) · [How a triangle reaches the screen](reading/graphics-pipeline.en.md#reading-content)
- [Decode a recording, synthesise sound or play audio](operators/audio.en.md) — [cute_sound](../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#example), [dr_flac](../docs/core_catalog/bindings/help/media_dr_flac.md#example), [dr_mp3](../docs/core_catalog/bindings/help/media_dr_mp3.md#example), [dr_wav](../docs/core_catalog/bindings/help/media_dr_wav.md#example), [jo_mp1](../docs/core_catalog/bindings/help/media_jo_mp1.md#example), [miniaudio](../docs/core_catalog/bindings/help/media_miniaudio.md#example), [minimp3](../docs/core_catalog/bindings/help/media_minimp3.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example), [TinySoundFont](../docs/core_catalog/bindings/help/media_TinySoundFont.md#example) · [Codecs and containers](reading/audio-formats.en.md#reading-content)
- [Filter a signal or change its sample rate](operators/audio-dsp.en.md) — [liquid-dsp](../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) · [Where new samples come from](reading/filters.en.md#reading-content)
- [Send data through a speaker and microphone](operators/audio-modem.en.md) — [Quiet](../docs/core_catalog/bindings/help/acoustic_quiet.md#example) · [How a receiver finds the rhythm](reading/modems.en.md#reading-content)
- [Read a video stream or encode a sequence of frames](operators/video.en.md) — [h264bsd](../docs/core_catalog/bindings/help/media_h264bsd.md#example), [jo_mpeg](../docs/core_catalog/bindings/help/media_jo_mpeg.md#example), [minih264](../docs/core_catalog/bindings/help/media_minih264.md#example), [nestegg](../docs/core_catalog/bindings/help/media_nestegg.md#example), [pl_mpeg](../docs/core_catalog/bindings/help/media_pl_mpeg.md#example) · [When to show the next frame](reading/video-frames.en.md#reading-content)

</details>

<details>
<summary>Windows, devices, memory and programming tools</summary>

- [Build a control panel or open a file chooser](operators/ui.en.md) — [microui](../docs/core_catalog/bindings/help/graphics_microui.md#example), [Nuklear](../docs/core_catalog/bindings/help/graphics_nuklear.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example), [tinyfiledialogs](../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#example) · [Acknowledging a command](reading/gui.en.md#reading-content)
- [Create and resize a window](operators/ui-window.en.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) · [Dividing a window between panels](reading/gui.en.md#reading-content)
- [Display a terminal screen or edit a command line](operators/ui-terminal.en.md) — [Isocline](../docs/core_catalog/bindings/help/text_hash_extra_isocline.md#example), [libvterm](../docs/core_catalog/bindings/help/systems_libvterm.md#example) · [What the screen remembers](reading/terminal.en.md#reading-content)
- [Read a data stream or write it to memory](operators/io.en.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) · [What happens during a write](reading/files-paths.en.md#reading-content)
- [Read a report from an HID device](operators/io-device.en.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) · [Input devices and events](reading/gui.en.md#reading-content)
- [Handle a keystroke or mouse movement](operators/io-input.en.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) · [How an event reaches its handler](reading/events-async.en.md#reading-content)
- [Query the operating system](operators/os.en.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) · [Porting a program](reading/portable-c.en.md#reading-content)
- [Time a program](operators/os-time.en.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) · [Limiting the wait](reading/events-async.en.md#reading-content)
- [Start a thread and coordinate access to shared data](operators/os-thread.en.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [cute_sync](../docs/core_catalog/bindings/help/bundles_extra_cute_sync.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example), [TinyCThread](../docs/core_catalog/bindings/help/systems_tinycthread.md#example) · [How an increment gets lost](reading/threads-locks.en.md#reading-content)
- [Allocate and release memory](operators/os-memory.en.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example), [TLSF](../docs/core_catalog/bindings/help/core_helpers_tlsf.md#example) · [When free space is not enough](reading/memory.en.md#reading-content)
- [Choose a container for a sequence of values](operators/seq.en.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.md#example), [klib](../docs/core_catalog/bindings/help/base_klib.md#example), [netCDF](../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example), [stb](../docs/core_catalog/bindings/help/base_stb.md#example), [STC](../docs/core_catalog/bindings/help/base_stc.md#example) · [Array, list or queue?](reading/arrays-lists.en.md#reading-content)
- [Generate machine code at run time](operators/code-jit.en.md) — [SLJIT](../docs/core_catalog/bindings/help/base_sljit.md#example) · [When compilation pays off](reading/jit-executables.en.md#reading-content)
- [Check a result against the expected value](operators/code-test.en.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) · [Why matching prefixes can fool you](reading/portable-c.en.md#reading-content)

</details>

<a id="python"></a>
## LMX and Python

### Calling LMX from Python

The `lmx` package loads the same shared library as a C application. A field with a single numeric value behaves like a Python number.

```python
import lmx

with lmx.Context() as c:
    with c.read("count: 0\n") as doc:
        doc["count"] += 1
        print(doc.dumps())
```

The result is `count: 1`. The [ctypes example](c-api/example.py) shows how to call the library directly from Python and pass buffer addresses and sizes.

### Calling Python from C and LMX

1. To install an interpreter, select a version in the loader and pass the approved plan to `python.install` (`installPython`). Skip this step if you use an external interpreter.
2. Open a session with `python.open` (`openPython`). The session holds the available names and references to Python objects.
3. The built-in function `py.abs(-7)` returns `7`. After you import `math`, `py.math.factorial(6)` returns `720`. You can call application functions such as `py.score(21)` the same way.
4. Copy the results, release the references and close the session with `python.close` (`closePython`).

This C example calls `abs` in an open session named `session`.

```c
fn = lmx_bind(session, "py.abs");
if (!fn) goto error;
arg = lmx_long(c, -7);
if (!arg) goto error;
obj = lmx_invoke(fn, 1, &arg, NULL);
if (!obj) goto error;
seven = lmx_do(c, "python.value", obj, NULL);
if (!seven) goto error;
```

`obj` holds a reference to a Python object. The `python.value` operation copies the result into an LMX number. The handle `seven` remains valid after the session closes.

[Name resolution for py.*](read.html?doc=semantics&lang=en#python-gateway) · [Python sessions](https://github.com/michael0xf/LMX/blob/main/include_languages/python/API.md) · [LMX language](read.html?doc=language&lang=en)
