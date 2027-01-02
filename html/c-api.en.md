# Embeddable library API

[Optional functions](#optional) · [Calling a method](#methods) · [Microservice](#service) · [Using the library](#usage) · [Library](#availability) · [Messages](#messages) · [Direct kernel access](#direct)

[C function reference](#abi) · [Value kinds](#kind-codes) · [Error codes](#status-codes) · [Loader](#loader) · [Mix documents](#mix) · [Document operations](#recipes) · [Networking](#network) · [Library catalog](#catalog) · [Calling Python](#python)

<a id="optional"></a>
## Optional functions

### How much does a comma weigh?

I’m scratching my head. I need to read a report, find the departments that sent fewer than five letters and print a barcode label for each of them. I ask an agent for help. The agent thinks for a moment and suggests downloading a gigabyte.

“What’s in it?”

“Everything we need.”

“How much of that do we already have?”

For the first time the agent and I consult the same [book](#catalog). We read the report at the beginning of the chapter. We’ve even found Reception. All we’re missing is the barcode.

Let’s start by downloading [LMX Embedded 233-abi1-r38 for Linux x86-64](read.html?doc=language&lang=en#compact) (7.97 MB download, 34.24 MB unpacked). Open the `LMX-Embedded` folder in the kit and run `./lmx-cli install list --online --yes` to see the available modules.

The [full windowed LMX 233-r38 build](index.html?lang=en#downloads) (74.84 MB download, 237.91 MB unpacked) for the same system includes [spreadsheets](operators/document-sheet.en.md), [satellite orbit calculations](operators/orbit.en.md) and even [support for the netCDF-5 (CDF-5) format](operators/document-netcdf.en.md). The archive doesn’t include C compilers or embeddable Python. If you need them, the same [automatic installer](verify-downloads.en.md#installer) will download and install them for you.

<a id="sqlite"></a>
<a id="bindings-example"></a>
### Making adapter methods available through messages

The [kernel functions](#tables) handle LMX tables directly. The SDK demo application stores its MCP action catalogue in SQLite. Let’s ask SQLite for its version number and keyword count.

This [separate LMX example](https://github.com/michael0xf/LMX/tree/main/lmx-dev/libraries/api/examples/bindings) selects two methods from the [SQLite adapter](../docs/core_catalog/bindings/db.lm2).

```lmx
AgentAccess:
    methods:
        "SQLite.info.libversion_number"
        "SQLite.info.keyword_count"
```

At build time the standard MCP generator reads the method descriptions and prepares calls in LMX. The application uses the same descriptions to answer `tools/list`. Add another suitable method to the list and rebuild the example to make it available through the same API. This example uses methods that take no arguments and return an integer.

Follow the [build instructions](https://github.com/michael0xf/LMX/tree/main/lmx-dev/libraries/api/examples/bindings) and send this request to the resulting library.

```lmx
message:
    id: "version-1"
    expression:
        invoke:
            method: "tools/call"
            params:
                name: "SQLite.info.libversion_number"
```

For SQLite 3.54.1 the field `message.expression.result.json` contains the text `{"type":"int","result":3054001}`. Calling a method outside the list returns an explanation in `message.expression.failure.json`. The [Python client](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/examples/bindings/example.py) requests the list, calls both methods and checks the refusal.

The adapter example and the [counter application](#messages) both use `lmx_message`.

<a id="module-lifetime"></a>
### Explicitly loading a native module

Only load modules you trust. Their code runs with the privileges of your application. In C, call `lmx_do(c, "module.attach", path, options)`. Use `lmx_text` to create `path` from the absolute path of the library. The `options` structure must contain a `consent` field set to the value of `lmx_bool(c, 1)`. Missing consent gives `LMX_DENIED`. A relative path gives `LMX_ARGUMENT`. Success returns an `owner` handle of kind `LMX_RESOURCE`.

While a method handle is live, `lmx_do(c, "module.detach", owner, NULL)` returns `NULL` with `LMX_BUSY`. Release the methods and try again. After unloading, release both the returned `LMX_NULL` handle and `owner`. You can also release all handles. The last reference keeps the module loaded until you release it.

### Finding a function in the catalog

The catalog search contract defines separate `catalog.*` operations. The following query shows how to find an orbit calculator in a build that supports this search.

```c
query = lmx_text(c, "orbit", 5);
if (!query) goto error;
offers = lmx_do(c, "catalog.find", query, NULL);
if (!offers) goto error;
```

`catalog.find` returns a table of operations with method names, libraries and availability. `catalog.describe` describes the arguments and result. Use `catalog.available` to determine whether you can call a method immediately, need to attach an installed module or need to download it first. Searching and planning leave the installation unchanged.

<a id="methods"></a>
### Calling a method

If you have a handle to a loaded module, look up a method with `lmx_bind`. Pass the resulting handle to `lmx_invoke` as often as needed. In Python, use `method = owner.bind(name)` followed by `method()`.

The [operator reference](operators.html?lang=en) describes library calls from LMX. The [adapter example](#sqlite) shows how to expose them to C or Python through messages.

The following example illustrates the contract for calling a method from an LMX source module. In the [toy example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/toy/toy.lm2), `decimal\half\of` halves an integer. This requires support for executing LMX source modules.

```c
half = lmx_bind(toy, "decimal\\half\\of");
if (!half) goto error;
ten = lmx_long(c, 10);
if (!ten) goto error;
five = lmx_invoke(half, 1, &ten, NULL);
if (!five) goto error;
```

This call has one positional argument and no named arguments. The expected result for the integer `10` is `5`. Reusing the same method handle with `12` gives `6`.

[Methods and arguments](operators/call.en.md#base-call-forms) · [Message passing](operators/message.en.md#base-message-operations) · [Events and waiting](reading/events-async.en.md#reading-content).

<a id="lmx_bind"></a>
#### `lmx_bind` · Look up a method on an owner

`lmx_val *lmx_bind(lmx_val *owner, const char *name)`

Supply the attached module handle `owner` and a method name `name`. Use the full name, standard alias or registry ID. Lookup does not run the method. The resulting `LMX_METHOD` handle keeps the module loaded. A missing method returns `NULL` with `LMX_UNAVAILABLE`. Multiple matches give `LMX_AMBIGUOUS`.

<a id="lmx_invoke"></a>
#### `lmx_invoke` · Call a bound method

`lmx_val *lmx_invoke(lmx_val *method, size_t argc, lmx_val *const *argv, lmx_val *named)`

Pass `method` from `lmx_bind`, a positional argument count `argc` and an array of handles `argv`. The `int` profile takes integer arguments. For a method without arguments, use `lmx_invoke(method, 0, NULL, NULL)`. Always pass `NULL` for `named` in this profile. That parameter is reserved for named arguments in other profiles.

Success returns an integer handle. Failure returns `NULL`. A wrong argument count or any named arguments give `LMX_ARGUMENT`. An unsuitable value kind gives `LMX_TYPE`. An integer outside the range of `int` gives `LMX_RANGE`.

[Back to the function list](#abi)

<a id="service"></a>
### Launching an LMX microservice

Your application controls startup. Under the [method contract](#methods), it attaches the service module, looks up the module’s startup method with `lmx_bind` and calls it with `lmx_invoke`. The module defines the method name and parameters. This requires a build that can attach modules and call their methods. Reading the service description with `lmx_read` only returns data.

The [order service example](read.html?doc=microservice&lang=en#run) shows how to build and run the service as a standalone program, place an order and check the response.

### Examples of optional operations

- **Data exchange.** After you attach the [JSON module](operators/document-json.en.md), `json.read` converts input bytes to LMX values. `json.write` performs the reverse conversion for values that JSON can represent. [JSON format](reading/json.en.md#reading-content).
- **Collaborative editing.** In [WorldWideMix](operators/basic.en.md#wwm-api), `wwm.open` starts a session with its own cursor. `wwm.edit` sends an edit with the revision number. If a conflict occurs, the application rereads the affected range. [Collaboration in Commander](read.html?doc=commander&lang=en#wwm).
- **Archives.** `archive.list` returns a table of file names and sizes. `archive.read` extracts the selected file. [Operators](operators/archive.en.md) · [Data compression](reading/compression.en.md#reading-content).
- **Labels.** `db.query` retrieves a sample record, `barcode.encode` encodes the sample ID and `pdf.page` places the barcode on a page. [SQL queries](reading/sql.en.md#reading-content) · [Barcodes](reading/barcodes.en.md#reading-content) · [Printing](reading/pdf-print.en.md#reading-content).
- **Images.** `image.info` returns image dimensions, `image.resize` scales the image and `image.canvas` changes the canvas size. [LMX Paint](read.html?doc=paint&lang=en#canvas) · [Pixels](reading/pixels.en.md#reading-content).
- **Audio.** `audio.decode` decodes a recording, and `signal.spectrum` computes its frequency spectrum. [Fourier transform](reading/fourier.en.md#reading-content).
- **Coordinates.** `geo.distance` calculates the distance between consecutive points along a route. `table.sum` adds the segment lengths. [Geodesy](reading/geodesy.en.md#reading-content).
- **Telemetry.** `sensor.read` takes a reading, and `series.window` selects the last ten values. When a specified condition holds, the application sends a message via `mqtt.publish`. [MQTT](reading/mqtt.en.md#reading-content).

<a id="usage"></a>
## Using the library

You can use all LMX capabilities in your application. In particular, you can [launch an LMX microservice](read.html?doc=microservice&lang=en) directly from the embeddable library, store data in LMX format, and more.

To call an LMX program from C, send a [message](#messages) with [`lmx_message`](#lmx_message). The reply is an LMX document. In Python, pass the same message to `context.message`. The request format comes from the LMX text interface for MCP.

Each context gives you an actor of its own. The actor runs on the thread that made the call and returns control to the caller when it finishes. Its graph and mailbox persist between calls. The actor can start children, which can in turn start children of their own.

The LMX program determines which actions are available. In the [adapter example](#bindings-example), listing method names lets clients discover and call them through the same messages.

<a id="availability"></a>
## Choosing a library

The [C example](c-api/example.c) and [Python example](c-api/example.py) use the same library with the functions declared in [lmx.h](c-api/lmx.h). The application binary interface (ABI) specifies how a program calls these functions and receives the results. This guide covers version 1. Use [`lmx_abi`](#lmx_abi) to check the version.

Choose a [kit for your system](read.html?doc=language&lang=en#compact). To use the library from Full, get headers and examples from the SDK or the [repository](https://github.com/michael0xf/LMX/tree/main/lmx-dev/libraries/api). Check the ABI version and architecture. The Embedded kits for macOS arm64, Linux (x86-64, ARM64), Windows x64 and Intel Macs (233-abi1-r38) include modules for [Free Pascal](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/pascal/README.md) and [Fortran 2008](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/fortran/README.md). Check [adapter availability by platform](read.html?doc=language&lang=en#embedded) and [verify the archive](verify-downloads.en.md#abi1).

The counter only needs the Compact library. The `lmx_message` examples require an application with a message handler, such as the [SDK demo application](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/README.md). In Compact without a handler, a valid message returns `NULL` with the error code `LMX_UNAVAILABLE`.

On **Android 11 or later**, select `jniLibs/arm64-v8a/liblmx.so` or `jniLibs/x86_64/liblmx.so` to match your application. You can link the library through the [Android NDK](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/README.md) without installing the APK in `compact/`.

The **Linux RISC-V 64** library `liblmx.so` requires an application built for RV64GC, LP64D and musl. The build runs the C example under QEMU. [Build and test instructions](https://github.com/michael0xf/LMX/blob/main/tools/embedded/rv64/README.md).

On **Windows NT x86**, `lmx.dll` provides the language API. Full includes a separate DLL for C libraries. In `LMX/abi/full/`, use `static.rsp` for static linking or `dynamic.rsp` to use `lmx_full.dll`. Both cover 198 libraries. See `check/l2/src/` for a sample LMX program.

In **WASI for Node.js 24**, the same 198 libraries are available as `.a` files and in loadable WebAssembly modules. See `abi/full/link.json` for their functions. From the extracted ZIP root, run `node abi/full/libraries.mjs --sql "SELECT 6*7 AS answer"`. It returns one row with the value 42. To call a SQLite function by name, save the example below as `test.mjs` next to `commander.mjs` and run `node test.mjs`.

```js
import {openFull} from './abi/full/full.mjs';
const full = await openFull();
const sqlite = await full.resolve('liblmx_sqlite3.a', 'sqlite3_libversion_number');
console.log(sqlite.fn());
```

Each module has its own linear memory. Pointers from this module refer to `sqlite.memory`. Pass values or copy data between modules.

Run `node abi/full/run.mjs programs/services` for an example in LMX. The `lmx_call` function passes an operation name and UTF-8 data. Read the reply with `lmx_result` before the next call. The `openHost()` function in `abi/full/host/index.mjs` provides Node.js applications with parallel computations, scientific formats, database clients and SFTP. Use `await` for network calls. LMX can only use operations granted by the application. See [library coverage and checks](commander-download.en.md#wasm) and the examples in `abi/full/README.md`.

The library is `liblmx.so` on Linux, `liblmx.dylib` on macOS or `lmx.dll` on Windows. In C, use `#include "lmx.h"` with the header from the same kit. The Linux libraries for x86-64 and ARM64 require glibc. To build and run the example, open a terminal in the `LMX-Embedded` folder. On macOS, use `@loader_path` in place of `$ORIGIN`.

```sh
cc example.c -L. -Wl,-rpath,'$ORIGIN' -llmx -o example
./example
```

<a id="messages"></a>
## Sending a message to an actor

This example requires a library with the handlers from [actions.lm2](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/actions.lm2). First ask the program what it can do. The [C example](c-api/message.c) sends the request with `lmx_message(c, request, sizeof request - 1)`. To try it in Python, run this example in the directory with the built library and the `lmx` package.

```python
import lmx

request = """message:
    id: "list-1"
    expression:
        invoke:
            method: "tools/list"
"""
with lmx.Context() as c:
    print(c.message_text(request))
```

The optional `limit` field in a local Embedded message raises the root actor’s turn limit in milliseconds. To request two hours, place `limit: 7200000` alongside `id`. An equal or smaller number or an omitted field leaves the current setting intact. Call `about` to read the current `limit`. Waiting for a child reply has its own timeout.

`message_text` returns a string and releases the temporary document. For field access, use `with c.message(request) as reply:`. In C, call `lmx_release` on each value you own. The actor’s collector may run while your program is still reading the reply.

The demo application lists four actions in response to `tools/list`. Use `catalogue` to look up an action by name and `about` to read information about the program. The other two actions let you work with child actors.

Ask a child to add seven to its counter by sending this `tools/call` request in the same context.

```lmx
message:
    id: "add-1"
    expression:
        invoke:
            method: "tools/call"
            params:
                name: "post"
                arguments:
                    actor: 0
                    value: 7
```

The application starts counter 0 on first use. Send another request with `id: "add-2"` and `value: 11`. The new total will be 18. To read the total, send zero. To start another counter, set `name: "spawn"` and omit `arguments`. Use the actor number in the reply as `actor` in the next request.

Match a reply to a request by comparing `message.correlation` with the original `id`. Use 1 to 32 ASCII letters, digits, hyphens or underscores for the identifier. Look inside `message.expression` for the `result` or for a `failure` that explains why the program refused the request.

### Several actors from C

Each call to [`lmx_open(LMX_ABI_1)`](#lmx_open) gives you an independent context. The [C example](c-api/actors.c) lets you choose the number of actors. Run `./actors 3`. On a single thread, the program adds seven to each counter and then reads the counters in reverse order. All three return seven.

The calling thread acts as the executor. In the [four-thread example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/tests/executor.c), each thread first runs an actor of its own. When the calls finish, the threads exchange actors. Each counter stays with its actor.

To delegate work within a graph, an LMX actor can create a child with `sys.thread` and send it mail with `post`. The [three-generation example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/tests/nested.lm2) shows a child distributing work to two children of its own and returning the result to the parent. The parent receives that mail when the host gives it another turn.

<a id="direct"></a>
## Direct kernel access

For everyday data operations you can call a function directly. To change a setting, for instance, open the document, find the field and write the new value.

| Task | Where to start |
| --- | --- |
| Read a document, find a field and save changes | [Document fields](#fields) |
| Select rows or sum a column | [LMX tables](#tables) |
| Edit a document in Python | [The lmx package](#python-client) |
| Look up a signature, check a result’s lifetime or understand an error | [C functions by task](#abi) |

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

Once `lmx_read` returns, the LMX table is already in memory. The kernel reader has built the document graph. Its `columns` field holds column descriptions and `rows` holds cells in row order. Your application can immediately read a cell, find matching rows or sum a column. No database server is required, and there are no additional modules to install or load.

The [C example](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/tests/table.c) looks up a field by its key, sums a column and checks the results after reading the document back.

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

The kernel provides all eight [table operations](#table-calls). C programs call `lmx_do`. The [Python client](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/python/tests/test_table.py) uses a `Table` object backed by the same library.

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

<a id="table-calls"></a>
### Table operation arguments

The call takes the form `lmx_do(c, operation, input, options)`. First pass the document’s `table` field as `input`. Then use the resulting table as `input`. You can prepare the `options` structure with `lmx_read`. Row indices start at zero.

| Name | What to pass | Result for the harvest report |
| --- | --- | --- |
| `table.open` | The `table` field and `NULL` for options | A table with four rows and five columns. An incomplete row or a duplicate column name prevents opening the table. |
| `table.cell` | The table, `row: 1` and `column: "tons"` | The number `8.75`. The row index must be in bounds. |
| `table.column` | The table and `column: "tons"` | An array of values in row order, `12.50, 8.75, 10.00, 21.30`. |
| `table.sum` | The table and `column: "tons"` | The sum `52.55`. An empty table gives zero. The column must contain numbers of the same kind. |
| `table.find` | The table and `key: 2` | A list of matching row indices, here just `1`. The text `"2"` and number `2` are distinct keys. |
| `table.where` | The table, `column: "tons"`, `op: "ge"` and `value: 10.00` | Indices `0, 2, 3`. The comparison `ge` means “greater than or equal to”. |
| `table.select` | The table and `rows: 0 2 3` | A new table containing the three selected rows. The optional `columns` parameter supplies column names in the desired order. Omit it to keep all columns. |
| `table.order` | The table and `column: "tons"` | Row indices `1, 2, 0, 3` in ascending order of yield. For descending order set `descending` to Boolean true. |

The comparisons for `table.where` are `eq` (equal), `lt` (less than), `le` (at most), `gt` (greater than) and `ge` (at least). To check the sum for the matching rows, the Python example passes their indices from `table.where` to `table.select`. The original table remains unchanged.

<a id="python-client"></a>
## Calling LMX from Python

In the [ctypes example](c-api/example.py), Python 3.11 or later calls C functions directly. With the `lmx` package from the [ABI 1 kit](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/compact/SDK.md), you can update the same counter as follows.

```python
import lmx

with lmx.Context() as c:
    with c.read("count: 0\n") as doc:
        doc["count"] += 1
        print(doc.dumps())
```

The result is `count: 1`. The package loads the same shared library as a C application. A field with a single numeric value behaves like a Python number.

<a id="abi"></a>
## C function reference · ABI 1

The [lmx.h header](c-api/lmx.h) declares 32 functions. Choose a task below or see the [complete example](c-api/example.c). The header supports C90 and later. In C++, the functions have C linkage. Windows uses the `__cdecl` calling convention. The signatures below omit the `LMX_API` and `LMX_CALL` macros.

| Task | Functions |
| --- | --- |
| [Sending a message](#messages) | [`lmx_message`](#lmx_message) |
| [Context and lifetime](#abi-context) | [`lmx_abi`](#lmx_abi) · [`lmx_open`](#lmx_open) · [`lmx_close`](#lmx_close) · [`lmx_release`](#lmx_release) |
| [Diagnostics](#abi-diagnostics) | [`lmx_status`](#lmx_status) · [`lmx_error`](#lmx_error) · [`lmx_diagnostic`](#lmx_diagnostic) |
| [Reading and writing a document](#abi-document) | [`lmx_read`](#lmx_read) · [`lmx_write`](#lmx_write) |
| [Inspecting a document and finding fields](#abi-lookup) | [`lmx_kind`](#lmx_kind) · [`lmx_count`](#lmx_count) · [`lmx_key`](#lmx_key) · [`lmx_at`](#lmx_at) · [`lmx_get`](#lmx_get) · [`lmx_nth`](#lmx_nth) |
| [Getting numbers, text or bytes](#abi-read-value) | [`lmx_as_long`](#lmx_as_long) · [`lmx_as_double`](#lmx_as_double) · [`lmx_view`](#lmx_view) |
| [Creating values](#abi-constructors) | [`lmx_new`](#lmx_new) · [`lmx_long`](#lmx_long) · [`lmx_double`](#lmx_double) · [`lmx_bool`](#lmx_bool) · [`lmx_text`](#lmx_text) · [`lmx_bytes`](#lmx_bytes) |
| [Editing a document](#abi-edits) | [`lmx_put_long`](#lmx_put_long) · [`lmx_put`](#lmx_put) · [`lmx_append`](#lmx_append) · [`lmx_erase`](#lmx_erase) |
| [Named operations](#abi-dispatch) | [`lmx_do`](#lmx_do) |
| [Module methods](#methods) | [`lmx_bind`](#lmx_bind) · [`lmx_invoke`](#lmx_invoke) |

### Reading the reference

A context of type `lmx_ctx *` holds the state of library calls. Use each context sequentially. The next call may come from a different thread. Independent contexts can run in parallel. A handle of type `lmx_val *` lets you work with a value without knowing its internal representation.

- Release every returned `lmx_val *` exactly once with [`lmx_release`](#lmx_release), including lookup results. Calls borrow their arguments for the duration of the call.
- If a function returning `lmx_val *` gives you `NULL`, check [`lmx_status`](#lmx_status) and [`lmx_error`](#lmx_error). A successful call with no useful result returns an `LMX_NULL` handle.
- Functions that report status return `LMX_OK` on success. On failure they return an [error code](#status-codes) and leave output variables unchanged.
- Pass names as NUL-terminated UTF-8 unless the call takes an explicit length. Measure buffer lengths in bytes. You can pass `NULL` as the input buffer address only when the length is zero.

<a id="abi-context"></a>
### Context and lifetime

<a id="lmx_abi"></a>
#### `lmx_abi` · Check the ABI version

`unsigned long lmx_abi(void)`

Before opening a context, compare the result with `LMX_ABI_1`. This function takes no arguments, returns `1UL` for ABI 1 and has no error result. If the versions differ, load a matching library. When resolving functions by name, first check that the library exports `lmx_abi`.

<a id="lmx_open"></a>
#### `lmx_open` · Open a context

`lmx_ctx *lmx_open(unsigned long abi)`

Pass the ABI version you expect in `abi`, here `LMX_ABI_1`. The returned context `c` holds the library state for your calls and the most recent diagnostic. An incompatible version or failure to create the context returns `NULL`. There is no context to query for details in that case.

<a id="lmx_close"></a>
#### `lmx_close` · Close a context

`int lmx_close(lmx_ctx *c)`

Pass the open context `c`. After `LMX_OK`, the pointer is invalid. Outstanding handles, including diagnostic snapshots, cause `LMX_BUSY` and leave the context open. Release them and try closing it again. If child actors are still finishing and the call returns `LMX_BUSY`, retry closing later.

<a id="lmx_release"></a>
#### `lmx_release` · Release a handle

`void lmx_release(lmx_val *v)`

Pass `v` once, even if the value is stale. This drops your reference, returns no result and preserves the last diagnostic. Passing `NULL` does nothing. If you release a document before a field obtained from it, that field still keeps the document alive.

[Back to the function list](#abi)

<a id="abi-diagnostics"></a>
### Diagnostics

<a id="lmx_status"></a>
#### `lmx_status` · Read the status code

`int lmx_status(lmx_ctx *c)`

If a call returns `NULL` instead of a value, ask `c` for the [last operation’s status](#status-codes). Success is `LMX_OK`. Passing `NULL` as `c` returns `LMX_ARGUMENT`. Reading the code leaves it intact. Save it before trying another operation, which will replace it.

<a id="lmx_error"></a>
#### `lmx_error` · Read the error message

`const char *lmx_error(lmx_ctx *c)`

To report a failure, ask `c` for its NUL-terminated UTF-8 message. The context owns the string. Copy it before the next operation or before closing `c`. Do not free it. Use `lmx_status` to check for success. Passing `NULL` as the context gives the message `Invalid context`.

<a id="lmx_diagnostic"></a>
#### `lmx_diagnostic` · Save diagnostic details

`lmx_val *lmx_diagnostic(lmx_ctx *c)`

For logging or highlighting an error, request an independent snapshot of the diagnostic in `c`. It contains `code`, `message`, `operation` and, when known, `path`, `line`, `column`, `offset`, `module`, `reason`. Lines and columns start at one. Byte offsets start at zero. If allocation fails, the function returns `NULL` and preserves the original code and message.

[Back to the function list](#abi)

<a id="abi-document"></a>
### Reading and writing a document

<a id="lmx_message"></a>
#### `lmx_message` · Send a message and receive a reply

`lmx_val *lmx_message(lmx_ctx *c, const void *p, size_t n)`

Pass one UTF-8 [message](#messages) in `p` and its size in bytes in `n`, excluding the terminating zero. The first call starts the LMX application in context `c`. Each call gives the actor a turn to accept mail and handle the request. The returned document stays valid across subsequent calls. Release it with `lmx_release`.

A refusal from the application is a document with a `failure` field. A parse error returns `NULL` with `LMX_PARSE`. If the status is `LMX_UNKNOWN_OUTCOME`, check whether the action took effect before repeating it.

<a id="lmx_read"></a>
#### `lmx_read` · Read a document from memory

`lmx_val *lmx_read(lmx_ctx *c, const void *p, size_t n)`

Supply context `c`, address `p` and the exact byte length `n` of the UTF-8 document. For example, `count: 0\n` occupies nine bytes excluding the C terminator. The result is the document root. Reading neither executes code nor opens files named in the text. Syntax errors return `NULL` with `LMX_PARSE`. Use `lmx_diagnostic(c)` to locate the error.

<a id="lmx_write"></a>
#### `lmx_write` · Serialize a document

`lmx_val *lmx_write(lmx_val *v)`

Pass the value `v` to obtain a handle to its UTF-8 representation in LMX. Use `lmx_view` to access the bytes and length. The writer preserves the data. Original spacing and comments may change. If LMX cannot represent a value, for example an external resource, the result is `NULL` with `LMX_FORMAT`.

[Back to the function list](#abi)

<a id="abi-lookup"></a>
### Inspecting a document and finding fields

<a id="lmx_kind"></a>
#### `lmx_kind` · Identify the kind of a value

`int lmx_kind(lmx_val *v, int *kind)`

Pass `v` and the address of an `int` named `kind`. On `LMX_OK`, it holds one of the [kind codes](#kind-codes). The field `count: 0` is an `LMX_STRUCT` containing one numeric literal. A stale handle gives `LMX_STALE`. Passing `NULL` for `kind` gives `LMX_ARGUMENT`.

<a id="lmx_count"></a>
#### `lmx_count` · Count entries

`int lmx_count(lmx_val *v, size_t *n)`

For a structure or array `v`, pass the address of a `size_t` counter `n`. On `LMX_OK`, it holds the number of entries, including repeated and unnamed ones. An empty container has zero entries. A scalar gives `LMX_TYPE`. Use `lmx_view` for the byte length of text.

<a id="lmx_key"></a>
#### `lmx_key` · Get an entry’s name

`lmx_val *lmx_key(lmx_val *v, size_t index)`

When iterating over `v`, supply the zero-based `index`. A named entry returns a text handle. An unnamed entry returns an `LMX_NULL` handle. Release either result. An index outside the container returns `NULL` with `LMX_RANGE`.

<a id="lmx_at"></a>
#### `lmx_at` · Get an entry by position

`lmx_val *lmx_at(lmx_val *v, size_t index)`

Supply container `v` and a zero-based `index`. The result is a handle to the value at that position, whether named or unnamed. The last entry of a nonempty container has index `n - 1`. An invalid index returns `NULL` with `LMX_RANGE`. A scalar gives `LMX_TYPE`.

<a id="lmx_get"></a>
#### `lmx_get` · Find a unique field

`lmx_val *lmx_get(lmx_val *v, const char *key)`

Pass `v` and a NUL-terminated UTF-8 name `key`. Dots and backslashes in the name are literal. A single match returns the field. No match returns `NULL` with `LMX_NOT_FOUND`. Multiple matches give `LMX_AMBIGUOUS`.

<a id="lmx_nth"></a>
#### `lmx_nth` · Choose one occurrence of a name

`lmx_val *lmx_nth(lmx_val *v, const char *key, size_t bytes, size_t occurrence)`

To select a field in `v`, pass its name `key`, the name’s byte length `bytes` and the zero-based `occurrence`. Only matching fields count. For example, `lmx_nth(v, "tag", 3, 1)` returns the second `tag` field. A missing occurrence returns `NULL` with `LMX_NOT_FOUND`.

[Back to the function list](#abi)

<a id="abi-read-value"></a>
### Getting numbers, text or bytes

<a id="lmx_as_long"></a>
#### `lmx_as_long` · Read an integer

`int lmx_as_long(lmx_val *v, long *out)`

Pass `v` and the address of a `long` variable `out`. On `LMX_OK`, it holds the integer from the value itself or from the field’s sole literal. An `LMX_BOOL` yields 0 or 1. The text `"42"` and the field `count: 0 1` give `LMX_TYPE`. A value outside `LONG_MIN` through `LONG_MAX` gives `LMX_RANGE`.

<a id="lmx_as_double"></a>
#### `lmx_as_double` · Read a floating-point number

`int lmx_as_double(lmx_val *v, double *out)`

Pass `v` and the address of a `double` variable `out`. On `LMX_OK`, it holds the number from the value or the field’s sole literal. An integer must be exactly representable as a `double`. Conversion requiring rounding gives `LMX_RANGE`. Text and unevaluated expressions give `LMX_TYPE`.

<a id="lmx_view"></a>
#### `lmx_view` · Access the bytes of a value

`int lmx_view(lmx_val *v, const void **p, size_t *bytes)`

For text, binary data or a field containing one text literal, pass `v` and the addresses of a pointer `p` and a length `bytes`. On `LMX_OK`, they describe a read-only span. It can be empty and need not end in NUL. The span remains valid until `lmx_release(v)`, even if the document changes. Do not free it separately. An unsuitable kind gives `LMX_TYPE`. A fresh request on a stale field gives `LMX_STALE`.

[Back to the function list](#abi)

<a id="abi-constructors"></a>
### Creating values

<a id="lmx_new"></a>
#### `lmx_new` · Create an empty value

`lmx_val *lmx_new(lmx_ctx *c, int kind)`

In context `c`, choose a `kind`. Use `LMX_STRUCT` for an empty structure, `LMX_ARRAY` for a growable array or `LMX_NULL` for an explicit null value. Other kinds require specific constructors. An unsupported kind returns `NULL` with `LMX_TYPE`. Allocation failure gives `LMX_MEMORY`.

<a id="lmx_long"></a>
#### `lmx_long` · Create an integer

`lmx_val *lmx_long(lmx_ctx *c, long x)`

To pass a number as an argument or add it to an array, supply context `c` and a `long` value `x`. The result is an `LMX_INTEGER` handle. Check the range before casting a wider number to `long`. Allocation failure returns `NULL` with `LMX_MEMORY`.

<a id="lmx_double"></a>
#### `lmx_double` · Create a floating-point value

`lmx_val *lmx_double(lmx_ctx *c, double x)`

Supply `c` and a `double` value `x`, such as `8.75`. The result is an `LMX_REAL` handle. Infinity and `NaN` (not a number) return `NULL` with `LMX_RANGE`. Allocation failure returns `NULL` with `LMX_MEMORY`.

<a id="lmx_bool"></a>
#### `lmx_bool` · Create a Boolean

`lmx_val *lmx_bool(lmx_ctx *c, int x)`

Supply context `c` and pass exactly 0 or 1 in `x`. The result is an `LMX_BOOL` handle. Any other number returns `NULL` with `LMX_ARGUMENT`. Use `lmx_kind` to distinguish a Boolean from an integer with the same numerical value.

<a id="lmx_text"></a>
#### `lmx_text` · Copy text

`lmx_val *lmx_text(lmx_ctx *c, const char *s, size_t n)`

Pass `c`, address `s` and the UTF-8 byte count `n`. For example, `lmx_text(c, "кот", 6)` copies three letters when the C string uses UTF-8. The `LMX_TEXT` handle owns a copy, including any NULs within the span. Invalid UTF-8 or a nonzero length with `s == NULL` returns `NULL` with `LMX_ARGUMENT`.

<a id="lmx_bytes"></a>
#### `lmx_bytes` · Copy binary data

`lmx_val *lmx_bytes(lmx_ctx *c, const void *p, size_t n)`

Supply `c`, address `p` and length `n`. The resulting `LMX_BYTES` handle owns an exact copy of all bytes, with no encoding check. Calling `lmx_bytes(c, NULL, 0)` creates an empty buffer. A null `p` with a nonzero length returns `NULL` with `LMX_ARGUMENT`.

[Back to the function list](#abi)

<a id="abi-edits"></a>
### Editing a document

In these calls, `key` names one field. An edit either succeeds in full or leaves the previous version intact. After success the document root and the edited container remain usable. Other handles into the previous version report `LMX_STALE`. Release them and look up the entries again.

<a id="lmx_put_long"></a>
#### `lmx_put_long` · Set an integer field

`int lmx_put_long(lmx_val *v, const char *key, long x)`

Set field `key` in structure `v` to the `long` value `x`. For example, `lmx_put_long(doc, "count", 1)` changes `count: 0` to `count: 1` in place. A missing field is added at the end. Success gives `LMX_OK`. Multiple matches give `LMX_AMBIGUOUS`.

<a id="lmx_put"></a>
#### `lmx_put` · Set a field to a value

`int lmx_put(lmx_val *v, const char *key, lmx_val *value)`

Pass structure `v`, name `key` and a `value` from the same context. On `LMX_OK`, a copy replaces the existing field at its original position or appears at the end of the structure. You still own the `value` handle. Repeated names give `LMX_AMBIGUOUS`. A different context gives `LMX_CONTEXT`.

<a id="lmx_append"></a>
#### `lmx_append` · Append an entry

`int lmx_append(lmx_val *v, const char *key, lmx_val *value)`

Supply container `v`, name `key` and `value`. On `LMX_OK`, the container ends with a new entry holding a copy of the value. A structure can have repeated names. For an unnamed entry pass `NULL` as `key`. A different context, an incompatible element type or an attempt to grow a fixed-size array causes failure.

<a id="lmx_erase"></a>
#### `lmx_erase` · Remove an entry by position

`int lmx_erase(lmx_val *v, size_t index)`

Pass container `v` and a zero-based `index`. On `LMX_OK`, only this occurrence is removed. Subsequent entries move down one index. An out-of-bounds index gives `LMX_RANGE`. The container must permit removal.

[Back to the function list](#abi)

<a id="abi-dispatch"></a>
### Named operations

A named operation takes a single call to `lmx_do`. The set of available names depends on the build.

<a id="lmx_do"></a>
#### `lmx_do` · Run a named operation

`lmx_val *lmx_do(lmx_ctx *c, const char *operation, lmx_val *input, lmx_val *options)`

Pass context `c`, the name `operation` and two values from that context, `input` and `options`. The name selects an operation such as [`table.sum`](#table-calls). Pass `NULL` to omit an argument or an `LMX_NULL` handle for an explicit null value. The operation determines the result. On failure the function returns `NULL`. Check for an unavailable operation (`LMX_UNAVAILABLE`), denied access (`LMX_DENIED`) or an unsuitable value (`LMX_TYPE`).

[Back to the function list](#abi)

<a id="kind-codes"></a>
### Value kinds

| Code | Meaning |
| --- | --- |
| `LMX_NULL` (1) | An explicit null value with a valid handle. |
| `LMX_BOOL` (2) | Boolean. |
| `LMX_INTEGER` (3) | Integer. |
| `LMX_REAL` (4) | Real number. |
| `LMX_TEXT` (5) | UTF-8 text. |
| `LMX_BYTES` (6) | Arbitrary bytes. |
| `LMX_STRUCT` (7) | Structure with ordered entries. |
| `LMX_ARRAY` (8) | Array of elements. |
| `LMX_LINK` (9) | Link to a node in the data graph. |
| `LMX_METHOD` (10) | Method bound to an owner. |
| `LMX_RESOURCE` (11) | Resource with its own lifetime, such as an open session. |
| `LMX_OTHER` (12) | A node without a more specific ABI 1 code. |

[Back to the function list](#abi)

<a id="status-codes"></a>
### Status and error codes

| Code | What happened |
| --- | --- |
| `LMX_OK` (0) | The operation succeeded. |
| `LMX_NOT_FOUND` (1) | The requested name or occurrence was not found. |
| `LMX_TYPE` (2) | The operation cannot accept this kind of value. |
| `LMX_RANGE` (3) | A number or index is outside the supported range. |
| `LMX_PARSE` (4) | The input document could not be parsed. |
| `LMX_AMBIGUOUS` (5) | A unique match was required, but several were found. |
| `LMX_STALE` (6) | The document changed. Obtain a fresh handle. |
| `LMX_BUSY` (7) | The context is busy or live handles prevent closing. |
| `LMX_LIMIT` (8) | A configured limit such as size or depth was exceeded. |
| `LMX_MEMORY` (9) | Memory allocation failed. |
| `LMX_CONTEXT` (10) | The values belong to different contexts. |
| `LMX_DENIED` (11) | Permission to perform this action was denied. |
| `LMX_UNAVAILABLE` (12) | No implementation of the operation or method is available. |
| `LMX_FORMAT` (13) | The target format cannot represent the data. |
| `LMX_IO` (14) | An input, output or network operation failed. |
| `LMX_FOREIGN` (15) | Code in another language raised an exception. |
| `LMX_CANCELLED` (16) | The operation was cancelled. |
| `LMX_UNKNOWN_OUTCOME` (17) | The response was lost. Check whether the action took effect before retrying. |
| `LMX_ARGUMENT` (18) | A call argument is invalid. |
| `LMX_CONFLICT` (19) | The starting revision or the agreed plan has changed. |

[Back to the function list](#abi)

<a id="loader"></a>
## Built-in loader

The Compact library contains the LMX kernel, the module loader, [libcurl](operators/net.en.md) and their dependencies. The loader verifies the catalogue signature, file size and SHA-256 digest. It keeps packages marked `archive: "file"` intact and extracts other archives. The graphical and terminal clients call the same library functions.

<a id="loader-api"></a>
### The two loader functions

These functions are declared in [lmx_loader.h](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/compact/lmx_loader.h). Call them one at a time. Both return zero on success and a nonzero value on failure. Messages go to the application’s standard output and error streams.

<a id="lmx_loader_check"></a>
#### `lmx_loader_check` · Check the module list

`int lmx_loader_check(void)`

This function takes no arguments and verifies the built-in signed module list. The library contains everything needed for this check. If it fails, read the loader’s diagnostic before installing modules.

<a id="lmx_loader_apply"></a>
#### `lmx_loader_apply` · Inspect or change an installation

`int lmx_loader_apply(const char *action, const char *name, const char *version, const char *folder, int online, int consent)`

The `action` argument selects what to do. Pass NUL-terminated UTF-8 strings. For example, `lmx_loader_apply("list", NULL, NULL, NULL, 0, 0)` displays the local list. Replace `"list"` with `"about"` to display the author information and license. Before an online installation, obtain user consent, refresh the local copy of the signed catalogue with `lmx_loader_apply("list", NULL, NULL, NULL, 1, 1)` and check the return code.

For installation (`"add"`) and removal (`"remove"`), supply `name` and `version`. Use `folder` for a directory containing installation files, or `NULL` if no directory is needed. First preview the plan with `consent = 0`. Once the user agrees, repeat the call with `consent = 1`. Network access requires both `online = 1` and `consent = 1`. A missing required argument causes failure. Installing a module does not run it.

To download a build for another platform, copy the first two fields of a list entry into `name` and `version`. For example, `lmx_loader_apply("add", "lmx-compact@windows-x86_64", "233-r38", NULL, 1, 0)` previews the Windows x64 ZIP download even on Linux. Use the same name and platform suffix for removal.

<a id="mix"></a>
## Mix documents

The `mix.*` operations define how the kernel should expose markup through the C API. Ordinary field access with `lmx_read` works independently of these operations.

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

The names below describe additional `lmx_do` operations. Each requires support in your build.

- **Settings.** `path.get` selects a value by a sequence of names and indices. `data.overlay` applies user settings over shared defaults, and `data.origin` identifies the source of a value. [Configuration files](reading/configuration.en.md#reading-content).
- **Validation.** `schema.check` returns paths to missing fields and values of the wrong type. `data.pick` retains the specified fields.
- **Changes.** `data.diff` compares two revisions. `data.patch` checks the original values and applies the changes or reports the path to a conflict. `data.invert` builds the reverse patch.
- **References.** `graph.walk` visits document nodes, and `graph.refs` finds all paths to a given node. [Copying and links](operators/graph.en.md#operator-copy).
- **Text positions.** `text.lines` lists the offsets of line starts. `text.position` maps an offset to a line and column. [Text operations](operators/text.en.md).
- **Tables.** `table.index` builds a key index. `table.join` joins the table to a field directory, `table.group` groups rows by crop and `table.transpose` swaps rows and columns.
- **Reuse.** `plan.make` saves a sequence of operations and their options. `plan.run` applies the sequence to another document with the same field names.

<a id="network"></a>
## Networking and installation through `lmx_do`

The names below describe extensions for networking and module management. Each call requires the corresponding implementation in the library.

- `http.get` returns the status code, headers and response body. Check the status code before parsing the document. `http.download` writes the data to a file with a size limit. [HTTP](reading/http.en.md#reading-content).
- `module.list` lists available versions for all platforms. `module.plan` reports the source, installation directory, dependencies and download size. The local list is sufficient to prepare a plan.
- `module.apply` executes an approved installation plan. The loader verifies the signature on the list and checks the file size and checksum. It can retrieve files from GitHub, a GitLab mirror or a local directory. [Checksums](reading/checksums.en.md#reading-content).
- `module.find` is intended to locate an installed version. Loading by absolute path and unloading are available through [`module.attach` and `module.detach`](#module-lifetime).

The loader is the same in [Full](index.html?lang=en#downloads) and Compact. Both ship the LMX graph with the native code for the selected platform. Full adds the libraries and applications, including the Commander shell. Your application can call the [built-in installer](#lmx_loader_apply) to install a C compiler or Python. It shows available versions and download sizes. Once you confirm, it automatically downloads, verifies and installs the package. [How the loader works](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/README.md).

<a id="catalog"></a>
## Library catalog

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
## Calling Python from C and LMX

This reverses the direction of the [Python client example](#python-client). This scenario requires the `python.*` operations and support for session methods. A Python program calling the LMX library directly does not require either.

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
