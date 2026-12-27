# Embeddable library API

You can use all the features of LMX in your application. For example, you can build a microservice or store data in LMX format.

Let’s look at how to describe data in LMX. To change a setting, find the field by name, assign it a new value and save the document. In a table, you can select rows by key and sum the values in a column. In a Mix document, you can set a bookmark and copy a passage along with its annotations.

A program needs to remember how many letters it has printed. One variable should do it. The next day, somebody wants a separate count for each department. Now the variable needs a table. On Friday, Accounting asks for a copy of the table.

You could ask Accounting to tell you in advance what they’ll want next Friday. Or you could put the counter in an LMX document from the start.

The LMX API is the set of library functions you can use to work with a document from C or Python. The [C header file](c-api/lmx.h) lists them all. For our counter we’ll need just five.

[Fields](#fields) · [Tables and CSV](#tables) · [Mix documents](#mix) · [Working with documents](#recipes) · [Calling a method](#methods) · [Networking and the loader](#loader) · [Optional functions](#optional) · [Library catalog](#catalog) · [Python](#python)

<a id="fields"></a>
## Getting started

### A counter with nothing to count yet

For now, our LMX document is just one line long.

```lmx
count: 0
```

We’ll read it from memory, find the field by name, get the number, add one and write the document back to memory. The original string stays intact. Your application decides what to call the file and where to keep it.

```c
doc = lmx_read(c, "count: 0\n", 9);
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

We get `count: 1`. The 9 in the first call is the number of bytes, including the newline. In the [complete C example](c-api/example.c), `sizeof` does the counting for us.

We can now answer another question, too. Was there a counter in the first place? If the field is missing, `lmx_get` returns a null pointer and `lmx_status(c)` returns `LMX_NOT_FOUND`. Zero, an empty string and an empty structure (`count:`) give three different results. In all three cases the field is there. [Telling a missing value from zero](operators/maybe.en.md) · [Looking up a name](reading/maps-hashes.en.md#reading-content).

The library keeps the state of your application in a context, `c`. Create it with `lmx_open(LMX_ABI_1)`. The **ABI**, or application binary interface, specifies how the compiled program and library pass arguments to each other. The 1 selects the first version of that agreement.

`doc`, `field` and `text` are handles that let you work with values. Call `lmx_release` on each one when you’ve finished with it, then call `lmx_close(c)`. Given `text`, the function `lmx_view` returns an address and a byte count. Write out or copy those bytes before you release `text`. [How long data lives](reading/memory.en.md#reading-content) · [Porting a C program](reading/portable-c.en.md#reading-content).

### What if three fields have the same name?

A letter can have three recipients. That hardly entitles the mail carrier to cross two of them off the list.

- `lmx_get(letter, "to")` looks for a single field. If the name occurs more than once, it reports an ambiguity.
- `lmx_nth(letter, "to", 2, 1)` finds the second recipient. The 2 is the length of the name and the 1 is the occurrence number. Counting starts at zero.
- `lmx_count`, `lmx_key` and `lmx_at` let you visit all the fields in their original order. This works for unnamed fields, too.
- `lmx_put` replaces a unique field or creates a new one, `lmx_append` adds another occurrence and `lmx_erase` removes a field by index. After a change, look up the field you need again.

[Structures and graphs](operators/graph.en.md#base-field-paths) · [The order of elements in a list](reading/arrays-lists.en.md#reading-content).

<a id="tables"></a>
## Now let’s count by department

```lmx
mail:
    columns: id department sent
    rows:
        1 "Purchasing Department"  12
        2 "Accounting"              7
        3 "Reception, Floor 2"      4
```

We already have an [LMX table](read.html?doc=semantics&lang=en#registries). There are three columns in `columns` and nine cells in `rows`, so we have three rows. The first column holds the row key. We’ll need 23 envelopes in all. To add a fourth department, append three more values.

Read this report into a fresh `doc` with `lmx_read`. A whole family of related operations can share one call. The four arguments to `lmx_do` are the context, the operation name, the input data and the parameters. You can pass the result straight to any function that accepts it.

```c
static const char sum_sent[] = "column: \"sent\"\n";
mail = lmx_get(doc, "mail");
if (!mail) goto error;
t = lmx_do(c, "table.open", mail, NULL);
if (!t) goto error;
opt = lmx_read(c, sum_sent, sizeof sum_sent - 1);
if (!opt) goto error;
sum = lmx_do(c, "table.sum", t, opt);
if (!sum || lmx_as_long(sum, &total) != LMX_OK)
    goto error;
```

`table.open` checks the layout and remembers where the columns are. There’s no need to copy all nine cells. We wrote the options for `table.sum` in LMX too. The variable `total` now holds 23.

- **Look up one cell.** Give `table.cell` row number 1 and column `sent` and you get 7. What if Accounting has moved to the end of the list? Ask `table.find` for key 2. It returns the indices of all matching rows.
- **Find out who’s behind.** Suppose each department was meant to send at least five letters. With the condition `sent < 5`, `table.where` returns index 2. That’s the third row, with key 3. Reception has already written the fifth letter. It’s addressed to us.
- **Prepare a report.** `table.column` gives you one column. `table.order` returns row indices in sorted order. Pass these and the column names you need to `table.select`. Make two reports, one alphabetical and one by letter count, and keep the original in order of arrival.
- **Keep a directory.** An LMX cell can hold an entire structure or a link to one. In place of a department name, store its contact card, complete with address and phone number. For mailing labels, select the fields you need from each card.

[Tables and providers by example](read.html?doc=guide&lang=en#tables-and-registries) · [Accessing an element](operators/seq.en.md#base-array-access) · [Spreadsheets](reading/spreadsheets.en.md#reading-content).

### How shall we send it?

Accounting asked for a table. They didn’t mention wanting a copy of our program as well. Let’s write the original report as **CSV**, a text file of comma-separated values.

```c
csv = lmx_do(c, "csv.write", t, NULL);
if (!csv) goto error;
```

```text
id,department,sent
1,Purchasing Department,12
2,Accounting,7
3,"Reception, Floor 2",4
```

Take a look at the third department. Reception wanted an extra comma. If we simply joined the values with commas, Reception would get a fourth column into the bargain. That’s why the field goes in double quotes. A double quote inside the field is written twice.

Change the delimiter to a tab for a tab-separated file. Without a type specification, `csv.read` keeps the postal code `00120` as a string. With one, you can read `sent` as a number. For the contact cards above, first choose the fields that fit in a flat table. [Working with files](operators/fs.en.md).

<a id="mix"></a>
## A Mix document on your desk

The secretary has two pencils. Red marks urgent mail, blue marks anything that needs checking. You can underline the same passage twice. Now try rubbing out the red line without disturbing the blue one.

```lmx
{style: urgent}
recipient: "Purchasing"
{color: blue}
subject: "What happened to the 23 envelopes?"
{end: urgent}
copies: 2
{end: blue}
```

The program printing the letter reads three fields. An editor also needs the [Mix tags](read.html?doc=grammar&lang=en#mix). Each pair of braces encloses a little LMX document. Both tags apply to the subject. Just before the copy count, we close the first one and leave the second in force. That’s the beauty of [overlapping ranges](read.html?doc=semantics&lang=en#mix).

- **Open and inspect.** `mix.open` reads a document with its markup. `mix.at` lists the tags at a given position. `mix.ranges` returns a table of ranges with their boundaries and contents. Filter and sort it with the same operations you used for the report.
- **Put in a bookmark.** `mix.cursor` marks a gap between cells. Use `mix.splice` to insert another line before the subject. Choose a right bias to keep the bookmark with the subject when inserting exactly at the bookmark. The more often you edit, the more arithmetic the library saves you.
- **Mark and copy.** `mix.mark` attaches a note between two cursors. You can annotate a single row of the report this way. `mix.slice` copies a selection together with the portions of tags that fall inside it. `mix.write` saves the document with its markup.

You can do all this in memory and save the result in a local file. A cell can itself contain a document. An address like `3.17.4` gives its [position among other cells](read.html?doc=semantics&lang=en#worldwide). A field path selects a value within that document. Even [LMX Commander](read.html?doc=commander&lang=en#document) can be opened as a document.

[Fields and paths](operators/graph.en.md#base-field-paths) · [Text and character counts](reading/unicode-text.en.md#reading-content).

<a id="recipes"></a>
## Little favors a big document can do for you

Your application has already parsed the document. It knows the field names, the links between values and the order of the fields. Let’s see how many little programs that saves us writing.

- **Settings.** `path.get` follows a list of names and indices. If a field is literally called `printer.2`, just pass that one name. `data.overlay` applies personal settings on top of the shared ones. `data.origin` tells you which document supplied a particular value. Now you can find out who told the printer to work Sundays. [How settings work](reading/configuration.en.md#reading-content).
- **Checking a form.** `schema.check` checks the fields against a description and lists missing fields and type mismatches along with their paths. `data.pick` keeps only the permitted fields. That comes in handy when Human Resources and the person compiling the phone directory use the same source. [Working with data descriptions](operators/document-schema.en.md).
- **Two versions.** `data.diff` finds the changes. `data.patch` checks the old values before applying them. If somebody has already corrected the same amount, you’ll get the path to the discrepancy. `data.invert` swaps the old and new values. To undo an edit this way, all you need to save is the set of changes.
- **Who else uses this?** `graph.walk` visits the document’s nodes and `graph.refs` collects the paths that lead to the same node. If a customer’s address appears on ten invoices, you can find out how many copies of the address you’re actually storing. [Copies and links](operators/graph.en.md#operator-copy).
- **An index for a book.** `text.lines` lists the offsets where lines begin. Given an offset, `text.position` finds the line and column. `mix.at` selects every annotation covering that spot. A single passage can be part of a quotation and an entry in the subject index at the same time. [Text operations](operators/text.en.md) · [Counting characters](reading/unicode-text.en.md#reading-content).
- **A card index.** `table.index` matches each key to its row indices once. With that index, `table.join` can put department names next to their numbers. `table.group` collects the rows for each department and `table.transpose` swaps rows and columns. [Arrays and lists](reading/arrays-lists.en.md#reading-content).
- **The same report every month.** `plan.make` saves a sequence of operations and their parameters. `plan.run` applies it to the next report. The plan remembers the column names, so even if someone rearranges the columns on the form, you’ll still be adding up letters.

<a id="methods"></a>
## A field you can call

If a field holds a number, you can read it. If it holds a method, you can pass it an argument. The [sample module toy](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/toy/toy.lm2) has a method that divides an integer by two. Let’s assume you’ve already attached `toy`.

```c
half = lmx_bind(toy, "decimal\\half\\of");
if (!half) goto error;
ten = lmx_long(c, 10);
if (!ten) goto error;
five = lmx_invoke(half, 1, &ten, NULL);
if (!five) goto error;
```

Two backslashes in a C string give you one in the LMX name. `lmx_bind` looks up the method in the specified module. Pass `lmx_invoke` the method, the number of positional arguments, an array of those arguments and, if needed, a structure containing named arguments. The result is the integer 5. Next time you call the method, you can skip the lookup.

Reading a document runs no code. When it’s time to make a call, the application chooses which module to trust with the job. [Methods and arguments](operators/call.en.md#base-call-forms) · [Passing messages](operators/message.en.md#base-message-operations) · [Events and waiting](reading/events-async.en.md#reading-content).

<a id="loader"></a>
## What comes in the box?

The embeddable library includes the language kernel and the loader. To fetch your first library over the network, you need a library that can fetch libraries. So we put that one in the box. It’s [libcurl](operators/net.en.md). The package also includes the tools to verify and unpack files.

- **Fetch data.** `http.get` returns the response status code, headers and body. It’s surprisingly easy to request a report, get a 404 and print it out for Accounting. Check the status code before you call `csv.read`. For large files, `http.download` writes to the file you specify and enforces a size limit. [How HTTP works](reading/http.en.md#reading-content).
- **See what’s available.** `module.list` lists the known versions for your platform. `module.plan` tells you where to get the one you want, where it will go, how many bytes you’ll need to download and which dependencies it requires. You can check the local list even when you’re offline.
- **Install a module.** Once you approve the plan, `module.apply` installs the selected version. The loader verifies the signed list, the file size and the checksum. The source can be GitHub, the GitLab mirror or a local folder. [Archives](operators/archive.en.md) · [What checksums are for](reading/checksums.en.md#reading-content).
- **Use the module.** `module.find` locates the installed version, `module.attach` gives you access to its methods and `module.detach` releases that access. To build from source, you’ll need a compiler. The installer doesn’t run the program for you.

The full build of LMX Commander already includes all the LMX modules. In both editions, you install the C compiler and Python separately. [How the loader works](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/README.md).

<a id="optional"></a>
## Optional functions

You’ve just printed 23 envelopes. You can safely put the reference manual down now.

### How much does a comma weigh?

I’m scratching my head. I need to read a report, find the departments that sent fewer than five letters and print a barcode label for each of them. I ask an agent for help. The agent thinks for a moment and suggests downloading a gigabyte.

“What’s in it?”

“Everything we need.”

“How much of that do we already have?”

For the first time the agent and I consult the same [book](#catalog). We read the report at the beginning of the chapter. We’ve even found Reception. All we’re missing is the barcode.

Embedded LMX takes up about **9 MB**, including the kernel graph and the loader. What else you need to download depends on the job.

Even if you download every library in the LMX catalog, the complete set takes up **less than 50 MB**. That includes [satellite orbit calculations](operators/orbit.en.md) and [support for the netCDF-5 (CDF-5) format](operators/document-netcdf.en.md). Compilers and Python are installed separately.

Let’s ask the agent for an estimate first. It can start with the same search we’d use ourselves.

```c
query = lmx_text(c, "barcode", 7);
if (!query) goto error;
offers = lmx_do(c, "catalog.find", query, NULL);
if (!offers) goto error;
```

`offers` is another table. Each row gives the operation, library, LMX method name and availability. Ask `catalog.describe` which arguments to pass and `catalog.available` whether you can call this particular implementation. If it’s already attached, bind the method. For a module already on disk, use `module.attach`. If the module isn’t installed, `module.plan` lists what you’d need to download and how many bytes it would take. The loader downloads nothing while we’re working out the cost.

Good thing we stopped at the estimate. Reception just found a whole roll of printed labels.

### From C to LMX and back to C

In the [operator reference](operators.html?lang=en), an LMX programmer looks up how to call a C library. We came in through the other door. A C or Python program can use the names, types, argument order and result handling already worked out for LMX. You can choose a different library and still call it the same way.

Suppose this month’s report arrives in [JSON format](reading/json.en.md#reading-content). Choose a [JSON library](operators/document-json.en.md) from the catalog and attach it. Now `json.read` turns bytes into data and `json.write` takes you back the other way for values that JSON can represent. From here on you can use the familiar `lmx_get` and `lmx_at`. If your document contains a cycle, you’ll have to decide what to put in place of the repeated reference before writing JSON.

**Why keep the choice open?** To take a square root, you can use the default implementation or ask for [Cephes](operators/math.en.md) or SDL by name. Your application gets the method once with `lmx_bind` and calls it just as it called the method in `toy`. Each library has its own calling conventions. Its [adapter](operators.en.md#adapter-use) is the LMX method that takes care of the details, prepares the arguments and receives the result.

### Somebody else has the other pencil

When the secretary and the accountant share a copy of the letter, attach the [WorldWideMix service](operators/basic.en.md#wwm-api). With `wwm.open` each gets a separate cursor. The `wwm.edit` request includes the revision number along with the edit. If the document has changed in the meantime, read the relevant passage again before trying another edit. [Working together in Commander](read.html?doc=commander&lang=en#wwm) · [HTTP requests](reading/http.en.md#reading-content).

### A few more jobs for the same interface

- **The morning mail.** `archive.list` returns a table of filenames and sizes. Pick one row and pass it to `archive.read`. If the archive holds a thousand reports, there’s no need to unpack the other 999 onto your disk. [Compression](reading/compression.en.md#reading-content).
- **Address labels.** `db.query` returns rows of order details. `barcode.encode` turns the order number into a barcode and `pdf.page` puts it next to the address. [SQL parameters](reading/sql.en.md#reading-content) · [Barcodes](reading/barcodes.en.md#reading-content) · [Printing](reading/pdf-print.en.md#reading-content).
- **ID photos.** `image.info` reads the dimensions, `image.resize` changes them and `image.canvas` adds margins. [LMX Paint](read.html?doc=paint&lang=en#canvas) lets you see the difference. [How pixels are stored](reading/pixels.en.md#reading-content).
- **A microphone test.** `audio.decode` gives you the samples and `signal.spectrum` breaks the sound down by frequency. The support ticket says “hums sometimes.” Now you can tell them how many hertz. [The Fourier transform](reading/fourier.en.md#reading-content).
- **The ride home.** `geo.distance` measures the distance between successive points on your route. `table.sum` adds up the distances. If your bicycle covered six kilometers in two seconds, start by checking the timestamps in the original table. [Coordinates](reading/geodesy.en.md#reading-content).
- **Keeping an eye on an instrument.** `sensor.read` takes a reading, `series.window` keeps the last ten and `mqtt.publish` sends a message when the average goes out of range. Your program sets the condition. [Messaging for devices](reading/mqtt.en.md#reading-content).

<a id="catalog"></a>
### Find a library by task

Select a task to open the corresponding [language operators](operators.html?lang=en). Click a library name for a worked example. The last link in each row takes you to [Further reading](read.html?doc=html/reading/index.en.md&lang=en). A library can help with several tasks. Some of the libraries here already come with LMX.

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
## Python in both directions

### Python calls the LMX library

This time a Python program gets to count the letters. Install the `lmx` package for your platform. Its job is to load the same shared library we used from C. Here’s the entire example that adds one to the counter.

```python
import lmx

with lmx.Context() as c:
    with c.read("count: 0\n") as doc:
        doc["count"] += 1
        print(doc.dumps())
```

Here a scalar field reads like an ordinary Python number. The [ctypes version](c-api/example.py) shows how Python’s standard library passes addresses, numbers and string lengths to the LMX library. You can see everything the wrapper does on a single page.

### A C or LMX program calls Python

Suppose the person at the next desk has already written the formula for your report. It’s in Python, it works beautifully, and if you’d like it rewritten, you’re very welcome to do it yourself.

1. If the application doesn’t have a suitable Python interpreter yet, choose a version through the loader and pass the approved plan to `installPython` via `python.install`. Skip this step if you’ve chosen an external interpreter.
2. Use `python.open` to call `openPython`. The session is the environment where Python will look up names and keep the objects it creates.
3. In this session, `py.abs(-7)` gives you 7. If you’ve bound the name `math` to the Python module, `py.math.factorial(6)` gives you 720. You can call your colleague’s function in exactly the same way with `py.score(21)`.
4. Copy the data you need, release the references to the objects and end the session with `python.close` (`closePython`).

Here’s the middle of that sequence from the C side. The session is already open in `session`. You don’t need to import anything to use `abs`.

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

`obj` holds a reference to a Python object. By now `seven` holds an independent LMX number. You get to keep the number after you close the session. No need to tell the person at the next desk.

[How py.* names are resolved](read.html?doc=semantics&lang=en#python-gateway) · [Python sessions](https://github.com/michael0xf/LMX/blob/main/include_languages/python/API.md) · [The LMX language](read.html?doc=language&lang=en)
