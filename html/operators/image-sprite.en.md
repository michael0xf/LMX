# Sprites

Sprites — the cute_aseprite and cute_spritebatch libraries.

[All operator groups](../operators.en.md)

Group: `image\sprite`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_aseprite | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.lm3) | Load Aseprite animation documents into an owned ase_t containing frames, layers and pixel data. |
| cute_spritebatch | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3) | Texture atlas bookkeeping and sprite batching through host-supplied texture and submission callbacks. |

## Contents

- [Rectangle packing](#purpose-packing)
- [Sprites and animation](#purpose-sprites)

<a id="purpose-packing"></a>
## Rectangle packing

An atlas packs several images into one texture. Register a premade atlas when available; each fragment’s coordinates are then used to build sprite batches.

- `image\sprite\spritebatch_register_premade_atlas`

<a id="purpose-sprites"></a>
## Sprites and animation

Sprites are queued, then flush submits the assembled batches for drawing. Aseprite data describes source-animation frames and layers; their lifetime follows the loaded document.

- `image\sprite\cute_aseprite_free`
- `image\sprite\cute_aseprite_load_from_file`
- `image\sprite\cute_aseprite_load_from_memory`
- `image\sprite\spritebatch_clear`
- `image\sprite\spritebatch_defrag`
- `image\sprite\spritebatch_fetch`
- `image\sprite\spritebatch_flush`
- `image\sprite\spritebatch_init`
- `image\sprite\spritebatch_invalidate`
- `image\sprite\spritebatch_prefetch`
- `image\sprite\spritebatch_push`
- `image\sprite\spritebatch_reset_function_ptrs`
- `image\sprite\spritebatch_set_default_config`
- `image\sprite\spritebatch_term`
- `image\sprite\spritebatch_tick`

<a id="example-capi_b2567857a78fadec"></a>
### Example: `image\sprite\cute_aseprite_load_from_file`

Verify that a guaranteed absent input file returns a native null document.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_aseprite\capi_b2567857a78fadec(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `path` | A zero-terminated path absent from an isolated fixture directory, for example fixture/absent.aseprite. |
| `mem_ctx` | `0` — Native null allocation context using the default allocator. |

Conditions of this example:

- Use a fixture directory where the named file is known not to exist; do not feed malformed memory to this loader because its parser contains assertions.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx#L53) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx#L75)

<a id="example-capi_edf027e54d5ea7ce"></a>
### Example: `image\sprite\spritebatch_flush`

Flush an initialized batch with no submitted sprites and verify that it emits zero batches.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_spritebatch\capi_edf027e54d5ea7ce(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `sb` | A successfully initialized spritebatch_t with zero pending input sprites, zero queued output sprites and no previously retained textures. |

Conditions of this example:

- Use spritebatch_init with a valid configuration and live synchronous callback registrations; no callback should run for this empty fixture. Terminate the batch after the test.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx#L49) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx#L71)

[All operator groups](../operators.en.md)
