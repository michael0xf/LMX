# Sprites

Sprites — the cute_aseprite and cute_spritebatch libraries.

[All operator groups](../operators.en.md)

Group: `image\sprite`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| cute_aseprite | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_cute_aseprite.lmx) |
| cute_spritebatch | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx) |

## Contents

- [Rectangle packing](#purpose-packing)
- [Sprites and animation](#purpose-sprites)

<a id="purpose-packing"></a>
## Rectangle packing

- [`image\sprite\spritebatch_register_premade_atlas`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L110)

<a id="purpose-sprites"></a>
## Sprites and animation

- [`image\sprite\cute_aseprite_free`](../../docs/core_catalog/catalog/bundles_extra_cute_aseprite.lmx#L51)
- [`image\sprite\cute_aseprite_load_from_file`](../../docs/core_catalog/catalog/bundles_extra_cute_aseprite.lmx#L52)
- [`image\sprite\cute_aseprite_load_from_memory`](../../docs/core_catalog/catalog/bundles_extra_cute_aseprite.lmx#L53)
- [`image\sprite\spritebatch_clear`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L63)
- [`image\sprite\spritebatch_defrag`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L64)
- [`image\sprite\spritebatch_fetch`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L65)
- [`image\sprite\spritebatch_flush`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L66)
- [`image\sprite\spritebatch_init`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L67)
- [`image\sprite\spritebatch_invalidate`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L92)
- [`image\sprite\spritebatch_prefetch`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L108)
- [`image\sprite\spritebatch_push`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L109)
- [`image\sprite\spritebatch_reset_function_ptrs`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L111)
- [`image\sprite\spritebatch_set_default_config`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L112)
- [`image\sprite\spritebatch_term`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L114)
- [`image\sprite\spritebatch_tick`](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx#L115)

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

[Example and result check](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx)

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

[Example and result check](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx)

[All operator groups](../operators.en.md)
