# LMX Compact · Embedded ABI 1

Keep the shared library, the three headers and the licenses together. The same
library supplies the 32 functions in `lmx.h` (ABI 1) and the four loader
functions in `lmx_loader.h`. The complete list is in `exports.txt`.

Run `./check` in the unpacked directory to read a counter and verify the
built-in signed list. This check needs no compiler, Python, network access
or user profile. Run `./check about` to print the MIT license, author,
email address and website. On Windows use `check.exe`.

The [bindings guide](bindings/README.md) lists the C++ header, Python
package and all language adapters, their dependencies and tests. To
build a C client, include `lmx.h` and link the shared library as in
the commands below. Python imports `lmx` directly from this directory.

The embedded loader stores modules, its accepted catalogue and working
files in `data/modules` beside the shared library. A host can specify an
absolute installation directory in `LMX_APP_DIR`. The loader then uses
`data/modules` under that directory. Installation requires write access.
The built-in self-check and document operations need no storage directory.

## Sending a message

Use `lmx_message(context, bytes, length)` from C or `context.message(source)`
from Python. Both take the same UTF-8 request as the LMX text endpoint
of the Model Context Protocol (MCP) adapter. Build `message.c` as shown
below for `example.c`. It prints the list of actions.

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

For a local Embedded message, add `limit: 7200000` alongside `id` to
request a longer root actor turn in milliseconds. Only a larger integer
updates the actor's existing setting. Omission, zero and smaller values
preserve it across calls. Invalid values such as fractions, negative
numbers and values outside the clock range are rejected. The example
application's `about` action returns the current `limit`. It is separate
from the wait for a child reply and the lifetime of a returned document.

`message_text` copies the response and releases temporary handles. Use
`with c.message(request) as reply:` for access to individual fields.

Each context starts its own application graph on the first message.
The caller runs the root actor. Its graph and mailbox survive between
calls. Each call gives it a turn to accept pending mail and dispatch the
request. Use a context sequentially. The next call can run on another
thread. Independent contexts can run in parallel. The application can
start children, which can in turn create their own actors. No HTTP server, external database, network or worker
pool is required. The SQLite catalogue is embedded and read-only.

Use `tools/call` with `params.name` and optional `params.arguments`.
This sample application publishes `catalogue` (optional text `query`),
`about`, `spawn` and `post`. Each `spawn` creates a counter and returns
its index. In `post`, pass `value` and optionally `actor`. The default
counter 0 starts on demand. Zero reads its total. State survives
until the context closes. The LMX application chooses the actions.

A reply is an independent document. Match its `message.correlation`
with the original `id`. Read the JSON text in `message.expression.result.json`
or `message.expression.failure.json`. Invalid envelopes return NULL.
Do not automatically retry a call when its outcome is unknown.

## Several actors in C

Call `lmx_open(LMX_ABI_1)` once for each independent actor. Build
`actors.c` like `example.c` and run `./actors 3` to create three. One
thread adds seven to each counter and reads the results in reverse
order. Each actor keeps its own state. Release each reply and close
each context with `lmx_close`.

## A C host

The C90 example reads `count: 0`, increments the field and writes the
result to standard output. Run the command for your platform in this
directory. Keep the executable next to the library.

| Platform | Build the example |
|---|---|
| Linux | `gcc -std=c90 example.c -L. -Wl,-rpath,'$ORIGIN' -llmx -o example` |
| macOS | `gcc -std=c90 example.c -L. -llmx -o example` |
| Windows with MinGW-w64 | `gcc -std=c90 example.c liblmx.dll.a -o example.exe` |

Run `./example` or `example.exe`. Windows also includes `lmx.def` for tools
that generate their own import libraries. Use the same architecture as
the library and check `lmx_abi()` before calling `lmx_open(LMX_ABI_1)`.
Release each value once, including results of lookups, before closing
its context. Use one caller at a time per context. Independent contexts can run in parallel.

Build and run `table.c` the same way as `example.c`. The reader creates
the table in the kernel. The example reads the columns and rows directly
from that graph, looks up a key, checks two sums, then writes and rereads
the document. No database, additional module or network is needed.
This preview implements `table.open`, `table.cell`, `table.column`,
`table.find`, `table.where`, `table.order`, `table.select` and
`table.sum`. The source stays in its original order.

