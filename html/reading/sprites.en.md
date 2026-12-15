<details>
<summary>Related materials (6)</summary>

- [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io)
- [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array)
- [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct)
- [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free)
- [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29)
- [Repository: cute\_aseprite / Repository: cute\_spritebatch](https://github.com/RandyGaul/cute_headers)

</details>

<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Images, interfaces and games / Geometry and game worlds](../read.html?doc=html/reading/index.en.md&lang=en#reading-graphics-worlds) · [How a tile map builds a game world from cells, layers and objects](../read.html?doc=html/reading/tilemaps.en.md&lang=en#reading-connection-sprites) · [How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en#reading-connection-sprites)

<a id="reading-content"></a>

# How sprites form animated scenes and are drawn in batches

A sprite is a small image placed in a scene as an independent element. A game character can use a sprite drawn at a new position each frame; many such reusable pieces form an animated picture.

## A set of pictures becomes motion

Animation changes images over time: one step, the next, then a return to the cycle start. Frames need not have equal durations. An anchor attaches the image to the character position, preventing accidental jumps when frames change. Transparent margins also affect placement and the size of the occupied image region. Several frames often share one large image, a texture atlas, with a separate rectangle for each frame.

<a id="reading-figure-2"></a>

![Motion over time](images/sprites-2.en.svg)

Image selection and position are updated together before drawing the scene.

<a id="reading-quote-1"></a>

A sprite is a reusable picture placed within a scene; the term has expanded beyond its original hardware meaning.

> a two-dimensional bitmap that is integrated into a larger scene

[a two-dimensional bitmap that is integrated into a…](https://en.wikipedia.org/w/index.php?title=Sprite_(computer_graphics)&oldid=1355854187#mw-content-text).


## An atlas groups images

Each sprite refers to a rectangle within the atlas, making texture sharing easier. Padding between regions helps prevent filtering from sampling neighbouring artwork. The atlas diagram describes storage, not the arrangement of objects in the game world.

<a id="reading-connection-graphics-pipeline"></a>

Frame selection prepares data; the sprite's position and appearance still pass through the [rendering pipeline](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en#reading-content).

<a id="reading-figure-1"></a>

![Frames in an atlas](images/sprites-1.en.svg)

Separate image regions hold the frames referenced by sprites.

<a id="reading-quote-2"></a>

Sprite capabilities and limits depend on the rendering system rather than on the name alone.

> Hardware varies in the number of sprites supported

[Hardware varies in the number of sprites supported…](https://en.wikipedia.org/w/index.php?title=Sprite_(computer_graphics)&oldid=1355854187#mw-content-text).


## Batching still respects order

Batching groups compatible sprites into fewer draw commands. It must preserve layer meaning: background, character and foreground. Reordering translucent images often changes their combined colour. Evaluate batching together with compositing rules, material changes and animation updates, rather than judging it only by the number of draw calls.

<a id="reading-connection-tilemaps"></a>

A [tile map](../read.html?doc=html/reading/tilemaps.en.md&lang=en#reading-content) suits repeated scenery, while sprites represent separately moving objects above it.

<a id="reading-figure-3"></a>

![Batching preserves the meaning of layers](images/sprites-3.en.svg)

The left side gives three-layer order; the right shows the composite: the foreground covers the character's lower part while the background stays behind. Grouping draw commands must preserve this overlap meaning.

<a id="reading-example-sprites-lmx-1"></a>

### Three instances, one texture

The batch and callbacks are configured; sprite has image_id 7 and size 2 × 2.

```lmx
i :int 0
while: i < 3
    image\sprite\cute_spritebatch\spritebatch_push(@batch sprite)
    i += 1
image\sprite\cute_spritebatch\spritebatch_flush(@batch)
Standard\assert(state\submitted = 3 && state\created = 1)
image\sprite\cute_spritebatch\spritebatch_term(@batch)
Standard\assert(state\freed = 1)
```

The counters check three submissions and one created texture.

Example and operations: [more\_systems\_spritebatch\_reuse.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spritebatch_reuse.lm3&lang=en#line-20) · [image\\sprite\\cute\_spritebatch\\spritebatch\_push](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73582) · [image\\sprite\\cute\_spritebatch\\spritebatch\_flush](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73617) · [image\\sprite\\cute\_spritebatch\\spritebatch\_term](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73634).

<a id="reading-figure-4"></a>

![Three instances, one texture](images/sprites-4.en.svg)

The counters check three submissions and one created texture.

## One texture can appear many times

The spritebatch example submits three sprites with the same image_id. Three placements are needed, but their image can be loaded into a texture once. An instance is one appearance of a shared picture with its own parameters. Rain, stars and repeated tiles make the distinction visible: the number of visible objects and the number of stored images need not grow together.

<a id="reading-quote-3"></a>

> Useful for e.g. packing rectangular textures into an atlas. Does not do rotation.

[Useful for e.g. packing rectangular textures into an…](https://github.com/nothings/stb/blob/master/stb_rect_pack.h#L1-L13).


<a id="reading-example-sprites-lmx-2"></a>

### Four rectangles in an atlas

items contains two 4 × 4 rectangles and two 8 × 2 rectangles; nodes are allocated.

```lmx
image\stbrp_init_target(@context 8 8 @nodes[0] 8)
if: image\stbrp_pack_rects(@context @items[0] 4) != 1
    return: 1
```

The drawing shows a valid packing, not a guaranteed API placement order.

Example and operations: [stb-pack-atlas.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fstb-pack-atlas.lm3&lang=en#line-19) · [image\\stbrp\_init\_target](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75496) · [image\\stbrp\_pack\_rects](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75511).

<a id="reading-figure-5"></a>

![Four rectangles in an atlas](images/sprites-5.en.svg)

The drawing shows a valid packing, not a guaranteed API placement order.

## An atlas does not set frame duration

Atlas packing places image rectangles inside a shared texture. Rotation, padding—the space between pictures—and size limits concern packing. Animation timing is separate: the Aseprite fixture contains a frame lasting 100 ms. For multiple frames, animation should use their durations rather than assume that every draw call represents the same amount of elapsed time.

<a id="reading-example-sprites-lmx-3"></a>

### A frame stores its own timing

SystemsFixtures supplies a small Aseprite fixture.

```lmx
sprite :@image\sprite\cute_aseprite\ase_t image\sprite\cute_aseprite\cute_aseprite_load_from_memory(@(SystemsFixtures\aseprite[0]) length(SystemsFixtures\aseprite) 0)
Standard\assert(sprite != 0 && sprite\w = 1 && sprite\h = 1)
Standard\assert(sprite\frame_count = 1 && sprite\layer_count = 1)
Standard\assert(sprite\frames[0]\duration_milliseconds = 100)
Standard\assert(sprite\frames[0]\pixels[0]\r = 23 && sprite\frames[0]\pixels[0]\g = 67)
Standard\assert(sprite\frames[0]\pixels[0]\b = 101 && sprite\frames[0]\pixels[0]\a = 255)
image\sprite\cute_aseprite\cute_aseprite_free(sprite)
```

One frame lasts 100 ms and contains RGBA pixel (23,67,101,255).

Example and operations: [more\_systems\_aseprite\_pixel.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_aseprite_pixel.lm3&lang=en#line-8) · [image\\sprite\\cute\_aseprite\\cute\_aseprite\_load\_from\_memory](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73425) · [image\\sprite\\cute\_aseprite\\cute\_aseprite\_free](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73434).

<a id="reading-figure-6"></a>

![A frame stores its own timing](images/sprites-6.en.svg)

One frame lasts 100 ms and contains RGBA pixel (23,67,101,255).

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Images, interfaces and games / Geometry and game worlds](../read.html?doc=html/reading/index.en.md&lang=en#reading-graphics-worlds) · [How a tile map builds a game world from cells, layers and objects](../read.html?doc=html/reading/tilemaps.en.md&lang=en#reading-connection-sprites) · [How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en#reading-connection-sprites)

<details>
<summary>Back to the full reference (32)</summary>

**bundles\_extra:cute\_aseprite — method reference**

- [cute\_aseprite\_free](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md&lang=en#method-capi_eb71cc28916198ee)
- [cute\_aseprite\_load\_from\_file](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md&lang=en#method-capi_b2567857a78fadec)
- [cute\_aseprite\_load\_from\_memory](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.md&lang=en#method-capi_99b452c5565428c3)

**bundles\_extra:cute\_spritebatch — method reference**

- [spritebatch\_clear](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md&lang=en#method-capi_4ed153e8708e1d06)
- [spritebatch\_defrag](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md&lang=en#method-capi_fecf3aa8bb805184)
- [spritebatch\_fetch](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md&lang=en#method-capi_2192b2a42c554c8c)
- [spritebatch\_flush](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md&lang=en#method-capi_edf027e54d5ea7ce)
- [spritebatch\_init](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md&lang=en#method-capi_a71dca423fcf2f97)
- [spritebatch\_invalidate](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md&lang=en#method-capi_65f09563ddaca1b9)
- [spritebatch\_prefetch](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md&lang=en#method-capi_30fa220f414eded9)
- [spritebatch\_push](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md&lang=en#method-capi_91dda54fc45d72ef)
- [spritebatch\_register\_premade\_atlas](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md&lang=en#method-capi_d9a2f8c667816cf8)
- [spritebatch\_reset\_function\_ptrs](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md&lang=en#method-capi_a4cd6d1af5ae1d8f)
- [spritebatch\_set\_default\_config](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md&lang=en#method-capi_ae053d8d071335f5)
- [spritebatch\_term](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md&lang=en#method-capi_5465e17ef7c86d30)
- [spritebatch\_tick](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.md&lang=en#method-capi_14dc1957bc8d46f2)

**Sprites**

- [spritebatch\_register\_premade\_atlas](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_d9a2f8c667816cf8)
- [cute\_aseprite\_free](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_eb71cc28916198ee)
- [cute\_aseprite\_load\_from\_file](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_b2567857a78fadec)
- [cute\_aseprite\_load\_from\_memory](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_99b452c5565428c3)
- [spritebatch\_clear](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_4ed153e8708e1d06)
- [spritebatch\_defrag](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_fecf3aa8bb805184)
- [spritebatch\_fetch](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_2192b2a42c554c8c)
- [spritebatch\_flush](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_edf027e54d5ea7ce)
- [spritebatch\_init](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_a71dca423fcf2f97)
- [spritebatch\_invalidate](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_65f09563ddaca1b9)
- [spritebatch\_prefetch](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_30fa220f414eded9)
- [spritebatch\_push](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_91dda54fc45d72ef)
- [spritebatch\_reset\_function\_ptrs](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_a4cd6d1af5ae1d8f)
- [spritebatch\_set\_default\_config](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_ae053d8d071335f5)
- [spritebatch\_term](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_5465e17ef7c86d30)
- [spritebatch\_tick](../read.html?doc=html/operators/image-sprite.en.md&lang=en#reading-method-capi_14dc1957bc8d46f2)

</details>

<a id="reading-sources"></a>

Sources, translations and rights

<a id="reading-source-1"></a>

1. Sprite (computer graphics) — [a two-dimensional bitmap that is integrated into a…](https://en.wikipedia.org/w/index.php?title=Sprite_(computer_graphics)&oldid=1355854187#mw-content-text).

<a id="reading-source-2"></a>

2. Sprite (computer graphics) — [Hardware varies in the number of sprites supported…](https://en.wikipedia.org/w/index.php?title=Sprite_(computer_graphics)&oldid=1355854187#mw-content-text).

<a id="reading-source-3"></a>

3. stb\_rect\_pack — [Useful for e.g. packing rectangular textures into an…](https://github.com/nothings/stb/blob/master/stb_rect_pack.h#L1-L13).

<details>
<summary>Related materials (6)</summary>

- [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io)
- [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array)
- [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct)
- [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free)
- [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29)
- [Repository: cute\_aseprite / Repository: cute\_spritebatch](https://github.com/RandyGaul/cute_headers)

</details>


Wikipedia contributors: [Sprite (computer graphics) — contributors and revision history](https://en.wikipedia.org/wiki/Sprite_(computer_graphics)?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Sean Barrett: [stb\_rect\_pack](https://github.com/nothings/stb/blob/master/stb_rect_pack.h). [Public domain](https://github.com/nothings/stb/blob/master/LICENSE).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
