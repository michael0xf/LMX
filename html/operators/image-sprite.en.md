# Sprites

Sprites — the cute_aseprite and cute_spritebatch libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\sprite`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_aseprite | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L76700) | Load Aseprite animation documents into an owned ase_t containing frames, layers and pixel data. |
| cute_spritebatch | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L76752) | Texture atlas bookkeeping and sprite batching through host-supplied texture and submission callbacks. |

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

- [`image\sprite\spritebatch_register_premade_atlas`](../../docs/core_catalog/bindings/image.lm2#L76863)

  Registers a premade atlas into the sprite batcher. This function is provided here mostly for convenience. Sometimes you may already have a pre-created atlas and want a simple way to draw all sprites through spritebatch.

  **Call shape [`spritebatch_register_premade_atlas`](../../docs/core_catalog/bindings/image.lm2#L76863):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_register_premade_atlas(input_sb input_texture_id input_w input_h input_sprite_count input_sprites)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_spritebatch.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-990)

  Source: [cute_spritebatch.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L292) · [cute_spritebatch.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_d9a2f8c667816cf8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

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

- [`image\sprite\cute_aseprite_free`](../../docs/core_catalog/bindings/image.lm2#L76743)

  **Call shape [`cute_aseprite_free`](../../docs/core_catalog/bindings/image.lm2#L76743):**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_free(input_aseprite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_aseprite.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-1294)

  Source: [cute_aseprite.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md#method-capi_eb71cc28916198ee).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_aseprite](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\cute_aseprite_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L76720)

  **Call shape [`cute_aseprite_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L76720):**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_load_from_file(input_path input_mem_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_aseprite.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-866)

  Source: [cute_aseprite.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md#method-capi_b2567857a78fadec).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_aseprite](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\cute_aseprite_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L76734)

  **Call shape [`cute_aseprite_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L76734):**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_load_from_memory(input_memory input_size input_mem_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_aseprite.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-938)

  Source: [cute_aseprite.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md#method-capi_99b452c5565428c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_aseprite](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_clear`](../../docs/core_catalog/bindings/image.lm2#L76952)

  Clears buffers from `spritebatch_flush` in case you need to bail on rendering for any reason, such as working with deferred contexts.

  **Call shape [`spritebatch_clear`](../../docs/core_catalog/bindings/image.lm2#L76952):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_clear(input_sb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_spritebatch.h:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1416)

  Source: [cute_spritebatch.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L266) · [cute_spritebatch.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_4ed153e8708e1d06).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_defrag`](../../docs/core_catalog/bindings/image.lm2#L76933)

  All textures created so far by `spritebatch_flush` will be considered as candidates for creating new internal texture atlases. Internal texture atlases compress images together inside of one texture to dramatically reduce draw calls. When an atlas is created, the most recently used `image_id` instances are prioritized, to ensure atlases are filled with images all drawn at the same time. As some textures cease to draw on screen, they "decay" over time. Once enough images in an atlas decay, the atlas is removed, and any "live" images in the atlas are used to create new atlases. Can be called every 1/N times `spritebatch_flush` is called.

  **Call shape [`spritebatch_defrag`](../../docs/core_catalog/bindings/image.lm2#L76933):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_defrag(input_sb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_spritebatch.h:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1865)

  Source: [cute_spritebatch.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L270) · [cute_spritebatch.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_fecf3aa8bb805184).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_fetch`](../../docs/core_catalog/bindings/image.lm2#L76823)

  If a match for `image_id` is found, the texture id and uv coordinates are looked up and returned as a sprite instance. This is sometimes useful to render sprites through an external mechanism, such as Dear ImGui. The return result will be valid until the next call to `spritebatch_defrag`.

  **Call shape [`spritebatch_fetch`](../../docs/core_catalog/bindings/image.lm2#L76823):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_fetch(input_sb input_image_id input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_spritebatch.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1022)

  Source: [cute_spritebatch.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L251) · [cute_spritebatch.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_2192b2a42c554c8c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_flush`](../../docs/core_catalog/bindings/image.lm2#L76942)

  Sorts the internal sprites and flushes the buffer built by `spritebatch_push`. Will call the `submit_batch_fn` function for each batch of sprites and return them as an array. Any `image_id` within the `spritebatch_push` buffer that do not yet have a texture handle will request pixels from the image via `get_pixels_fn` and request a texture handle via `generate_texture_handle_fn`. Returns the number of batches created and submitted.

  **Call shape [`spritebatch_flush`](../../docs/core_catalog/bindings/image.lm2#L76942):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_flush(input_sb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_spritebatch.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1321)

  Source: [cute_spritebatch.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L259) · [cute_spritebatch.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_edf027e54d5ea7ce).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_init`](../../docs/core_catalog/bindings/image.lm2#L76877)

  **Call shape [`spritebatch_init`](../../docs/core_catalog/bindings/image.lm2#L76877):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_init(input_sb input_config input_udata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_spritebatch.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-804)

  Source: [cute_spritebatch.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_a71dca423fcf2f97).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_invalidate`](../../docs/core_catalog/bindings/image.lm2#L76804)

  Useful for re-uploading pixels to the GPU. Invalidates the internal cache for a specific sprite. If this sprite resides in a texture atlas the entire atlas is recompiled. If the sprite resides in the lonely buffer only the individual texture gets recreated. You may want to beef up `lonely_buffer_count_till_flush` in the config `spritebatch_config_t` if you want to invalidate sprites often -- this can help prevent constantly invalidating internal atlases and recompiling them, and instead get your dynamic textures into the lonely buffer.

  **Call shape [`spritebatch_invalidate`](../../docs/core_catalog/bindings/image.lm2#L76804):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_invalidate(input_sb input_image_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_spritebatch.h:1837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1837)

  Source: [cute_spritebatch.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L242) · [cute_spritebatch.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_65f09563ddaca1b9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_prefetch`](../../docs/core_catalog/bindings/image.lm2#L76841)

  Ensures the image associated with your unique `image_id` is loaded up into spritebatch. This function pretends to draw a sprite referencing `image_id` but doesn't actually do any drawing at all. Use this function as an optimization to pre-load images you know will be drawn very soon, e.g. prefetch all ten images within a single animation just as it starts playing.

  **Call shape [`spritebatch_prefetch`](../../docs/core_catalog/bindings/image.lm2#L76841):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_prefetch(input_sb input_image_id input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_spritebatch.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1013)

  Source: [cute_spritebatch.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L235) · [cute_spritebatch.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_30fa220f414eded9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_push`](../../docs/core_catalog/bindings/image.lm2#L76910)

  Pushes a sprite onto an internal buffer. Does no other logic.

  **Call shape [`spritebatch_push`](../../docs/core_catalog/bindings/image.lm2#L76910):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_push(input_sb input_sprite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_spritebatch.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-983)

  Source: [cute_spritebatch.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L232) · [cute_spritebatch.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_91dda54fc45d72ef).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_reset_function_ptrs`](../../docs/core_catalog/bindings/image.lm2#L76898)

  Sets all function pointers originally defined in the `config` struct when calling `spritebatch_init`. Useful if DLL's are reloaded, or swapped, etc.

  **Call shape [`spritebatch_reset_function_ptrs`](../../docs/core_catalog/bindings/image.lm2#L76898):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_reset_function_ptrs(input_sb input_batch_callback input_get_pixels_callback input_generate_texture_callback input_delete_texture_callback input_sprites_sorter_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_spritebatch.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-909)

  Source: [cute_spritebatch.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L345) · [cute_spritebatch.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_a4cd6d1af5ae1d8f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_set_default_config`](../../docs/core_catalog/bindings/image.lm2#L76920)

  Initializes a set of good default paramaters. The users must still set the four callbacks inside of `config`.

  **Call shape [`spritebatch_set_default_config`](../../docs/core_catalog/bindings/image.lm2#L76920):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_set_default_config(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_spritebatch.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-918)

  Source: [cute_spritebatch.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L349) · [cute_spritebatch.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_ae053d8d071335f5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_term`](../../docs/core_catalog/bindings/image.lm2#L76957)

  **Call shape [`spritebatch_term`](../../docs/core_catalog/bindings/image.lm2#L76957):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_term(input_sb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_spritebatch.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-878)

  Source: [cute_spritebatch.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_5465e17ef7c86d30).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_tick`](../../docs/core_catalog/bindings/image.lm2#L76963)

  Increments internal timestamps on all textures, for use in `spritebatch_defrag`.

  **Call shape [`spritebatch_tick`](../../docs/core_catalog/bindings/image.lm2#L76963):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_tick(input_sb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_spritebatch.h:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1300)

  Source: [cute_spritebatch.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L256) · [cute_spritebatch.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_14dc1957bc8d46f2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

<a id="example-capi_b2567857a78fadec"></a>
### Call template: `image\sprite\cute_aseprite_load_from_file`

Verify that a guaranteed absent input file returns a native null document.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_char_ptr: path
        @: mem_ctx
        return: @image\sprite\cute_aseprite\ase_t
        run:
            return: image\sprite\cute_aseprite_load_from_file(path mem_ctx)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `path` | A zero-terminated path absent from an isolated fixture directory, for example fixture/absent.aseprite. |
| `mem_ctx` | `0` — Native null allocation context using the default allocator. |

Conditions of this example:

- Use a fixture directory where the named file is known not to exist; do not feed malformed memory to this loader because its parser contains assertions.

The check expects the native result: `NULL`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2#L52) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2#L66)

Test execution status: `NOT_RUN`.

<a id="example-capi_edf027e54d5ea7ce"></a>
### Call template: `image\sprite\spritebatch_flush`

Flush an initialized batch with no submitted sprites and verify that it emits zero batches.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @image\sprite\cute_spritebatch\spritebatch_t: sb
        return: int
        run:
            return: image\sprite\spritebatch_flush(sb)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `sb` | A successfully initialized spritebatch_t with zero pending input sprites, zero queued output sprites and no previously retained textures. |

Conditions of this example:

- Use spritebatch_init with a valid configuration and live synchronous callback registrations; no callback should run for this empty fixture. Terminate the batch after the test.

The check expects the native result: `0`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Read the actual number of batch_callback invocations during this operation. | `0` |

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2#L52) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2#L71)

Test execution status: `NOT_RUN`.
