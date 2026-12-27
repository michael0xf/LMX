# Embedded LMX

Keep the shared library, the three headers and the licenses together. The same
library supplies the 31 functions in `lmx.h` (ABI 1) and the two loader
functions in `lmx_loader.h`. The complete list is in `exports.txt`.

Run `./check` in the unpacked directory to read a counter and verify the
built-in signed list. This check needs no compiler, Python, network access
or user profile. Run `./check about` to print the MIT license, author,
email address and website. On Windows use `check.exe`.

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
its context. Serialize calls within a process.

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

## Optional native methods

The header `lmx_module.h` describes the initial fixed integer profile.
To load a trusted local library into the calling process, pass its
absolute path as `lmx_text` to `module.attach` and set the boolean option
`consent`. A method returned by `lmx_bind` retains the module until
`lmx_release`. Call `module.detach` on the owner once all its methods
have been released. A live method gives `LMX_BUSY`. Unavailable
operations give `LMX_UNAVAILABLE`.
The repository contains a [generator and a local example](https://github.com/michael0xf/LMX/tree/main/lmx-dev/libraries/api/bindings).
The generator and third-party modules are separate from this SDK.

## Module loader

The library includes the full LMX graph. Call `lmx_loader_check()` to
verify the built-in list, or `lmx_loader_apply("about", NULL, NULL, NULL, 0, 0)`
to print the license. Both functions return zero on success.

To preview the local list call `lmx_loader_apply("list", NULL, NULL, NULL, 0, 0)`.
To preview a local installation call `lmx_loader_apply("add", name, version, folder, 0, 0)`.
Repeat with the final argument set to 1 after the user agrees. With
`"remove"` supply the same name and version and a null folder. This
interface never launches applications.
