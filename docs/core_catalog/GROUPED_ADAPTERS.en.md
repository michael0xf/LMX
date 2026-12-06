# Shared DATA and library groups for adapters

Lingvamyxa (LMX) adapters live in [bindings](bindings). Each package `.lm2` source contains one complete top-level package graph. For example, [math.lm2](bindings/math.lm2) contains `math`, its libraries and subpackages. The extension supplies L2, so individual C calls do not need another `L2:` block.

## Shared declarations

Within a package and library, methods whose complete argument and result declarations match share one DATA parent. Types, names, argument order, and result presence/type are preserved. Each method retains its own body.

Group names such as `double`, `float`, `x` and `xy` are ordinary graph data names. Following a path does not invoke a same-named method. These names organize similar declarations; they do not add a new signature identity or dispatch mechanism.

SDL's `sqrt` and `atan` share `math\sdl\double\x`, which declares `double: x` and `return: double` once. `SDL_double_x :: math\sdl\double\x` describes that DATA. The library contains real typed references named `sqrt` and `atan`, each pointing to its corresponding child CODE.

## Calls and library selection

With the package available to the calling code:

```lm2
copy: math
sqrt(81.0)
```

The copied reference preserves its actual CODE parent and DATA. The library reference `math\sdl\sqrt(81.0)` and the full body path `math\sdl\double\x\sqrt(81.0)` also select that method. Cephes remains available as `math\cephes\sqrt(81.0)`.

The common `math\sqrt` and `math\atan` references currently select SDL. [bindings/defaults.lmx](bindings/defaults.lmx) records conflicting-name choices as pairs of public and library paths. Changing a choice preserves all library-specific paths. A public callable that conflicts with a subpackage or library node receives the `_call` suffix.

## Arguments and binding

Ordinary adapters do not mark every input `required`. An uninitialized source-graph record does not cancel an available lexical value in the active frame. Calls sharing active DATA retain its places under the ordinary rules; a supplied argument updates its corresponding place. A value from another caller namespace uses receiving-side `dynamic` permission.

When no admissible value exists, `uninit:T` does not satisfy consumption of initialized `T`. The separate `required` contract demands an explicitly supplied argument for that particular invocation, including when the frame or initializer data already contain a value. See the [semantics](../spec/LMX_semantics.en.md#required-receiver).

## Native types and C calls

A method receives arguments through its shared DATA and calls the selected library's concrete `c.<name>`. Argument and result declarations retain the native contract: pointers, structures passed by value, callbacks and integers of different widths remain distinct. Component declarations in `bindings/native/` associate source types and selected headers with the C gates.

A pointer passes an existing address; the caller supplies a valid object, sufficient storage and the required lifetime. Passing a structure by value follows its C declaration. A callback retains its exact signature, calling convention and lifetime. The method help after the arguments carries the resource, output and error contracts found in its sources. Application conversions and resource management use ordinary LMX methods.

Calls use the selected definitions in `bindings/` and the library's native build profile. The header census in `bindings/source/catalog/` and generation plans in `bindings/source/plans/` serve preparation and verification tools. The adapter body refers directly to the C name.

A source declaration does not establish availability in every build. Conditional branches, platform types, varargs, application hooks and missing definitions retain their precise status. Supported forms are checked against the selected headers, compiler definitions and link targets; individual checks do not establish acceptance of the entire collection.

For example, generate the native declarations needed by `ZSTD_CCtxParams_init_advanced`:

```sh
python3 docs/core_catalog/tools/native_bindings.py --catalog-root docs/core_catalog --entry capi_69505a85fb6391d9 --output-dir build2/native-profile
```

The consumer adds `build2/native-profile` to its generated-header search path and selects the actual Zstandard headers, compiler definitions and libraries for its build. The emitter writes helpers from the retained native declarations, preserving their type qualifiers. Emitting these headers does not compile or link the library. A consumer selects all reachable entries of its program; the remaining component headers in that generated include set are empty.

## Help and regeneration

After the arguments, help includes the method's own source comments and usage examples where those exist in the retained headers, library documentation or example programs. Missing individual prose and example coverage is recorded in `bindings/help/index.json.gz`; a declaration-only card identifies that gap. A generated `call_shape` illustrates the arguments and call syntax and is counted separately from substantive documentation or an example of the operation's behavior. Ownership and error conventions are not inferred from names.

Upstream examples and call templates whose inputs come from the caller are identified separately. Inputs receive admissible values through the ordinary binding rules. A template in a separate DATA scope forwards its arguments explicitly; methods within the same active lexical DATA can use their shared places.

From the project root:

```sh
python3 docs/core_catalog/tools/build_adapter_drafts.py --catalog-root docs/core_catalog --bindings-only
python3 docs/core_catalog/tools/build_library_help.py --catalog-root docs/core_catalog --refresh-binding-sources
python3 docs/core_catalog/tools/build_c_catalog.py --catalog-root docs/core_catalog --regenerate-projections
python3 docs/core_catalog/tools/check_adapter_drafts.py --catalog-root docs/core_catalog --report build2/grouped-adapters-check.json
python3 tools/build_site_index.py --refresh-adapter-help
```

Canonical generation facts remain in `bindings/source/`. `--bindings-only` uses the retained declaration and profile facts. `bindings/index.json.gz` is a derived path/line projection for documentation and checks; the actual bodies and typed references are written in `.lm2` sources. A method link opens its first declaration beside its DATA and help. The site refresh copies method help and reviewed component examples, then updates source anchors. `--refresh-adapter-links` updates only the source links.
