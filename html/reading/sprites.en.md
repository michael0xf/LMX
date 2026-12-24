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

**Back to Reading for the Curious:** [Images, interfaces and games / Geometry and game worlds](../read.html?doc=html/reading/index.en.md&lang=en#reading-graphics-worlds) · [How a tile map builds a game world from cells, layers and objects](../read.html?doc=html/reading/tilemaps.en.md&lang=en#reading-connection-sprites) · [How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en#reading-connection-sprites) · [How control points shape a smooth spline curve](../read.html?doc=html/reading/splines.en.md&lang=en#reading-connection-sprites) · [How frames, a codec and timestamps create moving pictures](../read.html?doc=html/reading/video-frames.en.md&lang=en#reading-connection-sprites) · [How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en#reading-connection-sprites)

<a id="reading-content"></a>

# How sprites form animated scenes and are drawn in batches

A character can cross the screen without its artwork being drawn from scratch each time. A sprite is an individual two-dimensional picture placed in a larger scene. The program changes its position and selects the next animation frame at the right time. A small image collection can produce many movements and many simultaneously visible characters.

## A set of pictures becomes motion

One frame may show a step and the next another. Animation changes frames over time, repeating a cycle or moving to another action. Each frame can have its own duration. An anchor connects the picture to the character’s position: consistent anchors prevent the feet from jumping merely because the image changes. Several frames can share a texture atlas, a sheet of images. A texture here means an image available to the drawing system.

A bitmap is a grid of pixels, each with its own colour. Older devices could combine such pictures with dedicated hardware; today sprite has a wider meaning. In either case, the artwork and its occurrence in the scene are usefully separate. Transparent margins also affect placement even though those pixels are invisible.

<a id="reading-figure-2"></a>

![Motion over time](images/sprites-2.en.svg)

Image selection and position are updated together before drawing the scene.

<a id="reading-quote-1"></a>

What is a sprite?

> a two-dimensional bitmap that is integrated into a larger scene

[a two-dimensional bitmap that is integrated into a…](https://en.wikipedia.org/w/index.php?title=Sprite_(computer_graphics)&oldid=1355854187#mw-content-text).

A marker can remain at the centre of a window while a [map](../read.html?doc=html/reading/tilemaps.en.md&lang=en#reading-content) moves underneath it. Position the marker relative to the window and map objects relative to the map origin.


## An atlas groups images

One frame has two pairs of coordinates. One pair locates a rectangle within a shared image, the texture atlas. The other determines where to display the rectangle on screen. In Godot a scene element called a node, here Sprite2D, displays the chosen texture.

When an image is scaled, the renderer often computes a colour from nearby [pixels](../read.html?doc=html/reading/pixels.en.md&lang=en#reading-content). This process is called filtering. If a different picture sits directly beside the frame, its colour may bleed into the edge. Gaps called padding separate the pictures.

<a id="reading-figure-1"></a>

![Frames in an atlas](images/sprites-1.en.svg)

Separate image regions hold the frames referenced by sprites.

<a id="reading-quote-2"></a>

Sprite capabilities and limits depend on the rendering system rather than on the name alone.

> Hardware varies in the number of sprites supported

[Hardware varies in the number of sprites supported…](https://en.wikipedia.org/w/index.php?title=Sprite_(computer_graphics)&oldid=1355854187#mw-content-text).

Suppose a device can display eight sprites per scanline. A ninth object may fit entirely on screen and still exceed the limit for that line.


<a id="reading-quote-4"></a>

> A node that displays a 2D texture.

[A node…](https://docs.godotengine.org/en/stable/classes/class_sprite2d.html#:~:text=A%20node%20that%20displays%20a%202D%20texture).


<a id="reading-quote-5"></a>

> The region used to draw the atlas.

[The region…](https://docs.godotengine.org/en/stable/classes/class_atlastexture.html#:~:text=The%20region%20used%20to%20draw%20the%20atlas.).

The region property selects a rectangle within the shared image. The character can move across the screen while the program keeps reading that same rectangle.


<a id="reading-example-offset-sprites"></a>

### Left edge of the third frame

Each picture is 16 pixels wide. Two unused columns separate neighbouring pictures. The first begins at column zero.

```lmx
frameWidth :int 16
gap :int 2
frameIndex :int 2
return: frameIndex * (frameWidth + gap)
```

Frame three occupies columns 36 through 51 inclusive. Without gaps it would begin at 32. The [frame number](../read.html?doc=html/reading/video-frames.en.md&lang=en#reading-content) stays the same.

Full example: [reading\_offsets.lm2](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Freading_offsets.lm2&lang=en#line-33).

<a id="reading-figure-7"></a>

![Three frames with gaps](images/sprites-7.en.svg)

The numbers mark pixel boundaries. Two narrow gaps add four pixels to the sheet width.

## Batching still respects order

One texture can appear in many places. An instance is one occurrence of a shared picture with its own position and other parameters. The three instances in the spritebatch example share one image_id, an image identifier. A callback—a function the library invokes for an assigned operation—helps the examples count uploads and commands.

Batching groups compatible drawing commands to reduce switching. A shared atlas does not permit arbitrary reordering: the background must remain behind the character, and the foreground in front. For translucent pixels, order also affects the mixed colour. Three submitted pictures and one created texture therefore demonstrate data reuse, not permission to rearrange every layer.

<a id="reading-connection-tilemaps"></a>

A [tile map](../read.html?doc=html/reading/tilemaps.en.md&lang=en#reading-content) stores scenery as a grid selecting shared pictures. Sprites suit characters moving independently of that grid.

<a id="reading-connection-graphics-pipeline"></a>

A [rendering pipeline](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en#reading-content) turns prepared pictures and geometry into final pixels. Along that route, batching must preserve sprite compositing order.

<a id="reading-figure-3"></a>

![Batching preserves the meaning of layers](images/sprites-3.en.svg)

The left side gives three-layer order; the right shows the composite: the foreground covers the character's lower part while the background stays behind. Grouping draw commands must preserve this overlap meaning.

<a id="reading-example-sprites-lmx-1"></a>

### Three instances, one texture

The batch, a group of drawing items, and callbacks are already configured. The sprite selects shared image_id seven and size 2 × 2.

```lmx
i :int 0
while: i < 3
    image.sprite\cute_spritebatch\spritebatch_push(@batch sprite)
    i += 1
image.sprite\cute_spritebatch\spritebatch_flush(@batch)
Standard\assert(state\submitted = 3 && state\created = 1)
image.sprite\cute_spritebatch\spritebatch_term(@batch)
Standard\assert(state\freed = 1)
```

The counters check three submissions and one created texture.

Full example: [more\_systems\_spritebatch\_reuse.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spritebatch_reuse.lm3&lang=en#line-20).

<a id="reading-figure-4"></a>

![Three instances, one texture](images/sprites-4.en.svg)

The counters check three submissions and one created texture.

## How pictures fit into an atlas

Return now to the shared sheet itself. Atlas packing places rectangles within given bounds without overlapping them. A particular packer, the packing algorithm, has constraints: stb_rect_pack, for example, does not rotate input rectangles. The quotation from its source file states that limitation before the example.

Two 4 × 4 rectangles and two 8 × 2 rectangles fit in an 8 × 8 atlas. The illustration shows one valid arrangement, not a promise that the library will choose those coordinates. Each sprite must receive its image’s actual region after packing. Rearranging atlas regions does not change the sprite’s world position.

<a id="reading-connection-memory"></a>

A shared atlas needs a shared [lifetime](../read.html?doc=html/reading/memory.en.md&lang=en#reading-content), the period of valid use: its texture must remain available while sprites reference its images.

<a id="reading-quote-3"></a>

> Useful for e.g. packing rectangular textures into an atlas. Does not do rotation.

[Useful for e.g. packing rectangular textures into an…](https://github.com/nothings/stb/blob/master/stb_rect_pack.h#L1-L13).

Try this check on [packing](../read.html?doc=html/operators/image-sprite.en.md&lang=en#purpose-packing). A 3 × 5 rectangle uses only 15 cells and a 5 × 4 sheet offers 20. Yet it cannot fit without rotation. Even for a single image, total area alone cannot settle the question.


<a id="reading-example-sprites-lmx-2"></a>

### Four rectangles in an atlas

items contains two 4 × 4 rectangles and two 8 × 2 rectangles. The packer’s node storage is already allocated.

```lmx
image.stbrp_init_target(@context 8 8 @nodes[0] 8)
if: image.stbrp_pack_rects(@context @items[0] 4) != 1
    return: 1
```

The drawing shows a valid packing, not a guaranteed API placement order.

Full example: [stb-pack-atlas.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fstb-pack-atlas.lm3&lang=en#line-19).

<a id="reading-figure-5"></a>

![Four rectangles in an atlas](images/sprites-5.en.svg)

The drawing shows a valid packing, not a guaranteed API placement order.

## Space on a sheet and time on screen

Packing answers where an image is stored; animation answers when it appears. A small Aseprite fixture—a prepared example file—contains one frame lasting 100 ms. Its single pixel uses RGBA: red, green, blue and alpha, the opacity value. The four components are (23, 67, 101, 255).

With several frames, the program reads their durations and chooses an image according to elapsed time. A draw call, a drawing command, does not by itself represent a constant time step. Three independent concerns are now separate: pixels store appearance, the atlas supplies storage locations, and instance timing and placement create movement.

<a id="reading-connection-splines"></a>

A sprite can travel along a [spline, a piecewise curve](../read.html?doc=html/reading/splines.en.md&lang=en#reading-content). Easing, a rule for timing progress, relates the path to time independently of image changes.

<a id="reading-connection-video-frames"></a>

[Video frames](../read.html?doc=html/reading/video-frames.en.md&lang=en#reading-content) also have presentation times. Sprite-animation frames may be stored differently, but picture selection by time likewise cannot be replaced by draw-call counting.

<a id="reading-example-sprites-lmx-3"></a>

### A frame stores its own timing

SystemsFixtures provides a small Aseprite fixture containing one frame. The example extracts its duration and pixel values.

```lmx
sprite :@image.sprite\cute_aseprite\ase_t image.sprite\cute_aseprite\cute_aseprite_load_from_memory(@(SystemsFixtures\aseprite[0]) length(SystemsFixtures\aseprite) 0)
Standard\assert(sprite != 0 && sprite\w = 1 && sprite\h = 1)
Standard\assert(sprite\frame_count = 1 && sprite\layer_count = 1)
Standard\assert(sprite\frames[0]\duration_milliseconds = 100)
Standard\assert(sprite\frames[0]\pixels[0]\r = 23 && sprite\frames[0]\pixels[0]\g = 67)
Standard\assert(sprite\frames[0]\pixels[0]\b = 101 && sprite\frames[0]\pixels[0]\a = 255)
image.sprite\cute_aseprite\cute_aseprite_free(sprite)
```

One frame lasts 100 ms and contains RGBA pixel (23,67,101,255).

Full example: [more\_systems\_aseprite\_pixel.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_aseprite_pixel.lm3&lang=en#line-8).

<a id="reading-figure-6"></a>

![A frame stores its own timing](images/sprites-6.en.svg)

One frame lasts 100 ms and contains RGBA pixel (23,67,101,255).

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Images, interfaces and games / Geometry and game worlds](../read.html?doc=html/reading/index.en.md&lang=en#reading-graphics-worlds) · [How a tile map builds a game world from cells, layers and objects](../read.html?doc=html/reading/tilemaps.en.md&lang=en#reading-connection-sprites) · [How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en#reading-connection-sprites) · [How control points shape a smooth spline curve](../read.html?doc=html/reading/splines.en.md&lang=en#reading-connection-sprites) · [How frames, a codec and timestamps create moving pictures](../read.html?doc=html/reading/video-frames.en.md&lang=en#reading-connection-sprites) · [How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en#reading-connection-sprites)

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

<a id="reading-source-4"></a>

4. Godot Engine — Sprite2D — [A node…](https://docs.godotengine.org/en/stable/classes/class_sprite2d.html#:~:text=A%20node%20that%20displays%20a%202D%20texture).

<a id="reading-source-5"></a>

5. Godot — AtlasTexture — [The region…](https://docs.godotengine.org/en/stable/classes/class_atlastexture.html#:~:text=The%20region%20used%20to%20draw%20the%20atlas.).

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

Godot Engine contributors: [Godot Engine — Sprite2D](https://docs.godotengine.org/en/stable/classes/class_sprite2d.html).

Godot Engine contributors: [Godot — AtlasTexture](https://docs.godotengine.org/en/stable/classes/class_atlastexture.html). [Source terms](https://docs.godotengine.org/en/stable/about/complying_with_licenses.html).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
