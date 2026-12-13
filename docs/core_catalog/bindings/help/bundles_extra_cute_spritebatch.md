# bundles_extra:cute_spritebatch — method reference

Pinned source version: `1.08`. License: zlib (selected alternative; public-domain alternative also retained).

<a id="example"></a>
## LMX example · `spritebatch_flush`

A sprite batch has been initialized but no sprites were submitted this frame. Flush the queue.

```lm2
FlushEmptyBatch:
    @image\sprite\cute_spritebatch\spritebatch_t: batch
    return: int
    run:
        return: image\sprite\cute_spritebatch\spritebatch_flush(batch)
```

Zero batches are emitted and the drawing callback is never invoked.

[`spritebatch_flush`](#method-capi_edf027e54d5ea7ce)

## Practical examples

- [Batch three sprites sharing one texture](#scenario-more_systems_spritebatch_reuse)

## Function examples

[`spritebatch_register_premade_atlas`](#worked-capi_d9a2f8c667816cf8) · [`spritebatch_tick`](#worked-capi_14dc1957bc8d46f2)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_4ed153e8708e1d06"></a>
## `spritebatch_clear`

Clears buffers from `spritebatch_flush` in case you need to bail on rendering for any reason, such as working with deferred contexts.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sb` | `@spritebatch_t` | Sprite batcher state retaining queued sprites, image-cache entries and generated texture atlases. † |

```c
void spritebatch_clear ( spritebatch_t * sb )
```

**Native result:** `void`.

**Call shape [`spritebatch_clear`](../image.lm2#L76295):**

```lm2
image\sprite\cute_spritebatch\spritebatch_clear(input_sb)
```

**Implementation in header:** [cute_spritebatch.h:1416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1416) · [LMX adapter: image.lm2:76288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76288)

Source: [cute_spritebatch.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-266) · [LMX adapter: image.lm2:76288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76288) · [cute_spritebatch.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-268) · [LMX adapter: image.lm2:76288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76288)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_fecf3aa8bb805184"></a>
## `spritebatch_defrag`

All textures created so far by `spritebatch_flush` will be considered as candidates for creating new internal texture atlases.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sb` | `@spritebatch_t` | Sprite batcher state retaining queued sprites, image-cache entries and generated texture atlases. † |

**LMX result type:** `int`.

```c
int spritebatch_defrag ( spritebatch_t * sb )
```

**Native result:** `int`.

**Call shape [`spritebatch_defrag`](../image.lm2#L76274):**

```lm2
image\sprite\cute_spritebatch\spritebatch_defrag(input_sb)
```

<details>
<summary>Details from the library documentation</summary>

All textures created so far by `spritebatch_flush` will be considered as candidates for creating new internal texture atlases. Internal texture atlases compress images together inside of one texture to dramatically reduce draw calls. When an atlas is created, the most recently used `image_id` instances are prioritized, to ensure atlases are filled with images all drawn at the same time. As some textures cease to draw on screen, they "decay" over time. Once enough images in an atlas decay, the atlas is removed, and any "live" images in the atlas are used to create new atlases. Can be called every 1/N times `spritebatch_flush` is called.

</details>

**Implementation in header:** [cute_spritebatch.h:1865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1865) · [LMX adapter: image.lm2:76265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76265)

Source: [cute_spritebatch.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-270) · [LMX adapter: image.lm2:76265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76265) · [cute_spritebatch.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-277) · [LMX adapter: image.lm2:76265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76265)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2192b2a42c554c8c"></a>
## `spritebatch_fetch`

If a match for `image_id` is found, the texture id and uv coordinates are looked up and returned as a sprite instance. This is sometimes useful to render sprites through an external mechanism, such as Dear ImGui. The return result will be valid until the next call to `spritebatch_defrag`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sb` | `@spritebatch_t` | Sprite batcher state retaining queued sprites, image-cache entries and generated texture atlases. † |
| `image_id` | `SPRITEBATCH_U64` | Application-defined image identifier used to find its cached pixels, texture and atlas placement. † |
| `w` | `int` | Source image width in pixels. † |
| `h` | `int` | Source image height in pixels. † |

**LMX result type:** `spritebatch_sprite_t`.

```c
spritebatch_sprite_t spritebatch_fetch ( spritebatch_t * sb , SPRITEBATCH_U64 image_id , int w , int h )
```

**Native result:** `spritebatch_sprite_t`.

**Call shape [`spritebatch_fetch`](../image.lm2#L76152):**

```lm2
image\sprite\cute_spritebatch\spritebatch_fetch(input_sb input_image_id input_w input_h)
```

**Implementation in header:** [cute_spritebatch.h:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1022) · [LMX adapter: image.lm2:76136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76136)

Source: [cute_spritebatch.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-251) · [LMX adapter: image.lm2:76136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76136) · [cute_spritebatch.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-254) · [LMX adapter: image.lm2:76136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76136)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_edf027e54d5ea7ce"></a>
## `spritebatch_flush`

Sorts the internal sprites and flushes the buffer built by `spritebatch_push`. Will call the `submit_batch_fn` function for each batch of sprites and return them as an array. Any `image_id` within the `spritebatch_push` buffer that do not yet have a texture handle will request pixels from the image via `get_pixels_fn` and request a texture handle via `generate_texture_handle_fn`. Returns the number of batches created and submitted.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sb` | `@spritebatch_t` | Sprite batcher state retaining queued sprites, image-cache entries and generated texture atlases. † |

**LMX result type:** `int`.

```c
int spritebatch_flush ( spritebatch_t * sb )
```

**Native result:** `int`.

**Call shape [`spritebatch_flush`](../image.lm2#L76284):**

```lm2
image\sprite\cute_spritebatch\spritebatch_flush(input_sb)
```

**Implementation in header:** [cute_spritebatch.h:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1321) · [LMX adapter: image.lm2:76265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76265)

Source: [cute_spritebatch.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-259) · [LMX adapter: image.lm2:76265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76265) · [cute_spritebatch.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-264) · [LMX adapter: image.lm2:76265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76265)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a71dca423fcf2f97"></a>
## `spritebatch_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sb` | `@spritebatch_t` | Sprite batcher state retaining queued sprites, image-cache entries and generated texture atlases. † |
| `config` | `@spritebatch_config_t` | Batcher configuration with texture limits, cache policy and rendering/resource callbacks. † |
| `udata` | `@` | Application context passed to the configured batcher callbacks. † |

**LMX result type:** `int`.

```c
int spritebatch_init ( spritebatch_t * sb , spritebatch_config_t * config , void * udata )
```

**Native result:** `int`.

**Call shape [`spritebatch_init`](../image.lm2#L76212):**

```lm2
image\sprite\cute_spritebatch\spritebatch_init(input_sb input_config input_udata)
```

**Implementation in header:** [cute_spritebatch.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-804) · [LMX adapter: image.lm2:76201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76201)

Source: [cute_spritebatch.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-279) · [LMX adapter: image.lm2:76201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76201)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_65f09563ddaca1b9"></a>
## `spritebatch_invalidate`

Useful for re-uploading pixels to the GPU. Invalidates the internal cache for a specific sprite. If this sprite resides in a texture atlas the entire atlas is recompiled. If the sprite resides in the lonely buffer only the individual texture gets recreated. You may want to beef up `lonely_buffer_count_till_flush` in the config `spritebatch_config_t` if you want to invalidate sprites often -- this can help prevent constantly invalidating internal atlases and recompiling them, and instead get your dynamic textures into the lonely buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sb` | `@spritebatch_t` | Sprite batcher state retaining queued sprites, image-cache entries and generated texture atlases. † |
| `image_id` | `SPRITEBATCH_U64` | Application-defined image identifier used to find its cached pixels, texture and atlas placement. † |

```c
void spritebatch_invalidate ( spritebatch_t * sb , SPRITEBATCH_U64 image_id )
```

**Native result:** `void`.

**Call shape [`spritebatch_invalidate`](../image.lm2#L76131):**

```lm2
image\sprite\cute_spritebatch\spritebatch_invalidate(input_sb input_image_id)
```

**Implementation in header:** [cute_spritebatch.h:1837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1837) · [LMX adapter: image.lm2:76120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76120)

Source: [cute_spritebatch.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-242) · [LMX adapter: image.lm2:76120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76120) · [cute_spritebatch.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-249) · [LMX adapter: image.lm2:76120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76120)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_30fa220f414eded9"></a>
## `spritebatch_prefetch`

Ensures the image associated with your unique `image_id` is loaded up into spritebatch. This function pretends to draw a sprite referencing `image_id` but doesn't actually do any drawing at all. Use this function as an optimization to pre-load images you know will be drawn very soon, e.g. prefetch all ten images within a single animation just as it starts playing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sb` | `@spritebatch_t` | Sprite batcher state retaining queued sprites, image-cache entries and generated texture atlases. † |
| `image_id` | `SPRITEBATCH_U64` | Application-defined image identifier used to find its cached pixels, texture and atlas placement. † |
| `w` | `int` | Source image width in pixels. † |
| `h` | `int` | Source image height in pixels. † |

```c
void spritebatch_prefetch ( spritebatch_t * sb , SPRITEBATCH_U64 image_id , int w , int h )
```

**Native result:** `void`.

**Call shape [`spritebatch_prefetch`](../image.lm2#L76172):**

```lm2
image\sprite\cute_spritebatch\spritebatch_prefetch(input_sb input_image_id input_w input_h)
```

**Implementation in header:** [cute_spritebatch.h:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1013) · [LMX adapter: image.lm2:76156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76156)

Source: [cute_spritebatch.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-235) · [LMX adapter: image.lm2:76156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76156) · [cute_spritebatch.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-240) · [LMX adapter: image.lm2:76156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76156)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_91dda54fc45d72ef"></a>
## `spritebatch_push`

Pushes a sprite onto an internal buffer. Does no other logic.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sb` | `@spritebatch_t` | Sprite batcher state retaining queued sprites, image-cache entries and generated texture atlases. † |
| `sprite` | `spritebatch_sprite_t` | Sprite instance containing its image identifier, placement, transform and sorting information. † |

```c
void spritebatch_push ( spritebatch_t * sb , spritebatch_sprite_t sprite )
```

**Native result:** `void`.

**Call shape [`spritebatch_push`](../image.lm2#L76249):**

```lm2
image\sprite\cute_spritebatch\spritebatch_push(input_sb input_sprite)
```

**Implementation in header:** [cute_spritebatch.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-983) · [LMX adapter: image.lm2:76240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76240)

Source: [cute_spritebatch.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-232) · [LMX adapter: image.lm2:76240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76240) · [cute_spritebatch.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-233) · [LMX adapter: image.lm2:76240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76240)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d9a2f8c667816cf8"></a>
## `spritebatch_register_premade_atlas`

Registers a premade atlas into the sprite batcher. This function is provided here mostly for convenience. Sometimes you may already have a pre-created atlas and want a simple way to draw all sprites through spritebatch.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sb` | `@spritebatch_t` | Sprite batcher state retaining queued sprites, image-cache entries and generated texture atlases. † |
| `texture_id` | `SPRITEBATCH_U64` | Application texture handle identifying the already-created atlas. † |
| `w` | `int` | Full atlas texture width in pixels. † |
| `h` | `int` | Full atlas texture height in pixels. † |
| `sprite_count` | `int` | Number of sprite descriptors in the supplied atlas array. † |
| `sprites` | `@spritebatch_premade_sprite_t` | Array mapping image identifiers to sprite sizes and texture-coordinate bounds in the existing atlas. † |

```c
void spritebatch_register_premade_atlas ( spritebatch_t * sb , SPRITEBATCH_U64 texture_id , int w , int h , int sprite_count , spritebatch_premade_sprite_t * sprites )
```

**Native result:** `void`.

**Call shape [`spritebatch_register_premade_atlas`](../image.lm2#L76196):**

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

**Implementation in header:** [cute_spritebatch.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-990) · [LMX adapter: image.lm2:76177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76177)

Source: [cute_spritebatch.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-292) · [LMX adapter: image.lm2:76177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76177) · [cute_spritebatch.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-301) · [LMX adapter: image.lm2:76177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76177)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a4cd6d1af5ae1d8f"></a>
## `spritebatch_reset_function_ptrs`

Sets all function pointers originally defined in the `config` struct when calling `spritebatch_init`. Useful if DLL's are reloaded, or swapped, etc.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sb` | `@spritebatch_t` | Sprite batcher state retaining queued sprites, image-cache entries and generated texture atlases. † |
| `batch_callback` | `@submit_batch_fn` | Callback submitting a sorted batch of sprites for rendering. † |
| `get_pixels_callback` | `@get_pixels_fn` | Callback retrieving source pixels for an image identifier. † |
| `generate_texture_callback` | `@generate_texture_handle_fn` | Callback creating an application texture from supplied pixels. † |
| `delete_texture_callback` | `@destroy_texture_handle_fn` | Callback releasing an application texture handle. † |
| `sprites_sorter_callback` | `@sprites_sorter_fn` | Callback ordering queued sprites before batch submission. † |

```c
void spritebatch_reset_function_ptrs ( spritebatch_t * sb , submit_batch_fn * batch_callback , get_pixels_fn * get_pixels_callback , generate_texture_handle_fn * generate_texture_callback , destroy_texture_handle_fn * delete_texture_callback , sprites_sorter_fn * sprites_sorter_callback )
```

**Native result:** `void`.

**Call shape [`spritebatch_reset_function_ptrs`](../image.lm2#L76235):**

```lm2
image\sprite\cute_spritebatch\spritebatch_reset_function_ptrs(input_sb input_batch_callback input_get_pixels_callback input_generate_texture_callback input_delete_texture_callback input_sprites_sorter_callback)
```

**Implementation in header:** [cute_spritebatch.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-909) · [LMX adapter: image.lm2:76217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76217)

Source: [cute_spritebatch.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-345) · [LMX adapter: image.lm2:76217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76217) · [cute_spritebatch.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-347) · [LMX adapter: image.lm2:76217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76217)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ae053d8d071335f5"></a>
## `spritebatch_set_default_config`

Initializes a set of good default paramaters. The users must still set the four callbacks inside of `config`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@spritebatch_config_t` | Destination configuration initialized with default batching and atlas settings. † |

```c
void spritebatch_set_default_config ( spritebatch_config_t * config )
```

**Native result:** `void`.

**Call shape [`spritebatch_set_default_config`](../image.lm2#L76260):**

```lm2
image\sprite\cute_spritebatch\spritebatch_set_default_config(input_config)
```

**Implementation in header:** [cute_spritebatch.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-918) · [LMX adapter: image.lm2:76254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76254)

Source: [cute_spritebatch.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-349) · [LMX adapter: image.lm2:76254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76254) · [cute_spritebatch.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-351) · [LMX adapter: image.lm2:76254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76254)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spritebatch_reuse.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spritebatch_reuse.lm3&lang=en&ref=main#line-1)


<a id="method-capi_5465e17ef7c86d30"></a>
## `spritebatch_term`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sb` | `@spritebatch_t` | Sprite batcher state retaining queued sprites, image-cache entries and generated texture atlases. † |

```c
void spritebatch_term ( spritebatch_t * sb )
```

**Native result:** `void`.

**Call shape [`spritebatch_term`](../image.lm2#L76301):**

```lm2
image\sprite\cute_spritebatch\spritebatch_term(input_sb)
```

**Implementation in header:** [cute_spritebatch.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-878) · [LMX adapter: image.lm2:76288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76288)

Source: [cute_spritebatch.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-280) · [LMX adapter: image.lm2:76288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76288)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_14dc1957bc8d46f2"></a>
## `spritebatch_tick`

Increments internal timestamps on all textures, for use in `spritebatch_defrag`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sb` | `@spritebatch_t` | Sprite batcher state retaining queued sprites, image-cache entries and generated texture atlases. † |

```c
void spritebatch_tick ( spritebatch_t * sb )
```

**Native result:** `void`.

**Call shape [`spritebatch_tick`](../image.lm2#L76308):**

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

**Implementation in header:** [cute_spritebatch.h:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-1300) · [LMX adapter: image.lm2:76288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76288)

Source: [cute_spritebatch.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-256) · [LMX adapter: image.lm2:76288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76288) · [cute_spritebatch.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=en#line-257) · [LMX adapter: image.lm2:76288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76288)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_spritebatch](https://github.com/RandyGaul/cute_headers)
