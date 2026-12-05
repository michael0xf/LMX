# Sprites

[All operator groups](../operators.en.md)

Group: `image\sprite`.

## Libraries

- [cute_aseprite](#library-bundles-extra-cute-aseprite)
- [cute_spritebatch](#library-bundles-extra-cute-spritebatch)

<a id="library-bundles-extra-cute-aseprite"></a>
## cute_aseprite

Load Aseprite animation documents into an owned ase_t containing frames, layers and pixel data. Release successfully loaded documents with cute_aseprite_free.

[Library help](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_cute_aseprite.lmx)

### Example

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

Expected value used by the example check: `1`.

[Example, result check and source references](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\sprite\cute_aseprite_free`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L109) | `void cute_aseprite_free ( ase_t * aseprite )` |
| [`image\sprite\cute_aseprite_load_from_file`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L107) | `ase_t * cute_aseprite_load_from_file ( const char * path , void * mem_ctx )` |
| [`image\sprite\cute_aseprite_load_from_memory`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L108) | `ase_t * cute_aseprite_load_from_memory ( const void * memory , int size , void * mem_ctx )` |

<a id="library-bundles-extra-cute-spritebatch"></a>
## cute_spritebatch

Texture atlas bookkeeping and sprite batching through host-supplied texture and submission callbacks. The host owns GPU resources represented by its callback handles.

[Library help](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_cute_spritebatch.lmx)

### Example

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
| `sb` | A successfully initialized spritebatch\_t with zero pending input sprites, zero queued output sprites and no previously retained textures. |

Conditions of this example:

- Use spritebatch\_init with a valid configuration and live synchronous callback registrations; no callback should run for this empty fixture. Terminate the batch after the test.

The example check expects: `0`.

[Example, result check and source references](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\sprite\spritebatch_clear`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L268) | `void spritebatch_clear ( spritebatch_t * sb )` |
| [`image\sprite\spritebatch_defrag`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L277) | `int spritebatch_defrag ( spritebatch_t * sb )` |
| [`image\sprite\spritebatch_fetch`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L254) | `spritebatch_sprite_t spritebatch_fetch ( spritebatch_t * sb , SPRITEBATCH_U64 image_id , int w , int h )` |
| [`image\sprite\spritebatch_flush`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L264) | `int spritebatch_flush ( spritebatch_t * sb )` |
| [`image\sprite\spritebatch_init`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L279) | `int spritebatch_init ( spritebatch_t * sb , spritebatch_config_t * config , void * udata )` |
| [`image\sprite\spritebatch_invalidate`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L249) | `void spritebatch_invalidate ( spritebatch_t * sb , SPRITEBATCH_U64 image_id )` |
| [`image\sprite\spritebatch_prefetch`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L240) | `void spritebatch_prefetch ( spritebatch_t * sb , SPRITEBATCH_U64 image_id , int w , int h )` |
| [`image\sprite\spritebatch_push`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L233) | `void spritebatch_push ( spritebatch_t * sb , spritebatch_sprite_t sprite )` |
| [`image\sprite\spritebatch_register_premade_atlas`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L301) | `void spritebatch_register_premade_atlas ( spritebatch_t * sb , SPRITEBATCH_U64 texture_id , int w , int h , int sprite_count , spritebatch_premade_sprite_t * sprites )` |
| [`image\sprite\spritebatch_reset_function_ptrs`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L347) | `void spritebatch_reset_function_ptrs ( spritebatch_t * sb , submit_batch_fn * batch_callback , get_pixels_fn * get_pixels_callback , generate_texture_handle_fn * generate_texture_callback , destroy_texture_handle_fn * delete_texture_callback , sprites_sorter_fn * sprites_sorter_callback )` |
| [`image\sprite\spritebatch_set_default_config`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L351) | `void spritebatch_set_default_config ( spritebatch_config_t * config )` |
| [`image\sprite\spritebatch_term`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L280) | `void spritebatch_term ( spritebatch_t * sb )` |
| [`image\sprite\spritebatch_tick`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L257) | `void spritebatch_tick ( spritebatch_t * sb )` |

[All operator groups](../operators.en.md)
