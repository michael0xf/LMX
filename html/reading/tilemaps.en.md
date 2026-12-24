<details>
<summary>Related materials (6)</summary>

- [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct)
- [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory)
- [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free)
- [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game)
- [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game)
- [Repository: cute\_tiled](https://github.com/RandyGaul/cute_headers)

</details>

<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Images, interfaces and games / Geometry and game worlds](../read.html?doc=html/reading/index.en.md&lang=en#reading-graphics-worlds) · [How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en#reading-connection-tilemaps) · [How sprites form animated scenes and are drawn in batches](../read.html?doc=html/reading/sprites.en.md&lang=en#reading-connection-tilemaps) · [How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en#reading-connection-tilemaps)

<a id="reading-content"></a>

# How a tile map builds a game world from cells, layers and objects

A meadow on a game screen may contain hundreds of cells but only a few grass pictures. A tile map stores their arrangement as a map of reusable tiles, small graphical elements. A separate tileset contains their images. The map chooses which element belongs in each place, so a large world needs no separate image copy for every cell.

## A cell records a choice

A cell stores a choice, rather than a ready-made screen fragment. Its number selects a tile from the shared set. Pixels—the individual colour elements of an image—can be reused in many places while remaining one picture. The map’s grid specifies cell arrangement; a cell’s coordinates are then mapped to a screen position.

Moving to a neighbour is simple on a square grid, but isometric and hexagonal maps also exist. Placement rules therefore belong with the data. Matching edges can hide the boundaries between neighbouring tiles.

<a id="reading-figure-1"></a>

![A world of repeated cells](images/tilemaps-1.en.svg)

Repeated colours represent reuse of the same tile type at different positions.

<a id="reading-quote-1"></a>

What makes up a tile map?

> tiles laid out in a grid

[tiles laid out in a grid…](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#mw-content-text).

A map with a hundred rows and a hundred columns has ten thousand positions. If twenty pictures suffice, keep the twenty images in an [atlas](../read.html?doc=html/reading/sprites.en.md&lang=en#reading-content) and store one index for each position.


<a id="reading-example-measure-tilemaps"></a>

### Which entry holds column three?

Store two rows of four tiles in a flat array. Number rows and columns from zero.

```lmx
columns :int 4
row :int 1
column :int 2
return: row * columns + column
```

Skip four tiles of the first row and two of the second. Use the same calculation for [matrix coordinates](../read.html?doc=html/LMX_semantics_guide.en.md&lang=en#linear-index-example).

Full example: [reading\_measurements.lm2](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Freading_measurements.lm2&lang=en#line-16).

<a id="reading-figure-7"></a>

![Two rows of one map](images/tilemaps-7.en.svg)

Index 6 selects the third tile of row two. Move one tile further and check that you are still inside the map.

## Layers separate roles

A layer groups map elements with a shared role: ground, walls or decoration. An object layer stores positioned objects and properties, such as a spawn point, the place where a character appears. A collision layer describes movement obstacles. A visible bush need not block movement, while an invisible boundary may do so.

This separation allows the level’s artwork to change while preserving its rules. The same map can be drawn by software or by specialised hardware. Reusing components remains the same technique even when the drawing mechanism changes.

<a id="reading-connection-sprites"></a>

A [sprite](../read.html?doc=html/reading/sprites.en.md&lang=en#reading-content) is an individual picture with its own position, allowing a character to move while ordinary map cells stay in place.

<a id="reading-connection-collisions"></a>

[Collision detection](../read.html?doc=html/reading/collisions.en.md&lang=en#reading-content) tests obstacle shapes. A separate collision layer lets wall artwork change while preserving its role in character movement.

<a id="reading-figure-2"></a>

![What a level contains](images/tilemaps-2.en.svg)

Layers group visible elements and game objects by purpose.

<a id="reading-quote-2"></a>

Tile reuse is a construction technique that separates a palette of components from their arrangement.

> a set of reusable components

[a set of reusable components…](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#Overview).

A fence of 30 identical sections needs one drawing. All 30 cells store the same tile number. Replacing the drawing once changes the entire fence.


## Load a world in pieces

A large world is easier to process in pieces. A chunk is a map region containing a group of cells that can be loaded or updated separately. The viewport, the visible region, determines which pieces are currently needed for display. Shared tilesets and decoded images, reconstructed from files, also use memory; the visible cell count does not describe the entire cost. [Tiled: maps without preset bounds](https://docs.mapeditor.org/en/stable/manual/using-infinite-maps/). In Tiled’s manual, an infinite canvas is an editing surface without preset bounds; it does not promise infinite memory.

In the small JSON example—a textual data description—the map is 2 × 1, its layer contains [1, 2], and tiles measure 16 × 16 pixels. Those numbers are GIDs, global tile IDs identifying tiles within this map. An empty tilesets list means the example checks structure reading without yet supplying the pictures.

<a id="reading-connection-memory"></a>

A shared image has a [lifetime](../read.html?doc=html/reading/memory.en.md&lang=en#reading-content), the period during which it remains valid. Its memory cannot be released while a map region still displays it.

<a id="reading-figure-3"></a>

![The viewport sees part of a chunked world](images/tilemaps-3.en.svg)

Thin lines mark cells, thick boundaries mark chunks, and the inner frame marks the visible region. A large world can process the relevant chunks while accounting separately for shared tile-set and decoded-image memory.

<a id="reading-quote-4"></a>

> The map you create will have an infinite canvas.

[The map…](https://docs.mapeditor.org/en/stable/manual/using-infinite-maps/#:~:text=The%20map%20you%20create%20will%20have%20an%20infinite%20canvas).


<a id="reading-example-tilemaps-lmx-1"></a>

### Read two cells

The JSON defines a 2 × 1 map with layer [1,2] and 16 × 16 pixel cells. Tilesets is empty, exposing structure independently of image loading.

```lmx
map :@document.map\cute_tiled\cute_tiled_map_t document.map\cute_tiled\cute_tiled_load_map_from_memory(@json[0] Standard\strlen(@json[0]) 0)
Standard\assert(map != 0 && map\width = 2 && map\height = 1)
Standard\assert(map\tilewidth = 16 && map\tileheight = 16)
Standard\assert(map\layers != 0 && map\layers\data_count = 2)
Standard\assert(map\layers\data[0] = 1 && map\layers\data[1] = 2)
document.map\cute_tiled\cute_tiled_free_map(map)
```

This checks map structure; without a tileset, IDs do not yet provide images.

Full example: [more\_systems\_tiled\_map.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tiled_map.lm3&lang=en#line-8).

<a id="reading-figure-4"></a>

![Read two cells](images/tilemaps-4.en.svg)

This checks map structure; without a tileset, IDs do not yet provide images.

## A layer number chooses a tile

The values [1, 2] can now be read correctly: they are two tile choices, not coordinates. The map’s width is 2 × 16 = 32 pixels. GID zero denotes an empty cell, as Tiled’s documentation below states. High bits can contain flip flags, marking reflections or other format-defined transformations; they are separated before looking up the tile number.

The selected tile images can themselves be packed into a texture atlas, a shared image sheet. Packing places small rectangles inside a larger one, saving space and image switching. A tile’s position on that sheet and its place on the map answer different questions; the packing example illustrates only the former.

<a id="reading-quote-3"></a>

> A GID of 0 in a layer means that cell is empty.

[A GID of 0 in a layer means…](https://doc.mapeditor.org/en/stable/reference/global-tile-ids/#mapping-a-gid-to-a-local-tile-id).

Try setting the second cell of the layer to `0`. One occurrence of the image disappears. The image stays on the [shared sheet](../read.html?doc=html/reading/sprites.en.md&lang=en#reading-content) and all the other cells carrying its number still look the same.


<a id="reading-example-tilemaps-lmx-2"></a>

### Tiles can share an atlas

The rectangles to pack are 4 × 4, 4 × 4, 8 × 2 and 8 × 2. These are image-region sizes, not map-cell coordinates.

```lmx
image.stbrp_init_target(@context 8 8 @nodes[0] 8)
if: image.stbrp_pack_rects(@context @items[0] 4) != 1
    return: 1
```

Packing places images; a GID selects a tile. These are different decisions.

Full example: [stb-pack-atlas.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fstb-pack-atlas.lm3&lang=en#line-19).

<a id="reading-figure-5"></a>

![Tiles can share an atlas](images/tilemaps-5.en.svg)

Packing places images; a GID selects a tile. These are different decisions.

## A map says where to look for the image

Each tileset supplies firstgid, its first assigned GID, to help locate the image. If the relevant set begins at 65, GID 72 selects local ID seven, an index within that set. First identify the appropriate tileset, then subtract its firstgid. The map now connects to a particular image.

The remaining task is choosing the visible portion. Clipping restricts drawing to the viewport. In the last example, rectangles (0, 0, 10, 8) and (6, 3, 10, 10) intersect at (6, 3) with size 4 × 5. That is useful viewing-window geometry; traversability, spawn points and character movement still come from separate map properties.

<a id="reading-example-tilemaps-lmx-3"></a>

### Check the visible region

first = (0,0,10,8) and second = (6,3,10,10) define two rectangles. The declared overlap receives their shared region.

```lmx
Standard\assert(image.sdl\GetRectIntersection(@first @second @overlap))
Standard\assert(overlap\x = 6 && overlap\y = 3 && overlap\w = 4 && overlap\h = 5)
second\x := 20
Standard\assert(image.sdl\HasRectIntersection(@first @second) = 0)
Standard\assert(image.sdl\GetRectIntersection(@first @second @overlap) = 0)
```

Rectangle intersection helps clip a map to its viewport.

Full example: [more\_systems\_sdl\_rect\_intersection.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sdl_rect_intersection.lm3&lang=en#line-16).

<a id="reading-figure-6"></a>

![Check the visible region](images/tilemaps-6.en.svg)

Rectangle intersection helps clip a map to its viewport.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Images, interfaces and games / Geometry and game worlds](../read.html?doc=html/reading/index.en.md&lang=en#reading-graphics-worlds) · [How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en#reading-connection-tilemaps) · [How sprites form animated scenes and are drawn in batches](../read.html?doc=html/reading/sprites.en.md&lang=en#reading-connection-tilemaps) · [How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en#reading-connection-tilemaps)

<details>
<summary>Back to the full reference (18)</summary>

**bundles\_extra:cute\_tiled — method reference**

- [cute\_tiled\_free\_external\_tileset](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md&lang=en#method-capi_e09e1a54bf4a5f1f)
- [cute\_tiled\_free\_map](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md&lang=en#method-capi_b46b2bb3d9a209b6)
- [cute\_tiled\_get\_flags](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md&lang=en#method-capi_0a9c35c8175b407f)
- [cute\_tiled\_load\_external\_tileset](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md&lang=en#method-capi_bacd8d415d2c5c6e)
- [cute\_tiled\_load\_external\_tileset\_from\_memory](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md&lang=en#method-capi_f7d52b32b7b8e664)
- [cute\_tiled\_load\_map\_from\_file](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md&lang=en#method-capi_30a34d217c53af01)
- [cute\_tiled\_load\_map\_from\_memory](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md&lang=en#method-capi_597aeaa91faaf2d4)
- [cute\_tiled\_reverse\_layers](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md&lang=en#method-capi_62d9235ce830da8d)
- [cute\_tiled\_unset\_flags](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.md&lang=en#method-capi_1ff8f679298e1845)

**Map data**

- [cute\_tiled\_free\_external\_tileset](../read.html?doc=html/operators/document-map.en.md&lang=en#reading-method-capi_e09e1a54bf4a5f1f)
- [cute\_tiled\_free\_map](../read.html?doc=html/operators/document-map.en.md&lang=en#reading-method-capi_b46b2bb3d9a209b6)
- [cute\_tiled\_get\_flags](../read.html?doc=html/operators/document-map.en.md&lang=en#reading-method-capi_0a9c35c8175b407f)
- [cute\_tiled\_load\_external\_tileset](../read.html?doc=html/operators/document-map.en.md&lang=en#reading-method-capi_bacd8d415d2c5c6e)
- [cute\_tiled\_load\_external\_tileset\_from\_memory](../read.html?doc=html/operators/document-map.en.md&lang=en#reading-method-capi_f7d52b32b7b8e664)
- [cute\_tiled\_load\_map\_from\_file](../read.html?doc=html/operators/document-map.en.md&lang=en#reading-method-capi_30a34d217c53af01)
- [cute\_tiled\_load\_map\_from\_memory](../read.html?doc=html/operators/document-map.en.md&lang=en#reading-method-capi_597aeaa91faaf2d4)
- [cute\_tiled\_reverse\_layers](../read.html?doc=html/operators/document-map.en.md&lang=en#reading-method-capi_62d9235ce830da8d)
- [cute\_tiled\_unset\_flags](../read.html?doc=html/operators/document-map.en.md&lang=en#reading-method-capi_1ff8f679298e1845)

</details>

<a id="reading-sources"></a>

Sources, translations and rights

<a id="reading-source-1"></a>

1. Tile-based video game — [tiles laid out in a grid…](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#mw-content-text).

<a id="reading-source-2"></a>

2. Tile-based video game — [a set of reusable components…](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#Overview).

<a id="reading-source-3"></a>

3. Tiled: global tile IDs — [A GID of 0 in a layer means…](https://doc.mapeditor.org/en/stable/reference/global-tile-ids/#mapping-a-gid-to-a-local-tile-id).

<a id="reading-source-4"></a>

4. Tiled — Using Infinite Maps — [The map…](https://docs.mapeditor.org/en/stable/manual/using-infinite-maps/#:~:text=The%20map%20you%20create%20will%20have%20an%20infinite%20canvas).

<details>
<summary>Related materials (6)</summary>

- [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct)
- [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory)
- [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free)
- [Wikipedia: Tile-based video game](https://en.wikipedia.org/wiki/Tile-based_video_game)
- [Wikipedia: Video game](https://en.wikipedia.org/wiki/Video_game)
- [Repository: cute\_tiled](https://github.com/RandyGaul/cute_headers)

</details>


Wikipedia contributors: [Tile-based video game — contributors and revision history](https://en.wikipedia.org/wiki/Tile-based_video_game?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Tiled contributors: [Tiled: global tile IDs](https://doc.mapeditor.org/en/stable/reference/global-tile-ids/). [Source terms](https://doc.mapeditor.org/en/stable/reference/global-tile-ids/#mapping-a-gid-to-a-local-tile-id).

Tiled contributors: [Tiled — Using Infinite Maps](https://docs.mapeditor.org/en/stable/manual/using-infinite-maps/).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
