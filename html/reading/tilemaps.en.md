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

![The viewport sees part of a chunked world](images/tilemaps-3.en.svg)

Thin lines mark cells, thick boundaries mark chunks, and the inner frame marks the visible region. A large world can process the relevant chunks while accounting separately for shared tile-set and decoded-image memory.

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

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
