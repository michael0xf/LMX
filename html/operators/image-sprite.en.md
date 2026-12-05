# Sprites

Sprites — the cute_aseprite and cute_spritebatch libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `sb` | Sprite-batch builder state. |
| `texture_id`, `w`, `h` | Existing atlas texture ID and dimensions. |
| `sprites`, `sprite_count` | Atlas sprite descriptions and their count. |

- [`image\sprite\spritebatch_register_premade_atlas`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L232)

<a id="purpose-sprites"></a>
## Sprites and animation

Sprites are queued, then flush submits the assembled batches for drawing. Aseprite data describes source-animation frames and layers; their lifetime follows the loaded document.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `sb`, `config` | Batch builder and its configuration. |
| `sprite`, `image_id`, `w`, `h` | Sprite to queue, its image identifier and dimensions. |
| `generate_texture_callback`, `delete_texture_callback`, `get_pixels_callback`, `batch_callback`, `sprites_sorter_callback`, `udata` | Callbacks for texture creation/release, pixel access, batch output and sorting; udata carries application data. |
| `aseprite`, `memory`, `size`, `path`, `mem_ctx` | Aseprite document, memory/file source and allocation context. |

- [`image\sprite\cute_aseprite_free`](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.lm3#L36)
- [`image\sprite\cute_aseprite_load_from_file`](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.lm3#L48)
- [`image\sprite\cute_aseprite_load_from_memory`](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.lm3#L61)
- [`image\sprite\spritebatch_clear`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L126)
- [`image\sprite\spritebatch_defrag`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L138)
- [`image\sprite\spritebatch_fetch`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L150)
- [`image\sprite\spritebatch_flush`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L165)
- [`image\sprite\spritebatch_init`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L177)
- [`image\sprite\spritebatch_invalidate`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L191)
- [`image\sprite\spritebatch_prefetch`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L204)
- [`image\sprite\spritebatch_push`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L219)
- [`image\sprite\spritebatch_reset_function_ptrs`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L249)
- [`image\sprite\spritebatch_set_default_config`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L266)
- [`image\sprite\spritebatch_term`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L278)
- [`image\sprite\spritebatch_tick`](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3#L290)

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
