# Shared DATA and library groups for adapters

An adapter is an LMX method that passes arguments to a C function and returns its result. In the [square example](bindings/help/platform_extra_sdl3.md#example), the adapter passes an area to SDL’s square root function. The application uses the side length to calculate the perimeter.

A package keeps its adapters in one file. For example, [math.lm2](bindings/math.lm2) groups mathematical operations from different libraries. The `.lm2` extension selects L2, where methods can call C functions.

## Shared declarations

DATA describes what a method receives and returns. In SDL, square root and arctangent both take one argument `x` of type `double` and return a `double`. Both methods therefore share the declaration at `math.sdl\case\double\x`.

`SDL_double_x :: math.sdl\case\double\x` gives that declaration a name. The references `sqrt` and `atan` point to two distinct method bodies under the same parent. Other methods in the library can share this parent only if their argument names, types, order and result declaration all match.

The filename `math.lm2` gives the package its name. The following excerpt starts with the `sdl` field. References to that field begin with `math.sdl` even inside the file.

```lm2
sdl:
    case:
        double:
            x:
                x :double
                return: double
                sqrt:
                    return: c.SDL_sqrt(x)
                ---
                atan:
                    return: c.SDL_atan(x)
    ---
    SDL_double_x :: math.sdl\case\double\x
    sqrt :@SDL_double_x @(math.sdl\case\double\x\sqrt)
    atan :@SDL_double_x @(math.sdl\case\double\x\atan)
---
sqrt :@math.sdl\SDL_double_x @(math.sdl\case\double\x\sqrt)
atan :@math.sdl\SDL_double_x @(math.sdl\case\double\x\atan)
```

`case` modifies its immediate children only: `double` is a branch structure, while the deeper `x :double` is an ordinary formal. Its parent `x:` remains the shared DATA owner. Published references use single declarations, so their paths have no intermediate type step. `@(full\path)` takes the selected method's address under the new prefix-`@` precedence.

## Calls and library selection

The `import` directive makes the short name `sqrt` available in the current namespace.

```lm2
import: math.*
sqrt(81.0)
```

The imported reference preserves its actual CODE parent and DATA. The library reference `math.sdl\sqrt(81.0)` and the full body path `math.sdl\case\double\x\sqrt(81.0)` also select that method. Cephes remains available as `math.cephes\sqrt(81.0)`.

The common `math.sqrt` and `math.atan` references currently select SDL. [bindings/defaults.lmx](bindings/defaults.lmx) records conflicting-name choices as pairs of public and library paths. Changing a choice preserves all library-specific paths. A public callable that conflicts with a subpackage or library node receives the `_call` suffix.

## Arguments and binding

In `sqrt(81.0)` the value 81 fills this call’s own formal `x`. A call to `atan` has its own `x` under the same header. Explicit supply and lexical autofill both preserve this separation. The actual adapter bodies have full paths `math.sdl\case\double\x\sqrt` and `math.sdl\case\float\x\sqrtf`. The teaching example with identically named methods uses the computed step `\(choose(T))` to select the first matching branch inside `case` before selecting its method.

A receiver uses `context` to allow a value from another caller namespace. Marking a field `required` means the argument must be explicitly supplied on that call, even when the field already has a value. See [argument binding](../spec/LMX_semantics.en.md#required-receiver).

## Native types and C calls

Inside `sqrt`, the expression `c.SDL_sqrt(x)` calls the library function. The [type registry](types/README.en.md#type-registry) maps shared LMX types to C. Library-specific types are declared alongside their adapters.

A pointer gives the library the address of existing data. In the [stream example](bindings/help/archives_nanopb.md#example), the caller reserves space for the encoded bytes. The function returns a status and writes the encoded number to the buffer. Keep that buffer available until writing is complete.

Each library reference opens with a worked example and continues with individual function entries. Names beginning with `input_` in a call shape stand for values in the argument table. Consult the function description and source for ownership, storage lifetime and error handling.

### One method per option

One libcurl function, `curl_easy_getinfo`, answers several questions. Its second argument determines the answer type. To query the server response code, pass the address of a `long` as the third argument. Elapsed time requires the address of a `double`.

LMX provides a separate method for each question. The [HTTP example](bindings/help/base_curl.md#worked-capi_cf6f10ba3fefb776) passes a handle and the address of `response`. The body of [`net.curl\curl_easy_getinfo_response_code`](bindings/typed/net.lm2#L525) inserts `CURLINFO_RESPONSE_CODE` between them, fixing the output type before the call.

These methods in `bindings/typed/` share the [LMX type registry](types/README.en.md#type-registry). For instance, `@long` is the address of a long integer. Look up library-specific types such as `CURLcode` at the beginning of the library’s adapter file.

## Selecting a library

Some functions need additional build settings. For example, generate the declarations for `ZSTD_CCtxParams_init_advanced` from the project root.

```sh
python3 docs/core_catalog/tools/native_bindings.py --catalog-root docs/core_catalog --entry capi_69505a85fb6391d9 --output-dir build/native-profile
```

Add `build/native-profile` to the header search path. Configure the Zstandard headers and library for the selected functions.

## Help and regeneration

After changing adapters, refresh the declarations, help and source links in this order.

```sh
python3 docs/core_catalog/tools/build_adapter_drafts.py --catalog-root docs/core_catalog --bindings-only
python3 docs/core_catalog/tools/build_library_help.py --catalog-root docs/core_catalog --refresh-binding-sources
python3 docs/core_catalog/tools/build_c_catalog.py --catalog-root docs/core_catalog --regenerate-projections
python3 docs/core_catalog/tools/check_adapter_drafts.py --catalog-root docs/core_catalog --report build/grouped-adapters-check.json
python3 docs/core_catalog/tools/build_method_help.py --generate
python3 tools/build_site_index.py --refresh-adapter-help
python3 tests/doc_examples/tools/author/merge_doc_examples.py . --site
```

The C declaration inventory lives in `bindings/source/`. Method paths and line numbers are in `bindings/index.json.gz`. Use `--refresh-adapter-links` to update source links alone. The [help format](help/FORMAT.md) explains how examples, inputs and checks fit together.

The `--bindings-only` mode checks retained identities, original signatures and parameter mappings before rebuilding the LMX representation. It reuses the recorded explanations and C implementation index; it does not recheck source headers or ABI. Its report states `RETAINED_SOURCE_FACTS_NOT_RESCANNED`. A fresh C-source check requires the pinned `third_party/lmx_c99_compact` tree; its absence does not prove those sources unchanged.