## Python

The standalone `ctypes` example requires Python 3.11 or later. From this
directory run `python3 example.py "$PWD/liblmx.so"` on Linux or
`python3 example.py "$PWD/liblmx.dylib"` on macOS. In Windows PowerShell
run `py -3 example.py (Resolve-Path .\lmx.dll).Path`.

The bundled `lmx` package supports Python 3.9 or later. Keep the `lmx`
directory next to the shared library. Start Python in the unpacked
directory and run the same update through the package.

```python
import lmx

with lmx.Context() as ctx, ctx.read(b"count: 0\n") as doc:
    doc["count"] += 1
    print(doc.dump_bytes().decode("utf-8"), end="")
```

## Explicit native modules (ABI 1 compatibility)

The header `lmx_module.h` describes the initial fixed integer profile.
To load a trusted local library into the calling process, pass its
absolute path as `lmx_text` to `module.attach` and set the boolean option
`consent`. A method returned by `lmx_bind` retains the module until
`lmx_release`. Call `module.detach` on the owner once all its methods
have been released. A live method gives `LMX_BUSY`. Unavailable
operations give `LMX_UNAVAILABLE`.

For a working example of exposing adapter methods through messages, see
[the LMX application](https://github.com/michael0xf/LMX/tree/main/lmx-dev/libraries/api/examples/bindings).
It uses the same message API and builds separately from the supplied application.

## Module loader

The library includes the full LMX graph. Call `lmx_loader_check()` to
verify the built-in list, or `lmx_loader_apply("about", NULL, NULL, NULL, 0, 0)`
to print the license. Both functions return zero on success.

Use `lmx_loader_list` to obtain the catalogue as data. No module is
installed by listing it, looking up a name or calling a function.
`lmx_loader_install` accepts the exact selection made by the host. A
single row and a group of rows use the same function.

```c
size_t bytes = 0, completed = 0;
char *rows;
int rc = lmx_loader_list(NULL, 0, 0, NULL, 0, &bytes);
if (rc) return rc;
rows = malloc(bytes);
if (!rows) return 2;
rc = lmx_loader_list(NULL, 0, 0, rows, bytes, &bytes);
if (!rc) fputs(rows, stdout);
free(rows);
if (rc) return rc;
/* After the host selects toy from a local copy of the repository. */
return lmx_loader_install("toy@any\t1", folder, 0, 1, &completed);
```

The list is UTF-8 TSV without a header. Each LF-terminated row contains
`name@platform`, version, kind, size in bytes, dependencies, license,
SHA-256, entry path and a local flag (1 for the current target or `any`).
The size includes the final NUL. A short buffer returns 1 and the new
size. Other errors return 2. To request an online catalogue refresh, use
`online=1` and `consent=1` on the size query, then read the accepted cache
offline. The loader can retain a previously verified list if the refresh fails.

Pass only the first two fields of each chosen row, separated by a tab,
with LF between pairs. Omitting `@platform` selects a compatible variant.
The loader validates every pair against one signed catalogue before it
starts copying. It rejects unknown or repeated selectors. Supply any
missing dependencies first, in the same selection or a previous call.
Installation requires consent. HTTPS also requires `online=1`. A local
folder may contain `modules.lmx` and the payloads under their signed paths.

Each module is published separately. On failure, `completed` counts the
successful prefix. Retrying accepts matching installed entries and checks
the bytes of single-file modules again. Installing a static archive leaves
linking to the application build.

The Python adapter accepts an individual catalogue row or a list of rows.

```python
loader = lmx.Loader()
rows = loader.list()
toy = next(r for r in rows if r[:2] == ("toy@any", "1"))
loader.install(toy, folder=repository_root, consent=True)
# For a group chosen by the application, pass the selected rows together.
# loader.install(selected_rows, folder=media_root, consent=True)
```

To preview the local list call `lmx_loader_apply("list", NULL, NULL, NULL, 0, 0)`.
To preview a local installation call `lmx_loader_apply("add", name, version, folder, 0, 0)`.
Repeat with the final argument set to 1 after the user agrees. With
`"remove"` supply the same name and version and a null folder. This
interface never launches applications.
