# Sprites

Sprites — the cute_aseprite and cute_spritebatch libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\sprite`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_aseprite | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L75358) | Load Aseprite animation documents into an owned ase_t containing frames, layers and pixel data. |
| cute_spritebatch | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L75412) | Texture atlas bookkeeping and sprite batching through host-supplied texture and submission callbacks. |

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

- [`image\sprite\spritebatch_register_premade_atlas`](../../docs/core_catalog/bindings/image.lm2#L75535)

  Registers a premade atlas into the sprite batcher. This function is provided here mostly for convenience. Sometimes you may already have a pre-created atlas and want a simple way to draw all sprites through spritebatch.

  **Call shape [`spritebatch_register_premade_atlas`](../../docs/core_catalog/bindings/image.lm2#L75535):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_register_premade_atlas(input_sb input_texture_id input_w input_h input_sprite_count input_sprites)
  ```

  <a id="worked-capi_d9a2f8c667816cf8"></a>
  **LMX example · `spritebatch_register_premade_atlas`**

  Count calls to `spritebatch_register_premade_atlas` while processing the next item.

  ```lm2
  if: hasItem
      image\sprite\cute_spritebatch\spritebatch_register_premade_atlas(sb texture_id w h sprite_count sprites)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  In terms of performance, premade atlases provide another way to tune the performance of batching.
  If you know ahead of time it's better to inject a premade atlas into the spritebatch, instead of
  using `spritebatch_push`, this can be a good option. For example, this makes sense for text
  rendering systems that create their own font texture atlas. Understanding the performance impact
  can become a lot simpler than flooding `spritebatch_push` with a lot of unique glyphs used briefly.

  </details>

  **Implementation in header:** [cute_spritebatch.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-990) · [LMX adapter: image.lm2:75518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75518)

  Source: [cute_spritebatch.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-292) · [LMX adapter: image.lm2:75518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75518) · [cute_spritebatch.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-301) · [LMX adapter: image.lm2:75518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75518)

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

- [`image\sprite\cute_aseprite_free`](../../docs/core_catalog/bindings/image.lm2#L75403)

  **Call shape [`cute_aseprite_free`](../../docs/core_catalog/bindings/image.lm2#L75403):**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_free(input_aseprite)
  ```

  **Implementation in header:** [cute_aseprite.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-1294) · [LMX adapter: image.lm2:75399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75399)

  Source: [cute_aseprite.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-109) · [LMX adapter: image.lm2:75399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75399)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md#method-capi_eb71cc28916198ee).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_aseprite](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\cute_aseprite_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L75380)

  **Call shape [`cute_aseprite_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L75380):**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_load_from_file(input_path input_mem_ctx)
  ```

  **Implementation in header:** [cute_aseprite.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-866) · [LMX adapter: image.lm2:75373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75373)

  Source: [cute_aseprite.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-107) · [LMX adapter: image.lm2:75373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75373)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md#method-capi_b2567857a78fadec).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_aseprite](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\cute_aseprite_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75394)

  **Call shape [`cute_aseprite_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75394):**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_load_from_memory(input_memory input_size input_mem_ctx)
  ```

  **Implementation in header:** [cute_aseprite.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-938) · [LMX adapter: image.lm2:75385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75385)

  Source: [cute_aseprite.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-108) · [LMX adapter: image.lm2:75385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75385)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md#method-capi_99b452c5565428c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_aseprite](https://github.com/RandyGaul/cute_headers)

  <a id="scenario-more_systems_aseprite_pixel"></a>
  **Read an Aseprite layer and pixel**

  Give the loader a small Aseprite file with one frame and one layer. The frame lasts 100 ms and contains a single RGBA pixel.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsAsepritePixel:
      return: int
      run:
          @image\sprite\cute_aseprite\ase_t: sprite := image\sprite\cute_aseprite\cute_aseprite_load_from_memory(@SystemsFixtures\aseprite[0] length(SystemsFixtures\aseprite) 0)
          Standard\assert(sprite != 0 && sprite\w = 1 && sprite\h = 1)
          Standard\assert(sprite\frame_count = 1 && sprite\layer_count = 1)
          Standard\assert(sprite\frames[0]\duration_milliseconds = 100)
          Standard\assert(sprite\frames[0]\pixels[0]\r = 23 && sprite\frames[0]\pixels[0]\g = 67)
          Standard\assert(sprite\frames[0]\pixels[0]\b = 101 && sprite\frames[0]\pixels[0]\a = 255)
          image\sprite\cute_aseprite\cute_aseprite_free(sprite)
          Standard\puts("Aseprite: 1 frame, 100 ms, RGBA (23,67,101,255)")
          return: 0
  ```

  The dimensions are 1 × 1 and the colour is (23, 67, 101, 255). Releasing the object also releases its frames and layers.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_aseprite_pixel.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_aseprite_pixel.lm3&lang=en&ref=main#line-1)

- [`image\sprite\spritebatch_clear`](../../docs/core_catalog/bindings/image.lm2#L75634)

  Clears buffers from `spritebatch_flush` in case you need to bail on rendering for any reason, such as working with deferred contexts.

  **Call shape [`spritebatch_clear`](../../docs/core_catalog/bindings/image.lm2#L75634):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_clear(input_sb)
  ```

  **Implementation in header:** [cute_spritebatch.h:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1416) · [LMX adapter: image.lm2:75627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75627)

  Source: [cute_spritebatch.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-266) · [LMX adapter: image.lm2:75627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75627) · [cute_spritebatch.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-268) · [LMX adapter: image.lm2:75627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75627)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_4ed153e8708e1d06).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_defrag`](../../docs/core_catalog/bindings/image.lm2#L75613)

  All textures created so far by `spritebatch_flush` will be considered as candidates for creating new internal texture atlases.

  **Call shape [`spritebatch_defrag`](../../docs/core_catalog/bindings/image.lm2#L75613):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_defrag(input_sb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  All textures created so far by `spritebatch_flush` will be considered as candidates for creating new internal texture atlases. Internal texture atlases compress images together inside of one texture to dramatically reduce draw calls. When an atlas is created, the most recently used `image_id` instances are prioritized, to ensure atlases are filled with images all drawn at the same time. As some textures cease to draw on screen, they "decay" over time. Once enough images in an atlas decay, the atlas is removed, and any "live" images in the atlas are used to create new atlases. Can be called every 1/N times `spritebatch_flush` is called.

  </details>

  **Implementation in header:** [cute_spritebatch.h:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1865) · [LMX adapter: image.lm2:75604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75604)

  Source: [cute_spritebatch.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-270) · [LMX adapter: image.lm2:75604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75604) · [cute_spritebatch.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-277) · [LMX adapter: image.lm2:75604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75604)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_fecf3aa8bb805184).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_fetch`](../../docs/core_catalog/bindings/image.lm2#L75494)

  If a match for `image_id` is found, the texture id and uv coordinates are looked up and returned as a sprite instance. This is sometimes useful to render sprites through an external mechanism, such as Dear ImGui. The return result will be valid until the next call to `spritebatch_defrag`.

  **Call shape [`spritebatch_fetch`](../../docs/core_catalog/bindings/image.lm2#L75494):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_fetch(input_sb input_image_id input_w input_h)
  ```

  **Implementation in header:** [cute_spritebatch.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1022) · [LMX adapter: image.lm2:75479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75479)

  Source: [cute_spritebatch.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-251) · [LMX adapter: image.lm2:75479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75479) · [cute_spritebatch.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-254) · [LMX adapter: image.lm2:75479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75479)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_2192b2a42c554c8c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_flush`](../../docs/core_catalog/bindings/image.lm2#L75623)

  Sorts the internal sprites and flushes the buffer built by `spritebatch_push`. Will call the `submit_batch_fn` function for each batch of sprites and return them as an array. Any `image_id` within the `spritebatch_push` buffer that do not yet have a texture handle will request pixels from the image via `get_pixels_fn` and request a texture handle via `generate_texture_handle_fn`. Returns the number of batches created and submitted.

  **Call shape [`spritebatch_flush`](../../docs/core_catalog/bindings/image.lm2#L75623):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_flush(input_sb)
  ```

  **Implementation in header:** [cute_spritebatch.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1321) · [LMX adapter: image.lm2:75604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75604)

  Source: [cute_spritebatch.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-259) · [LMX adapter: image.lm2:75604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75604) · [cute_spritebatch.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-264) · [LMX adapter: image.lm2:75604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75604)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_edf027e54d5ea7ce).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_init`](../../docs/core_catalog/bindings/image.lm2#L75551)

  **Call shape [`spritebatch_init`](../../docs/core_catalog/bindings/image.lm2#L75551):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_init(input_sb input_config input_udata)
  ```

  **Implementation in header:** [cute_spritebatch.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-804) · [LMX adapter: image.lm2:75540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75540)

  Source: [cute_spritebatch.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-279) · [LMX adapter: image.lm2:75540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75540)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_a71dca423fcf2f97).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_invalidate`](../../docs/core_catalog/bindings/image.lm2#L75474)

  Useful for re-uploading pixels to the GPU. Invalidates the internal cache for a specific sprite. If this sprite resides in a texture atlas the entire atlas is recompiled. If the sprite resides in the lonely buffer only the individual texture gets recreated. You may want to beef up `lonely_buffer_count_till_flush` in the config `spritebatch_config_t` if you want to invalidate sprites often -- this can help prevent constantly invalidating internal atlases and recompiling them, and instead get your dynamic textures into the lonely buffer.

  **Call shape [`spritebatch_invalidate`](../../docs/core_catalog/bindings/image.lm2#L75474):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_invalidate(input_sb input_image_id)
  ```

  **Implementation in header:** [cute_spritebatch.h:1837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1837) · [LMX adapter: image.lm2:75463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75463)

  Source: [cute_spritebatch.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-242) · [LMX adapter: image.lm2:75463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75463) · [cute_spritebatch.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-249) · [LMX adapter: image.lm2:75463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75463)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_65f09563ddaca1b9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_prefetch`](../../docs/core_catalog/bindings/image.lm2#L75513)

  Ensures the image associated with your unique `image_id` is loaded up into spritebatch. This function pretends to draw a sprite referencing `image_id` but doesn't actually do any drawing at all. Use this function as an optimization to pre-load images you know will be drawn very soon, e.g. prefetch all ten images within a single animation just as it starts playing.

  **Call shape [`spritebatch_prefetch`](../../docs/core_catalog/bindings/image.lm2#L75513):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_prefetch(input_sb input_image_id input_w input_h)
  ```

  **Implementation in header:** [cute_spritebatch.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1013) · [LMX adapter: image.lm2:75498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75498)

  Source: [cute_spritebatch.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-235) · [LMX adapter: image.lm2:75498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75498) · [cute_spritebatch.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-240) · [LMX adapter: image.lm2:75498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75498)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_30fa220f414eded9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_push`](../../docs/core_catalog/bindings/image.lm2#L75588)

  Pushes a sprite onto an internal buffer. Does no other logic.

  **Call shape [`spritebatch_push`](../../docs/core_catalog/bindings/image.lm2#L75588):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_push(input_sb input_sprite)
  ```

  **Implementation in header:** [cute_spritebatch.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-983) · [LMX adapter: image.lm2:75579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75579)

  Source: [cute_spritebatch.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-232) · [LMX adapter: image.lm2:75579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75579) · [cute_spritebatch.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-233) · [LMX adapter: image.lm2:75579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75579)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_91dda54fc45d72ef).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_reset_function_ptrs`](../../docs/core_catalog/bindings/image.lm2#L75574)

  Sets all function pointers originally defined in the `config` struct when calling `spritebatch_init`. Useful if DLL's are reloaded, or swapped, etc.

  **Call shape [`spritebatch_reset_function_ptrs`](../../docs/core_catalog/bindings/image.lm2#L75574):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_reset_function_ptrs(input_sb input_batch_callback input_get_pixels_callback input_generate_texture_callback input_delete_texture_callback input_sprites_sorter_callback)
  ```

  **Implementation in header:** [cute_spritebatch.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-909) · [LMX adapter: image.lm2:75556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75556)

  Source: [cute_spritebatch.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-345) · [LMX adapter: image.lm2:75556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75556) · [cute_spritebatch.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-347) · [LMX adapter: image.lm2:75556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75556)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_a4cd6d1af5ae1d8f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_set_default_config`](../../docs/core_catalog/bindings/image.lm2#L75599)

  Initializes a set of good default paramaters. The users must still set the four callbacks inside of `config`.

  **Call shape [`spritebatch_set_default_config`](../../docs/core_catalog/bindings/image.lm2#L75599):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_set_default_config(input_config)
  ```

  **Implementation in header:** [cute_spritebatch.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-918) · [LMX adapter: image.lm2:75593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75593)

  Source: [cute_spritebatch.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-349) · [LMX adapter: image.lm2:75593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75593) · [cute_spritebatch.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-351) · [LMX adapter: image.lm2:75593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75593)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_ae053d8d071335f5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

  <a id="scenario-more_systems_spritebatch_reuse"></a>
  **Batch three sprites sharing one texture**

  Queue three instances of a 2 × 2 image. Callbacks supply pixels and count texture creation, submission and deletion without a graphics device.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/bundles_extra_cute_spritebatch.lm2"

  MoreSystemsSpritebatchReuse:
      return: int
      run:
          image\sprite\cute_spritebatch\spritebatch_config_t: config
          image\sprite\cute_spritebatch\spritebatch_t: batch
          image\sprite\cute_spritebatch\spritebatch_sprite_t: sprite
          SpritebatchNative\Counters: state
          Standard\memset(@sprite 0 sizeof(sprite))
          Standard\memset(@state 0 sizeof(state))
          image\sprite\cute_spritebatch\spritebatch_set_default_config(@config)
          SpritebatchNative\configureCallbacks(@config)
          Standard\assert(image\sprite\cute_spritebatch\spritebatch_init(@batch @config @state) = 0)
          sprite\image_id := 7
          sprite\w := 2
          sprite\h := 2
          int: i := 0
          while: i < 3
              image\sprite\cute_spritebatch\spritebatch_push(@batch sprite)
              i += 1
          image\sprite\cute_spritebatch\spritebatch_flush(@batch)
          Standard\assert(state\submitted = 3 && state\created = 1)
          image\sprite\cute_spritebatch\spritebatch_term(@batch)
          Standard\assert(state\freed = 1)
          Standard\puts("sprites submitted = 3; textures created/freed = 1/1")
          return: 0
  ```

  All three sprites are submitted but only one texture is created. Terminating the batch releases that single resource.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spritebatch_reuse.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spritebatch_reuse.lm3&lang=en&ref=main#line-1)

- [`image\sprite\spritebatch_term`](../../docs/core_catalog/bindings/image.lm2#L75640)

  **Call shape [`spritebatch_term`](../../docs/core_catalog/bindings/image.lm2#L75640):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_term(input_sb)
  ```

  **Implementation in header:** [cute_spritebatch.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-878) · [LMX adapter: image.lm2:75627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75627)

  Source: [cute_spritebatch.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-280) · [LMX adapter: image.lm2:75627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75627)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_5465e17ef7c86d30).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_tick`](../../docs/core_catalog/bindings/image.lm2#L75647)

  Increments internal timestamps on all textures, for use in `spritebatch_defrag`.

  **Call shape [`spritebatch_tick`](../../docs/core_catalog/bindings/image.lm2#L75647):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_tick(input_sb)
  ```

  <a id="worked-capi_14dc1957bc8d46f2"></a>
  **LMX example · `spritebatch_tick`**

  Count calls to `spritebatch_tick` while processing the next item.

  ```lm2
  if: hasItem
      image\sprite\cute_spritebatch\spritebatch_tick(sb)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [cute_spritebatch.h:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1300) · [LMX adapter: image.lm2:75627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75627)

  Source: [cute_spritebatch.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-256) · [LMX adapter: image.lm2:75627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75627) · [cute_spritebatch.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-257) · [LMX adapter: image.lm2:75627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75627)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_14dc1957bc8d46f2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

<a id="example-capi_b2567857a78fadec"></a>
### LMX example · `cute_aseprite_load_from_file`

Open a missing file named `absent.aseprite`. Pass a C string for the path and a null context for the default allocator.

```lm2
OpenMissingSprite:
    const: @char: filename
    @: allocator
    return: @image\sprite\cute_aseprite\ase_t
    run:
        return: image\sprite\cute_aseprite\cute_aseprite_load_from_file(filename allocator)
```

The loader returns a null pointer. Check the document before accessing its frames.

[`cute_aseprite_load_from_file`](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md#method-capi_b2567857a78fadec) · [Reference inputs](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2#L59) · [Call check](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2#L74)

**Practical examples**

- [Read an Aseprite layer and pixel](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md#scenario-more_systems_aseprite_pixel)

<a id="example-capi_edf027e54d5ea7ce"></a>
### LMX example · `spritebatch_flush`

A sprite batch has been initialized but no sprites were submitted this frame. Flush the queue.

```lm2
FlushEmptyBatch:
    @image\sprite\cute_spritebatch\spritebatch_t: batch
    return: int
    run:
        return: image\sprite\cute_spritebatch\spritebatch_flush(batch)
```

Zero batches are emitted and the drawing callback is never invoked.

[`spritebatch_flush`](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#method-capi_edf027e54d5ea7ce) · [Reference inputs](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2#L58) · [Call check](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2#L79)

**Practical examples**

- [Batch three sprites sharing one texture](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md#scenario-more_systems_spritebatch_reuse)
