# Shared DATA and library groups for adapters

Lingvamyxa (LMX) adapters live in [bindings](bindings). Each `.lm2` file contains one complete top-level package graph. For example, [math.lm2](bindings/math.lm2) contains `math`, its libraries and subpackages. The extension supplies L2, so individual C calls do not need another `L2:` block.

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

The common `math\sqrt` and `math\atan` references currently select SDL. [default_bindings.lmx](default_bindings.lmx) records conflicting-name choices as pairs of public and library paths. Changing a choice preserves all library-specific paths. A public callable that conflicts with a subpackage or library node receives the `_call` suffix.

## Arguments and binding

Ordinary adapters do not mark every input `required`. An uninitialized source-graph record does not cancel an available lexical value in the active frame. Calls sharing active DATA retain its places under the ordinary rules; a supplied argument updates its corresponding place. A value from another caller namespace uses receiving-side `dynamic` permission.

When no admissible value exists, `uninit:T` does not satisfy consumption of initialized `T`. The separate `required` contract demands an explicitly supplied argument for that particular invocation, including when the frame or initializer data already contain a value. See the [semantics](../spec/LMX_semantics.en.md#required-receiver).

## Complex ABI and regeneration

A typed method with `context` preserves its exact argument-vector construction and delegates to its library's `prepared` group. That group shares `CallRequest → CallResult` DATA. Every native entry retains its own `BridgeLower\open`, `finish`, and `finally`/`release` operations. C ABI, callback, resource and lifetime admission contracts remain in the catalogue and typed plans. Grouping is not a native-execution acceptance result.

From the project root:

```sh
python3 docs/core_catalog/tools/build_adapter_drafts.py --catalog-root docs/core_catalog --bindings-only
python3 docs/core_catalog/tools/build_c_catalog.py --catalog-root docs/core_catalog --regenerate-projections
python3 docs/core_catalog/tools/check_adapter_drafts.py --catalog-root docs/core_catalog --report /tmp/grouped-adapters-check.json
```

The canonical facts remain `catalog/*.lmx` and `adapter_plans/*.lmx`. `--bindings-only` preserves ABI facts and updates body addresses using the shared layout. `bindings/index.json.gz` is a compact derived path/line projection for documentation and checks; the actual bodies and typed references are written in `.lm2` sources.
