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

**Back to Reading for the Curious:** [Images, interfaces and games / Geometry and game worlds](../read.html?doc=html/reading/index.en.md&lang=en#reading-graphics-worlds) · [How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en#reading-connection-tilemaps) · [How sprites form animated scenes and are drawn in batches](../read.html?doc=html/reading/sprites.en.md&lang=en#reading-connection-tilemaps)

<a id="reading-content"></a>

# How a tile map builds a game world from cells, layers and objects

A tile map assembles a world from reusable graphic cells called tiles. A small palette of tiles can form a large mosaic; their arrangement is stored separately from their pictures.

## A cell records a choice

A number in a cell selects an image from a tile set, the shared collection of available tile pictures. One grass tile can appear hundreds of times without separate pixel copies. Cell coordinates map to display positions according to the grid convention. Isometric and hexagonal maps also exist, so placement rules cannot silently be assumed identical for every file.

<a id="reading-figure-1"></a>

![A world of repeated cells](images/tilemaps-1.en.svg)

Repeated colours represent reuse of the same tile type at different positions.

<a id="reading-quote-1"></a>

The map is assembled from repeated graphical units, though a player need not notice the underlying grid.

> tiles laid out in a grid

[tiles laid out in a grid…](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#mw-content-text).


## Layers separate roles

Ground, walls and decoration can occupy separate layers. An object layer might hold a player spawn point or a transition region. Appearance and traversability are connected by game rules: a decorative bush need not block movement. Separating these roles lets artwork change while gameplay properties and object positions remain stable.

<a id="reading-connection-sprites"></a>

[Sprites](../read.html?doc=html/reading/sprites.en.md&lang=en#reading-content) separate moving characters and effects from the level's regular cells.

<a id="reading-figure-2"></a>

![What a level contains](images/tilemaps-2.en.svg)

Layers group visible elements and game objects by purpose.

<a id="reading-quote-2"></a>

Tile reuse is a construction technique that separates a palette of components from their arrangement.

> a set of reusable components

[a set of reusable components…](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#Overview).


## Load a world in pieces

A large map can be split into chunks, drawing only its visible region. Tile sets and decoded images still consume memory independently of the visible cell count. Loading checks set references, dimensions and layer properties. An editor creates the map; a reader turns its saved description into usable game data.

<a id="reading-connection-memory"></a>

Loading a world in pieces needs a [memory lifetime](../read.html?doc=html/reading/memory.en.md&lang=en#reading-content) policy: an image cannot be released while a visible region still uses it.

<a id="reading-figure-3"></a>

![The viewport sees part of a chunked world](images/tilemaps-3.en.svg)

Thin lines mark cells, thick boundaries mark chunks, and the inner frame marks the visible region. A large world can process the relevant chunks while accounting separately for shared tile-set and decoded-image memory.

<a id="reading-example-tilemaps-lmx-1"></a>

### Read two cells

json defines a 2 × 1 map with layer [1,2], 16 × 16 tiles and no tilesets.

```lmx
map :@document\map\cute_tiled\cute_tiled_map_t document\map\cute_tiled\cute_tiled_load_map_from_memory(@json[0] Standard\strlen(@json[0]) 0)
Standard\assert(map != 0 && map\width = 2 && map\height = 1)
Standard\assert(map\tilewidth = 16 && map\tileheight = 16)
Standard\assert(map\layers != 0 && map\layers\data_count = 2)
Standard\assert(map\layers\data[0] = 1 && map\layers\data[1] = 2)
document\map\cute_tiled\cute_tiled_free_map(map)
```

This checks map structure; without a tileset, IDs do not yet provide images.

Example and operations: [more\_systems\_tiled\_map.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tiled_map.lm3&lang=en#line-8) · [document\\map\\cute\_tiled\\cute\_tiled\_load\_map\_from\_memory](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66071) · [document\\map\\cute\_tiled\\cute\_tiled\_free\_map](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66111).

<a id="reading-figure-4"></a>

![Read two cells](images/tilemaps-4.en.svg)

This checks map structure; without a tileset, IDs do not yet provide images.

## A layer number chooses a tile

The 2 × 1 map stores [1, 2] in its layer, with each cell measuring 16 × 16 pixels. The map is therefore 32 pixels wide; the value 2 is not a position. A global tile ID, or GID, selects a tile among this map’s tilesets. Zero denotes an empty cell. High GID bits can encode flips, so separate those flags before locating the image.

<a id="reading-quote-3"></a>

> A GID of 0 in a layer means that cell is empty.

[A GID of 0 in a layer means…](https://doc.mapeditor.org/en/stable/reference/global-tile-ids/#mapping-a-gid-to-a-local-tile-id).


<a id="reading-example-tilemaps-lmx-2"></a>

### Tiles can share an atlas

The illustrative rectangles measure 4 × 4, 4 × 4, 8 × 2 and 8 × 2.

```lmx
image\stbrp_init_target(@context 8 8 @nodes[0] 8)
if: image\stbrp_pack_rects(@context @items[0] 4) != 1
    return: 1
```

Packing places images; a GID selects a tile. These are different decisions.

Example and operations: [stb-pack-atlas.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fstb-pack-atlas.lm3&lang=en#line-19) · [image\\stbrp\_init\_target](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75496) · [image\\stbrp\_pack\_rects](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75511).

<a id="reading-figure-5"></a>

![Tiles can share an atlas](images/tilemaps-5.en.svg)

Packing places images; a GID selects a tile. These are different decisions.

## A map says where to look for the image

Each tileset has a firstgid, the first GID assigned to that set. With firstgid 65, GID 72 selects local ID 7. Local IDs count within a tileset, not from the start of the map. A game also needs collision layers, spawn points and movement rules. The fixture without tilesets checks map structure; it does not yet describe a fully renderable scene.

<a id="reading-example-tilemaps-lmx-3"></a>

### Check the visible region

first is (0,0,10,8), second is (6,3,10,10), and overlap is declared.

```lmx
Standard\assert(image\sdl\GetRectIntersection(@first @second @overlap))
Standard\assert(overlap\x = 6 && overlap\y = 3 && overlap\w = 4 && overlap\h = 5)
second\x := 20
Standard\assert(image\sdl\HasRectIntersection(@first @second) = 0)
Standard\assert(image\sdl\GetRectIntersection(@first @second @overlap) = 0)
```

Rectangle intersection helps clip a map to its viewport.

Example and operations: [more\_systems\_sdl\_rect\_intersection.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sdl_rect_intersection.lm3&lang=en#line-16) · [image\\sdl\\GetRectIntersection](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72990) · [image\\sdl\\HasRectIntersection](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73193).

<a id="reading-figure-6"></a>

![Check the visible region](images/tilemaps-6.en.svg)

Rectangle intersection helps clip a map to its viewport.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Images, interfaces and games / Geometry and game worlds](../read.html?doc=html/reading/index.en.md&lang=en#reading-graphics-worlds) · [How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en#reading-connection-tilemaps) · [How sprites form animated scenes and are drawn in batches](../read.html?doc=html/reading/sprites.en.md&lang=en#reading-connection-tilemaps)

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

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
