# Tiles, voxels and connectivity

Tiles, voxels and connectivity — the cute_png and stb libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stb.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L76410) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2282) | PNG processing and DEFLATE decompression. |

<a id="purpose-tiles"></a>
## Tiles, voxels and connectivity

Tile maps reuse image fragments, an atlas packs fragments into one image, and a voxel grid describes a volume. Connectivity queries answer a separate question: whether two cells are connected by an allowed path.

<a id="family-tiles-atlas"></a>
### Building an atlas

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `atlasWidth`, `atlasHeight` | Atlas width and height in pixels. |
| `pngs`, `png_count` | Source-image array and image count. |
| `imgs_out` | Output placement descriptions; provide one entry per input image. |

- [`image\cp_make_atlas`](../../docs/core_catalog/bindings/image.lm2#L2452)

  Constructs an atlas image in-memory. The atlas pixels are stored in the returned image. free the pixels when done with them. The user must provide an array of cp_atlas_image_t for the `imgs` param. `imgs` holds information about uv coordinates for an associated image in the `pngs` array. Output image has NULL pixels buffer in the event of errors.

  **Call shape [`cp_make_atlas`](../../docs/core_catalog/bindings/image.lm2#L2452):**

  ```lm2
  image\cute_png\cp_make_atlas(input_atlasWidth input_atlasHeight input_pngs input_png_count input_imgs_out)
  ```

  <a id="worked-capi_51dcaf983d581812"></a>
  **LMX example · `cp_make_atlas`**

  Collect the inputs of `cp_make_atlas` in one method description.

  ```lm2
  ReadCpMakeAtlas:
      int: atlasWidth
      int: atlasHeight
      const: @image\cute_png\cp_image_t: pngs
      int: png_count
      @image\cute_png\cp_atlas_image_t: imgs_out
      return: image\cute_png\cp_image_t
      run:
          return: image\cute_png\cp_make_atlas(atlasWidth atlasHeight pngs png_count imgs_out)
  ```

  Calling `run` yields a `cp_image_t` value that another method of the same input type can receive.

  **Implementation in header:** [cute_png.h:1706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1706) · [LMX adapter: image.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2434)

  Source: [cute_png.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-157) · [LMX adapter: image.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2434) · [cute_png.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-161) · [LMX adapter: image.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2434)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_51dcaf983d581812).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

<a id="family-tiles-connect"></a>
### Cell connectivity

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `g`, `map`, `w`, `h` | Connectivity grid, source map and its dimensions. |
| `x`, `y`, `x1`, `y1`, `x2`, `y2` | Coordinates of one cell or the two cells being tested. |
| `solid` | Whether an updated cell is solid. |

- [`image\stbcc_get_unique_id`](../../docs/core_catalog/bindings/image.lm2#L77689)

  get a unique id for the connected component this is in; it's not necessarily small, you'll need a hash table or something to remap it (or just use

  **Call shape [`stbcc_get_unique_id`](../../docs/core_catalog/bindings/image.lm2#L77689):**

  ```lm2
  image\stb\stbcc_get_unique_id(input_g input_x input_y)
  ```

  **Implementation in header:** [stb_connected_components.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-297) · [LMX adapter: image.lm2:77678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77678)

  Source: [stb_connected_components.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-133) · [LMX adapter: image.lm2:77678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77678) · [stb_connected_components.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-135) · [LMX adapter: image.lm2:77678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77678)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9c40e5826bd2e1d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbcc_grid_sizeof`](../../docs/core_catalog/bindings/image.lm2#L78848)

  ///////////////////////////////////////////////////////////////////////////////////////

  **Call shape [`stbcc_grid_sizeof`](../../docs/core_catalog/bindings/image.lm2#L78848):**

  ```lm2
  image\stb\stbcc_grid_sizeof()
  ```

  <a id="worked-capi_f4f68748e9e2c5b4"></a>
  **LMX example · `stbcc_grid_sizeof`**

  Compare the result of `stbcc_grid_sizeof` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := image\stb\stbcc_grid_sizeof()
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  initialization

  you allocate the grid data structure to this size (note that it will be very big!!!)

  </details>

  **Implementation in header:** [stb_connected_components.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-583) · [LMX adapter: image.lm2:78842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78842)

  Source: [stb_connected_components.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-95) · [LMX adapter: image.lm2:78842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78842) · [stb_connected_components.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-101) · [LMX adapter: image.lm2:78842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78842)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f4f68748e9e2c5b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbcc_init_grid`](../../docs/core_catalog/bindings/image.lm2#L77740)

  initialize the grid, value of map[] is 0 = traversable, non-0 is solid

  **Call shape [`stbcc_init_grid`](../../docs/core_catalog/bindings/image.lm2#L77740):**

  ```lm2
  image\stb\stbcc_init_grid(input_g input_map input_w input_h)
  ```

  **Implementation in header:** [stb_connected_components.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-588) · [LMX adapter: image.lm2:77729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77729)

  Source: [stb_connected_components.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-103) · [LMX adapter: image.lm2:77729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77729) · [stb_connected_components.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-104) · [LMX adapter: image.lm2:77729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77729)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_467a2d02c0bdd49f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbcc_query_grid_node_connection`](../../docs/core_catalog/bindings/image.lm2#L77724)

  query if two grid squares are reachable from each other

  **Call shape [`stbcc_query_grid_node_connection`](../../docs/core_catalog/bindings/image.lm2#L77724):**

  ```lm2
  image\stb\stbcc_query_grid_node_connection(input_g input_x1 input_y1 input_x2 input_y2)
  ```

  **Implementation in header:** [stb_connected_components.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-273) · [LMX adapter: image.lm2:77710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77710)

  Source: [stb_connected_components.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-116) · [LMX adapter: image.lm2:77710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77710) · [stb_connected_components.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-117) · [LMX adapter: image.lm2:77710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77710)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_10bfab31d13a94a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbcc_update_batch_begin`](../../docs/core_catalog/bindings/image.lm2#L78969)

  ///////////////////////////////////////////////////////////////////////////////////////

  **Call shape [`stbcc_update_batch_begin`](../../docs/core_catalog/bindings/image.lm2#L78969):**

  ```lm2
  image\stb\stbcc_update_batch_begin(input_g)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bonus functions

  wrap multiple stbcc_update_grid calls in these function to compute
  multiple updates more efficiently; cannot make queries inside batch

  </details>

  **Implementation in header:** [stb_connected_components.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-570) · [LMX adapter: image.lm2:78964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78964)

  Source: [stb_connected_components.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-120) · [LMX adapter: image.lm2:78964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78964) · [stb_connected_components.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-127) · [LMX adapter: image.lm2:78964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78964)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_487151b028e10e0b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbcc_update_batch_end`](../../docs/core_catalog/bindings/image.lm2#L78974)

  **Call shape [`stbcc_update_batch_end`](../../docs/core_catalog/bindings/image.lm2#L78974):**

  ```lm2
  image\stb\stbcc_update_batch_end(input_g)
  ```

  **Implementation in header:** [stb_connected_components.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-576) · [LMX adapter: image.lm2:78964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78964)

  Source: [stb_connected_components.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-128) · [LMX adapter: image.lm2:78964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78964) · [stb_connected_components.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-128) · [LMX adapter: image.lm2:78964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78964)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_bec6d8d551a229a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbcc_update_grid`](../../docs/core_catalog/bindings/image.lm2#L77705)

  ///////////////////////////////////////////////////////////////////////////////////////

  **Call shape [`stbcc_update_grid`](../../docs/core_catalog/bindings/image.lm2#L77705):**

  ```lm2
  image\stb\stbcc_update_grid(input_g input_x input_y input_solid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  main functionality

  update a grid square state, 0 = traversable, non-0 is solid
  i can add a batch-update if it's needed

  </details>

  **Implementation in header:** [stb_connected_components.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-529) · [LMX adapter: image.lm2:77694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77694)

  Source: [stb_connected_components.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-107) · [LMX adapter: image.lm2:77694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77694) · [stb_connected_components.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-114) · [LMX adapter: image.lm2:77694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77694)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_becf28a738447ad2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbcc_query_grid_open`](../../docs/core_catalog/bindings/image.lm2#L77674)

  query the grid data structure for whether a given square is open or not

  **Call shape [`stbcc_query_grid_open`](../../docs/core_catalog/bindings/image.lm2#L77674):**

  ```lm2
  image\stb\stbcc_query_grid_open(input_g input_x input_y)
  ```

  **Implementation in header:** [stb_connected_components.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-292) · [LMX adapter: image.lm2:77664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77664)

  Source: [stb_connected_components.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-130) · [LMX adapter: image.lm2:77664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77664) · [stb_connected_components.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-131) · [LMX adapter: image.lm2:77664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77664)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f782f266dbbe23e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

<a id="family-tiles-tiles"></a>
### Creating and using tiles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `c`, `ts` | Generation settings and tile set. |
| `data`, `pixels`, `w`, `h`, `stride_in_bytes` | Pixel data, image dimensions and byte row stride. |
| `weighting` | Weights used to select tile variants. |

- [`image\stbhw_build_tileset_from_image`](../../docs/core_catalog/bindings/image.lm2#L77817)

  build a tileset from an image that conforms to a template created by this library. (you allocate storage for stbhw_tileset and function fills it out; memory for individual tiles are malloc()ed). returns non-zero on success, 0 on error

  **Call shape [`stbhw_build_tileset_from_image`](../../docs/core_catalog/bindings/image.lm2#L77817):**

  ```lm2
  image\stb\stbhw_build_tileset_from_image(input_ts input_pixels input_stride_in_bytes input_w input_h)
  ```

  **Implementation in header:** [stb_herringbone_wang_tile.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-882) · [LMX adapter: image.lm2:77801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77801)

  Source: [stb_herringbone_wang_tile.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-179) · [LMX adapter: image.lm2:77801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77801) · [stb_herringbone_wang_tile.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-183) · [LMX adapter: image.lm2:77801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77801)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1a428404bb9918e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbhw_free_tileset`](../../docs/core_catalog/bindings/image.lm2#L78984)

  free a tileset built by stbhw_build_tileset_from_image

  **Call shape [`stbhw_free_tileset`](../../docs/core_catalog/bindings/image.lm2#L78984):**

  ```lm2
  image\stb\stbhw_free_tileset(input_ts)
  ```

  **Implementation in header:** [stb_herringbone_wang_tile.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-950) · [LMX adapter: image.lm2:78979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78979)

  Source: [stb_herringbone_wang_tile.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-186) · [LMX adapter: image.lm2:78979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78979) · [stb_herringbone_wang_tile.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-187) · [LMX adapter: image.lm2:78979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78979)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_88cde5c564e536f0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbhw_generate_image`](../../docs/core_catalog/bindings/image.lm2#L77796)

  generate a map that is w * h pixels (3-bytes each) returns non-zero on success, 0 on error not thread-safe (uses a global data structure to avoid memory management) weighting should be NULL, as non-NULL weighting is currently untested

  **Call shape [`stbhw_generate_image`](../../docs/core_catalog/bindings/image.lm2#L77796):**

  ```lm2
  image\stb\stbhw_generate_image(input_ts input_weighting input_pixels input_stride_in_bytes input_w input_h)
  ```

  **Implementation in header:** [stb_herringbone_wang_tile.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-702) · [LMX adapter: image.lm2:77778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77778)

  Source: [stb_herringbone_wang_tile.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-189) · [LMX adapter: image.lm2:77778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77778) · [stb_herringbone_wang_tile.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-193) · [LMX adapter: image.lm2:77778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77778)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8db19f06df79f425).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbhw_get_last_error`](../../docs/core_catalog/bindings/image.lm2#L78811)

  returns description of last error produced by any function (not thread-safe)

  **Call shape [`stbhw_get_last_error`](../../docs/core_catalog/bindings/image.lm2#L78811):**

  ```lm2
  image\stb\stbhw_get_last_error()
  ```

  **Implementation in header:** [stb_herringbone_wang_tile.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-357) · [LMX adapter: image.lm2:78805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78805)

  Source: [stb_herringbone_wang_tile.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-176) · [LMX adapter: image.lm2:78805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78805) · [stb_herringbone_wang_tile.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-177) · [LMX adapter: image.lm2:78805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78805)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cacd7946fdd106cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbhw_get_template_size`](../../docs/core_catalog/bindings/image.lm2#L77754)

  computes the size needed for the template image

  **Call shape [`stbhw_get_template_size`](../../docs/core_catalog/bindings/image.lm2#L77754):**

  ```lm2
  image\stb\stbhw_get_template_size(input_c input_w input_h)
  ```

  <a id="worked-capi_0853a51ca9ccf512"></a>
  **LMX example · `stbhw_get_template_size`**

  Count calls to `stbhw_get_template_size` while processing the next item.

  ```lm2
  if: hasItem
      image\stb\stbhw_get_template_size(c w h)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [stb_herringbone_wang_tile.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-487) · [LMX adapter: image.lm2:77745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77745)

  Source: [stb_herringbone_wang_tile.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-247) · [LMX adapter: image.lm2:77745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77745) · [stb_herringbone_wang_tile.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-248) · [LMX adapter: image.lm2:77745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77745)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0853a51ca9ccf512).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbhw_make_template`](../../docs/core_catalog/bindings/image.lm2#L77773)

  generates a template image, assuming data is 3*w*h bytes long, RGB format

  **Call shape [`stbhw_make_template`](../../docs/core_catalog/bindings/image.lm2#L77773):**

  ```lm2
  image\stb\stbhw_make_template(input_c input_data input_w input_h input_stride_in_bytes)
  ```

  **Implementation in header:** [stb_herringbone_wang_tile.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-1184) · [LMX adapter: image.lm2:77759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77759)

  Source: [stb_herringbone_wang_tile.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-250) · [LMX adapter: image.lm2:77759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77759) · [stb_herringbone_wang_tile.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-251) · [LMX adapter: image.lm2:77759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77759)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_d6e525df10f9f125).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

<a id="family-tiles-voxel"></a>
### Voxel blocks and meshes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `info`, `uniform` | uniform selects a shader parameter; info receives information needed to set it. |
| `mm`, `mesh` | Mesh builder and selected mesh index. |
| `x`, `y`, `z`, `x0`, `y0`, `z0`, `x1`, `y1`, `z1` | Coordinates and bounds of the voxel block. |
| `buffer`, `len`, `slot` | Mesh output buffer, its size and buffer slot. |
| `x_stride_in_elements`, `y_stride_in_elements` | Input-grid strides along the axes in elements. |
| `transform` | Output mesh transform and required-uniform description. |

- [`image\stbvox_get_buffer_count`](../../docs/core_catalog/bindings/image.lm2#L79013)

  Call this to set the buffer into which stbvox will write the mesh it creates. It can build more than one mesh in parallel (distinguished by the 'mesh' parameter), and each mesh can be made up of more than one buffer (distinguished by the 'slot' parameter).

  **Call shape [`stbvox_get_buffer_count`](../../docs/core_catalog/bindings/image.lm2#L79013):**

  ```lm2
  image\stb\stbvox_get_buffer_count(input_mm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Multiple meshes are under your control; use the 'selector' input
  variable to choose which mesh each voxel's vertices are written to.
  For example, you can use this to generate separate meshes for opaque
  and transparent data.

  You can query the number of slots by calling stbvox_get_buffer_count
  described below. The meaning of the buffer for each slot depends
  on STBVOX_CONFIG_MODE.

  In mode 0 & mode 20, there is only one slot. The mesh data for that
  slot is two interleaved vertex attributes: attr_vertex, a single
  32-bit uint, and attr_face, a single 32-bit uint.

  In mode 1 & mode 21, there are two slots. The first buffer should
  be four times as large as the second buffer. The first buffer
  contains a single vertex attribute: 'attr_vertex', a single 32-bit uint.
  The second buffer contains texture buffer data (an array of 32-bit uints)
  that will be accessed through the sampler identified by STBVOX_UNIFORM_face_data.

  </details>

  **Implementation in header:** [stb_voxel_render.h:3532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3532) · [LMX adapter: image.lm2:79005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79005)

  Source: [stb_voxel_render.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-364) · [LMX adapter: image.lm2:79005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79005) · [stb_voxel_render.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-388) · [LMX adapter: image.lm2:79005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79005)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c23a3aa620f90f15).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_get_buffer_size_per_quad`](../../docs/core_catalog/bindings/image.lm2#L78637)

  Returns the number of buffers needed per mesh as described above.

  **Call shape [`stbvox_get_buffer_size_per_quad`](../../docs/core_catalog/bindings/image.lm2#L78637):**

  ```lm2
  image\stb\stbvox_get_buffer_size_per_quad(input_mm input_slot)
  ```

  <a id="worked-capi_cad5b81aac518059"></a>
  **LMX example · `stbvox_get_buffer_size_per_quad`**

  Collect the inputs of `stbvox_get_buffer_size_per_quad` in one method description.

  ```lm2
  ReadStbvoxGetBufferSizePerQuad:
      @image\stb\stbvox_mesh_maker: mm
      int: slot
      return: image\stb\STBVXDEC_int
      run:
          return: image\stb\stbvox_get_buffer_size_per_quad(mm slot)
  ```

  Calling `run` yields a `STBVXDEC_int` value that another method of the same input type can receive.

  **Implementation in header:** [stb_voxel_render.h:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3538) · [LMX adapter: image.lm2:78629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78629)

  Source: [stb_voxel_render.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-389) · [LMX adapter: image.lm2:78629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78629) · [stb_voxel_render.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-391) · [LMX adapter: image.lm2:78629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cad5b81aac518059).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_get_fragment_shader`](../../docs/core_catalog/bindings/image.lm2#L78825)

  Returns the (currently GLSL-only) vertex shader.

  **Call shape [`stbvox_get_fragment_shader`](../../docs/core_catalog/bindings/image.lm2#L78825):**

  ```lm2
  image\stb\stbvox_get_fragment_shader()
  ```

  **Implementation in header:** [stb_voxel_render.h:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-1976) · [LMX adapter: image.lm2:78819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78819)

  Source: [stb_voxel_render.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-517) · [LMX adapter: image.lm2:78819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78819) · [stb_voxel_render.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-519) · [LMX adapter: image.lm2:78819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78819)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9323da8a4d91dc5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_get_input_description`](../../docs/core_catalog/bindings/image.lm2#L79051)

  Selects which mesh the mesher will output to (see previous function) if the input doesn't specify a per-voxel selector. (I doubt this is useful, but it's here just in case.)

  **Call shape [`stbvox_get_input_description`](../../docs/core_catalog/bindings/image.lm2#L79051):**

  ```lm2
  image\stb\stbvox_get_input_description(input_mm)
  ```

  **Implementation in header:** [stb_voxel_render.h:3577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3577) · [LMX adapter: image.lm2:79044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79044)

  Source: [stb_voxel_render.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-398) · [LMX adapter: image.lm2:79044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79044) · [stb_voxel_render.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-402) · [LMX adapter: image.lm2:79044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79044)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_47a5add2bf4f4318).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_get_quad_count`](../../docs/core_catalog/bindings/image.lm2#L78611)

  Call this function to create mesh data for the currently configured set of input data. This appends to the currently configured mesh output buffer. Returns 1 on success. If there is not enough room in the buffer, it outputs as much as it can, and returns 0; you need to switch output buffers (either by calling stbvox_set_buffer to set new buffers, or by copying the data out and calling stbvox_reset_buffers), and then call this function again without changing any of the input parameters.

  **Call shape [`stbvox_get_quad_count`](../../docs/core_catalog/bindings/image.lm2#L78611):**

  ```lm2
  image\stb\stbvox_get_quad_count(input_mm input_mesh)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that this function appends; you can call it multiple times to
  build a single mesh. For example, caveview uses chunks that are
  32x32x255, but builds the mesh for it by processing 32x32x16 at atime
  (this is faster as it is reuses the same 34x34x18 input buffers rather
  than needing 34x34x257 input buffers).

  Once you're done creating a mesh into a given buffer,
  consider the following functions:

  </details>

  **Implementation in header:** [stb_voxel_render.h:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3572) · [LMX adapter: image.lm2:78600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78600)

  Source: [stb_voxel_render.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-447) · [LMX adapter: image.lm2:78600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78600) · [stb_voxel_render.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-464) · [LMX adapter: image.lm2:78600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78600)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_894c56fd76f583d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_get_transform`](../../docs/core_catalog/bindings/image.lm2#L78595)

  Returns the bounds for the mesh in global coordinates. Use this for e.g. frustum culling the mesh. @BUG: this just uses the values from stbvox_set_input_range(), so if you build by appending multiple values, this will be wrong, and you need to set stbvox_set_input_range() to the full size. Someday this will switch to tracking the actual bounds of the *mesh*, though.

  **Call shape [`stbvox_get_transform`](../../docs/core_catalog/bindings/image.lm2#L78595):**

  ```lm2
  image\stb\stbvox_get_transform(input_mm input_transform)
  ```

  **Implementation in header:** [stb_voxel_render.h:3599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3599) · [LMX adapter: image.lm2:78584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78584)

  Source: [stb_voxel_render.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-485) · [LMX adapter: image.lm2:78584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78584) · [stb_voxel_render.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-492) · [LMX adapter: image.lm2:78584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78584)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_33173954bd4faaad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_get_uniform_info`](../../docs/core_catalog/bindings/image.lm2#L78729)

  **Call shape [`stbvox_get_uniform_info`](../../docs/core_catalog/bindings/image.lm2#L78729):**

  ```lm2
  image\stb\stbvox_get_uniform_info(input_info input_uniform)
  ```

  **Implementation in header:** [stb_voxel_render.h:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-2007) · [LMX adapter: image.lm2:78722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78722)

  Source: [stb_voxel_render.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-532) · [LMX adapter: image.lm2:78722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78722) · [stb_voxel_render.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-532) · [LMX adapter: image.lm2:78722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4e6ed1e86da81520).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_get_vertex_shader`](../../docs/core_catalog/bindings/image.lm2#L78839)

  Call this function if you're done with the current output buffer but want to reuse it (e.g. you're done appending with stbvox_make_mesh and you've copied the data out to your graphics API so can reuse the buffer).

  **Call shape [`stbvox_get_vertex_shader`](../../docs/core_catalog/bindings/image.lm2#L78839):**

  ```lm2
  image\stb\stbvox_get_vertex_shader()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ///////////////////////////////////////////////////////////////////////////

  RENDERING

  </details>

  **Implementation in header:** [stb_voxel_render.h:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-1971) · [LMX adapter: image.lm2:78819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78819)

  Source: [stb_voxel_render.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-506) · [LMX adapter: image.lm2:78819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78819) · [stb_voxel_render.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-516) · [LMX adapter: image.lm2:78819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78819)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f74867018c1588ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_init_mesh_maker`](../../docs/core_catalog/bindings/image.lm2#L79031)

  ///////////////////////////////////////////////////////////////////////////

  **Call shape [`stbvox_init_mesh_maker`](../../docs/core_catalog/bindings/image.lm2#L79031):**

  ```lm2
  image\stb\stbvox_init_mesh_maker(input_mm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  CONFIGURATION MACROS

  #define STBVOX_CONFIG_MODE <integer>           // REQUIRED
  Configures the overall behavior of stb_voxel_render. This
  can affect the shaders, the uniform info, and other things.
  (If you need more than one mode in the same app, you can
  use STB_VOXEL_RENDER_STATIC to create multiple versions
  in separate files, and then wrap them.)

  Mode value       Meaning
  0               Textured blocks, 32-byte quads
  1               Textured blocks, 20-byte quads
  20               Untextured blocks, 32-byte quads
  21               Untextured blocks, 20-byte quads

  #define STBVOX_CONFIG_PRECISION_Z  <integer>   // OPTIONAL
  Defines the number of bits of fractional position for Z.
  Only 0 or 1 are valid. 1 is the default. If 0, then a
  single mesh has twice the legal Z range; e.g. in
  modes 0,1,20,21, Z in the mesh can extend to 511 instead
  of 255. However, half-height blocks cannot be used.

  All of the following are just #ifdef tested so need no values, and are optional.

  STBVOX_CONFIG_BLOCKTYPE_SHORT
  use unsigned 16-bit values for 'blocktype' in the input instead of 8-bit values

  STBVOX_CONFIG_OPENGL_MODELVIEW
  use the gl_ModelView matrix rather than the explicit uniform

  STBVOX_CONFIG_HLSL
  NOT IMPLEMENTED! Define HLSL shaders instead of GLSL shaders

  STBVOX_CONFIG_PREFER_TEXBUFFER
  Stores many of the uniform arrays in texture buffers instead,
  so they can be larger and may be more efficient on some hardware.

  STBVOX_CONFIG_LIGHTING_SIMPLE
  Creates a simple lighting engine with a single point light source
  in addition to the default half-lambert ambient light.

  STBVOX_CONFIG_LIGHTING
  Declares a lighting function hook; you must append a lighting function
  to the shader before compiling it:
  vec3 compute_lighting(vec3 pos, vec3 norm, vec3 albedo, vec3 ambient);
  'ambient' is the half-lambert ambient light with vertex ambient-occlusion applied

  STBVOX_CONFIG_FOG_SMOOTHSTEP
  Defines a simple unrealistic fog system designed to maximize
  unobscured view distance while not looking too weird when things
  emerge from the fog. Configured using an extra array element
  in the STBVOX_UNIFORM_ambient uniform.

  STBVOX_CONFIG_FOG
  Defines a fog function hook; you must append a fog function to
  the shader before compiling it:
  vec3 compute_fog(vec3 color, vec3 relative_pos, float fragment_alpha);
  "color" is the incoming pre-fogged color, fragment_alpha is the alpha value,
  and relative_pos is the vector from the point to the camera in worldspace

  STBVOX_CONFIG_DISABLE_TEX2
  This disables all processing of texture 2 in the shader in case
  you don't use it. Eventually this could be replaced with a mode
  that omits the unused data entirely.

  STBVOX_CONFIG_TEX1_EDGE_CLAMP
  STBVOX_CONFIG_TEX2_EDGE_CLAMP
  If you want to edge clamp the textures, instead of letting them wrap,
  set this flag. By default stb_voxel_render relies on texture wrapping
  to simplify texture coordinate generation. This flag forces it to do
  it correctly, although there can still be minor artifacts.

  STBVOX_CONFIG_ROTATION_IN_LIGHTING
  Changes the meaning of the 'lighting' mesher input variable to also
  store the rotation; see later discussion.

  STBVOX_CONFIG_VHEIGHT_IN_LIGHTING
  Changes the meaning of the 'lighting' mesher input variable to also
  store the vheight; see later discussion. Cannot use both this and
  the previous variable.

  STBVOX_CONFIG_PREMULTIPLIED_ALPHA
  Adjusts the shader calculations on the assumption that tex1.rgba,
  tex2.rgba, and color.rgba all use premultiplied values, and that
  the output of the fragment shader should be premultiplied.

  STBVOX_CONFIG_UNPREMULTIPLY
  Only meaningful if STBVOX_CONFIG_PREMULTIPLIED_ALPHA is defined.
  Changes the behavior described above so that the inputs are
  still premultiplied alpha, but the output of the fragment
  shader is not premultiplied alpha. This is needed when allowing
  non-unit alpha values but not doing alpha-blending (for example
  when alpha testing).

  ///////////////////////////////////////////////////////////////////////////

  MESHING

  A mesh represents a (typically) small chunk of a larger world.
  Meshes encode coordinates using small integers, so those
  coordinates must be relative to some base location.
  All of the coordinates in the functions below use
  these relative coordinates unless explicitly stated
  otherwise.

  Input to the meshing step is documented further down

  </details>

  **Implementation in header:** [stb_voxel_render.h:3523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3523) · [LMX adapter: image.lm2:79025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79025)

  Source: [stb_voxel_render.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-247) · [LMX adapter: image.lm2:79025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79025) · [stb_voxel_render.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-358) · [LMX adapter: image.lm2:79025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79025)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_96928e739589ca31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_make_mesh`](../../docs/core_catalog/bindings/image.lm2#L79021)

  This sets the range of values in the 3D array for the voxels that the mesh generator will convert. The lower values are inclusive, the higher values are exclusive, so (0,0,0) to (16,16,16) generates mesh data associated with voxels up to (15,15,15) but no higher.

  **Call shape [`stbvox_make_mesh`](../../docs/core_catalog/bindings/image.lm2#L79021):**

  ```lm2
  image\stb\stbvox_make_mesh(input_mm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The mesh generate generates faces at the boundary between open space
  and solid space but associates them with the solid space, so if (15,0,0)
  is open and (16,0,0) is solid, then the mesh will contain the boundary
  between them if x0 <= 16 and x1 > 16.

  Note that the mesh generator will access array elements 1 beyond the
  limits set in these parameters. For example, if you set the limits
  to be (0,0,0) and (16,16,16), then the generator will access all of
  the voxels between (-1,-1,-1) and (16,16,16), including (16,16,16).
  You may have to do pointer arithmetic to make it work.

  For example, caveview processes mesh chunks that are 32x32x16, but it
  does this using input buffers that are 34x34x18.

  The lower limits are x0 >= 0, y0 >= 0, and z0 >= 0.

  The upper limits are mode dependent, but all the current methods are
  limited to x1 < 127, y1 < 127, z1 < 255. Note that these are not
  powers of two; if you want to use power-of-two chunks (to make
  it efficient to decide which chunk a coordinate falls in), you're
  limited to at most x1=64, y1=64, z1=128. For classic Minecraft-style
  worlds with limited vertical extent, I recommend using a single
  chunk for the entire height, which limits the height to 255 blocks
  (one less than Minecraft), and only chunk the map in X & Y.

  </details>

  **Implementation in header:** [stb_voxel_render.h:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3492) · [LMX adapter: image.lm2:79005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79005)

  Source: [stb_voxel_render.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-416) · [LMX adapter: image.lm2:79005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79005) · [stb_voxel_render.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-446) · [LMX adapter: image.lm2:79005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79005)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_48c07bffc0480c33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_reset_buffers`](../../docs/core_catalog/bindings/image.lm2#L79040)

  Returns the 'transform' data for the shader uniforms.

  **Call shape [`stbvox_reset_buffers`](../../docs/core_catalog/bindings/image.lm2#L79040):**

  ```lm2
  image\stb\stbvox_reset_buffers(input_mm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the 'transform' data for the shader uniforms. It is your job to set this to the shader before drawing the mesh. It is the only uniform that needs to change per-mesh. Note that it is not a 3x3 matrix, but rather a scale to decode fixed point numbers as floats, a translate from relative to global space, and a special translation for texture coordinate generation that avoids floating-point precision issues. @TODO: currently we add the global translation to the vertex, than multiply by modelview, but this means if camera location and vertex are far from the origin, we lose precision. Need to make a special modelview with the translation (or some of it) factored out to avoid this.

  </details>

  **Implementation in header:** [stb_voxel_render.h:3543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3543) · [LMX adapter: image.lm2:79025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79025)

  Source: [stb_voxel_render.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-493) · [LMX adapter: image.lm2:79025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79025) · [stb_voxel_render.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-505) · [LMX adapter: image.lm2:79025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79025)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_352cb68408eab05c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_set_buffer`](../../docs/core_catalog/bindings/image.lm2#L78717)

  Call this function to initialize a mesh-maker context structure used to build meshes. You should have one context per thread that's building meshes.

  **Call shape [`stbvox_set_buffer`](../../docs/core_catalog/bindings/image.lm2#L78717):**

  ```lm2
  image\stb\stbvox_set_buffer(input_mm input_mesh input_slot input_buffer input_len)
  ```

  **Implementation in header:** [stb_voxel_render.h:3552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3552) · [LMX adapter: image.lm2:78702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78702)

  Source: [stb_voxel_render.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-359) · [LMX adapter: image.lm2:78702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78702) · [stb_voxel_render.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-363) · [LMX adapter: image.lm2:78702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78702)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1ff5891f545ded51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_set_default_mesh`](../../docs/core_catalog/bindings/image.lm2#L78625)

  Returns how much of a given buffer will get used per quad. This allows you to choose correct relative sizes for each buffer, although the values are fixed based on the configuration you've selected at compile time, and the details are described in stbvox_set_buffer.

  **Call shape [`stbvox_set_default_mesh`](../../docs/core_catalog/bindings/image.lm2#L78625):**

  ```lm2
  image\stb\stbvox_set_default_mesh(input_mm input_mesh)
  ```

  **Implementation in header:** [stb_voxel_render.h:3567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3567) · [LMX adapter: image.lm2:78615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78615)

  Source: [stb_voxel_render.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-392) · [LMX adapter: image.lm2:78615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78615) · [stb_voxel_render.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-397) · [LMX adapter: image.lm2:78615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78615)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e807f3f0c7e7629b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_set_input_range`](../../docs/core_catalog/bindings/image.lm2#L78697)

  This sets the stride between successive elements of the 3D arrays in the stbvox_input_description. Z values are always stored consecutively. (The preferred coordinate system for stbvox is X right, Y forwards, Z up.)

  **Call shape [`stbvox_set_input_range`](../../docs/core_catalog/bindings/image.lm2#L78697):**

  ```lm2
  image\stb\stbvox_set_input_range(input_mm input_x0 input_y0 input_z0 input_x1 input_y1 input_z1)
  ```

  **Implementation in header:** [stb_voxel_render.h:3582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3582) · [LMX adapter: image.lm2:78678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78678)

  Source: [stb_voxel_render.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-411) · [LMX adapter: image.lm2:78678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78678) · [stb_voxel_render.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-415) · [LMX adapter: image.lm2:78678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78678)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8bb6498540afc200).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_set_input_stride`](../../docs/core_catalog/bindings/image.lm2#L78654)

  This function call returns a pointer to the stbvox_input_description part of stbvox_mesh_maker (which you should otherwise treat as opaque). You zero this structure, then fill out the relevant pointers to the data describing your voxel object/world.

  **Call shape [`stbvox_set_input_stride`](../../docs/core_catalog/bindings/image.lm2#L78654):**

  ```lm2
  image\stb\stbvox_set_input_stride(input_mm input_x_stride_in_elements input_y_stride_in_elements)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See further documentation at the description of stbvox_input_description below.

  </details>

  **Implementation in header:** [stb_voxel_render.h:3636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3636) · [LMX adapter: image.lm2:78642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78642)

  Source: [stb_voxel_render.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-403) · [LMX adapter: image.lm2:78642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78642) · [stb_voxel_render.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-410) · [LMX adapter: image.lm2:78642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78642)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5f1ff31e3abe52cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbvox_set_mesh_coordinates`](../../docs/core_catalog/bindings/image.lm2#L78673)

  Returns the number of quads in the mesh currently generated by mm. This is the sum of all consecutive stbvox_make_mesh runs appending to the same buffer. 'mesh' distinguishes between the multiple user meshes available via 'selector' or stbvox_set_default_mesh.

  **Call shape [`stbvox_set_mesh_coordinates`](../../docs/core_catalog/bindings/image.lm2#L78673):**

  ```lm2
  image\stb\stbvox_set_mesh_coordinates(input_mm input_x input_y input_z)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Typically you use this function when you're done building the mesh
  and want to record how to draw it.

  Note that there are no index buffers; the data stored in the buffers
  should be drawn as quads (e.g. with GL_QUAD); if your API does not
  support quads, you can create a single index buffer large enough to
  draw your largest vertex buffer, and reuse it for every rendering.
  (Note that if you use 32-bit indices, you'll use 24 bytes of bandwidth
  per quad, more than the 20 bytes for the vertex/face mesh data.)

  </details>

  **Implementation in header:** [stb_voxel_render.h:3629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3629) · [LMX adapter: image.lm2:78659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78659)

  Source: [stb_voxel_render.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-465) · [LMX adapter: image.lm2:78659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78659) · [stb_voxel_render.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-480) · [LMX adapter: image.lm2:78659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78659)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_7a680001d3816fa5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

<a id="family-tiles-editor"></a>
### Tile-map editing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tm`, `map_x`, `map_y`, `map_layers`, `max_x`, `max_y`, `max_tiles` | Editor map, dimensions, layers and tile-set capacity. |
| `x`, `y`, `destx`, `desty`, `tile`, `id`, `layer`, `layermask`, `n`, `category`, `layername`, `val` | Cell coordinates, tile, layer and the property being changed. |
| `sdl_event`, `act`, `down`, `left`, `right`, `shifted`, `scrollkey`, `vscroll` | Input event, editor action and keyboard/button state. |
| `x0`, `y0`, `x1`, `y1`, `xoffset`, `yoffset`, `xscale`, `yscale`, `spacing_x`, `spacing_y`, `palette_spacing_x`, `palette_spacing_y` | Display region, offsets, scale and tile spacing in the map and palette. |
| `time_in_seconds_since_last_frame` | Elapsed seconds since the previous frame. |

- [`image\stbte_action`](../../docs/core_catalog/bindings/image.lm2#L78306)

  **Call shape [`stbte_action`](../../docs/core_catalog/bindings/image.lm2#L78306):**

  ```lm2
  image\stb\stbte_action(input_tm input_act)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:4083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-4083) · [LMX adapter: image.lm2:78300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78300)

  Source: [stb_tilemap_editor.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-438) · [LMX adapter: image.lm2:78300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78300) · [stb_tilemap_editor.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-438) · [LMX adapter: image.lm2:78300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_715d3351c35f2904).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_clear_map`](../../docs/core_catalog/bindings/image.lm2#L78994)

  set the dimensions of the level, overrides previous stbte_create_map() values or anything the user has changed

  **Call shape [`stbte_clear_map`](../../docs/core_catalog/bindings/image.lm2#L78994):**

  ```lm2
  image\stb\stbte_clear_map(input_tm)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1213) · [LMX adapter: image.lm2:78989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78989)

  Source: [stb_tilemap_editor.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-467) · [LMX adapter: image.lm2:78989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78989) · [stb_tilemap_editor.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-470) · [LMX adapter: image.lm2:78989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_dabac9fe3dccbdce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_create_map`](../../docs/core_catalog/bindings/image.lm2#L76647)

  /////

  **Call shape [`stbte_create_map`](../../docs/core_catalog/bindings/image.lm2#L76647):**

  ```lm2
  image\stb\stbte_create_map(input_map_x input_map_y input_map_layers input_spacing_x input_spacing_y input_max_tiles)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  creation

  </details>

  **Implementation in header:** [stb_tilemap_editor.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1007) · [LMX adapter: image.lm2:76631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76631)

  Source: [stb_tilemap_editor.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-362) · [LMX adapter: image.lm2:76631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76631) · [stb_tilemap_editor.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-367) · [LMX adapter: image.lm2:76631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76631)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_511292a4e83e5d18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_define_tile`](../../docs/core_catalog/bindings/image.lm2#L78565)

  create an editable tilemap map_x : dimensions of map horizontally (user can change this in editor), <= STBTE_MAX_TILEMAP_X map_y : dimensions of map vertically (user can change this in editor) <= STBTE_MAX_TILEMAP_Y map_layers : number of layers to use (fixed), <= STBTE_MAX_LAYERS spacing_x : initial horizontal distance between left edges of map tiles in stb_tilemap_editor pixels spacing_y : initial vertical distance between top edges of map tiles in stb_tilemap_editor pixels max_tiles : maximum number of tiles that can defined

  **Call shape [`stbte_define_tile`](../../docs/core_catalog/bindings/image.lm2#L78565):**

  ```lm2
  image\stb\stbte_define_tile(input_tm input_id input_layermask input_category)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If insufficient memory, returns NULL

  </details>

  **Implementation in header:** [stb_tilemap_editor.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1102) · [LMX adapter: image.lm2:78551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78551)

  Source: [stb_tilemap_editor.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-368) · [LMX adapter: image.lm2:78551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78551) · [stb_tilemap_editor.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-378) · [LMX adapter: image.lm2:78551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78551)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4fb3a4259d2c5406).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_draw`](../../docs/core_catalog/bindings/image.lm2#L79000)

  call this once to set the size; if you resize, call it again

  **Call shape [`stbte_draw`](../../docs/core_catalog/bindings/image.lm2#L79000):**

  ```lm2
  image\stb\stbte_draw(input_tm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  //////

  every frame

  </details>

  **Implementation in header:** [stb_tilemap_editor.h:4053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-4053) · [LMX adapter: image.lm2:78989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78989)

  Source: [stb_tilemap_editor.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-388) · [LMX adapter: image.lm2:78989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78989) · [stb_tilemap_editor.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-396) · [LMX adapter: image.lm2:78989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_806236b1268dae8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_get_dimensions`](../../docs/core_catalog/bindings/image.lm2#L78534)

  /////////////

  **Call shape [`stbte_get_dimensions`](../../docs/core_catalog/bindings/image.lm2#L78534):**

  ```lm2
  image\stb\stbte_get_dimensions(input_tm input_max_x input_max_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  save/load

  There is no editor file format. You have to save and load the data yourself
  through the following functions. You can also use these functions to get the
  data to generate game-formatted levels directly. (But make sure you save
  first! You may also want to autosave to a temp file periodically, etc etc.)

  </details>

  **Implementation in header:** [stb_tilemap_editor.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1135) · [LMX adapter: image.lm2:78525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78525)

  Source: [stb_tilemap_editor.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-440) · [LMX adapter: image.lm2:78525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78525) · [stb_tilemap_editor.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-451) · [LMX adapter: image.lm2:78525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78525)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a7605ed409c7cf0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_get_link`](../../docs/core_catalog/bindings/image.lm2#L78520)

  get the property array associated with the tile at x,y. this is an array of floats that is STBTE_MAX_PROPERTIES in length; you have to interpret the slots according to the semantics you've chosen

  **Call shape [`stbte_get_link`](../../docs/core_catalog/bindings/image.lm2#L78520):**

  ```lm2
  image\stb\stbte_get_link(input_tm input_x input_y input_destx input_desty)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1157) · [LMX adapter: image.lm2:78506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78506)

  Source: [stb_tilemap_editor.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-459) · [LMX adapter: image.lm2:78506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78506) · [stb_tilemap_editor.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-463) · [LMX adapter: image.lm2:78506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78506)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_af3317934b98a7f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_get_properties`](../../docs/core_catalog/bindings/image.lm2#L78362)

  returns an array of shorts that is 'map_layers' in length. each short is either one of the tile_id values from define_tile, or STBTE_EMPTY.

  **Call shape [`stbte_get_properties`](../../docs/core_catalog/bindings/image.lm2#L78362):**

  ```lm2
  image\stb\stbte_get_properties(input_tm input_x input_y)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1149) · [LMX adapter: image.lm2:78351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78351)

  Source: [stb_tilemap_editor.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-455) · [LMX adapter: image.lm2:78351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78351) · [stb_tilemap_editor.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-458) · [LMX adapter: image.lm2:78351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78351)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4a0d48d8520c0ff9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_get_tile`](../../docs/core_catalog/bindings/image.lm2#L78376)

  get the dimensions of the level, since the user can change them

  **Call shape [`stbte_get_tile`](../../docs/core_catalog/bindings/image.lm2#L78376):**

  ```lm2
  image\stb\stbte_get_tile(input_tm input_x input_y)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1141) · [LMX adapter: image.lm2:78366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78366)

  Source: [stb_tilemap_editor.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-452) · [LMX adapter: image.lm2:78366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78366) · [stb_tilemap_editor.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-454) · [LMX adapter: image.lm2:78366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78366)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2c4cadb7c10b5f9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_mouse_button`](../../docs/core_catalog/bindings/image.lm2#L78482)

  **Call shape [`stbte_mouse_button`](../../docs/core_catalog/bindings/image.lm2#L78482):**

  ```lm2
  image\stb\stbte_mouse_button(input_tm input_x input_y input_right input_down input_shifted input_scrollkey)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:4067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-4067) · [LMX adapter: image.lm2:78466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78466)

  Source: [stb_tilemap_editor.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-411) · [LMX adapter: image.lm2:78466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78466) · [stb_tilemap_editor.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-411) · [LMX adapter: image.lm2:78466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78466)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5fc3b37f804d5b6f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_mouse_move`](../../docs/core_catalog/bindings/image.lm2#L78461)

  otherwise, hook these up explicitly:

  **Call shape [`stbte_mouse_move`](../../docs/core_catalog/bindings/image.lm2#L78461):**

  ```lm2
  image\stb\stbte_mouse_move(input_tm input_x input_y input_shifted input_scrollkey)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:4059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-4059) · [LMX adapter: image.lm2:78448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78448)

  Source: [stb_tilemap_editor.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-409) · [LMX adapter: image.lm2:78448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78448) · [stb_tilemap_editor.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-410) · [LMX adapter: image.lm2:78448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4d8c6aeb7b46cccf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_mouse_sdl`](../../docs/core_catalog/bindings/image.lm2#L78295)

  /////////

  **Call shape [`stbte_mouse_sdl`](../../docs/core_catalog/bindings/image.lm2#L78295):**

  ```lm2
  image\stb\stbte_mouse_sdl(input_tm input_sdl_event input_xscale input_yscale input_xoffset input_yoffset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  user input

  if you're using SDL, call the next function for SDL_MOUSEMOTION, SDL_MOUSEBUTTONDOWN, SDL_MOUSEBUTTONUP, SDL_MOUSEWHEEL;
  the transformation lets you scale from SDL mouse coords to stb_tilemap_editor coords

  </details>

  **Implementation in header:** [stb_tilemap_editor.h:4114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-4114) · [LMX adapter: image.lm2:78280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78280)

  Source: [stb_tilemap_editor.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-400) · [LMX adapter: image.lm2:78280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78280) · [stb_tilemap_editor.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-407) · [LMX adapter: image.lm2:78280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78280)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f6f9ee0790aaa186).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_mouse_wheel`](../../docs/core_catalog/bindings/image.lm2#L78391)

  **Call shape [`stbte_mouse_wheel`](../../docs/core_catalog/bindings/image.lm2#L78391):**

  ```lm2
  image\stb\stbte_mouse_wheel(input_tm input_x input_y input_vscroll)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-4078) · [LMX adapter: image.lm2:78381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78381)

  Source: [stb_tilemap_editor.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-412) · [LMX adapter: image.lm2:78381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78381) · [stb_tilemap_editor.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-412) · [LMX adapter: image.lm2:78381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78381)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6d06964fb6fff5d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_set_background_tile`](../../docs/core_catalog/bindings/image.lm2#L78546)

  set a link going from x,y to destx,desty. to force no link, use destx=desty=-1

  **Call shape [`stbte_set_background_tile`](../../docs/core_catalog/bindings/image.lm2#L78546):**

  ```lm2
  image\stb\stbte_set_background_tile(input_tm input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  /////

  optional

  </details>

  **Implementation in header:** [stb_tilemap_editor.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1067) · [LMX adapter: image.lm2:78539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78539)

  Source: [stb_tilemap_editor.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-481) · [LMX adapter: image.lm2:78539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78539) · [stb_tilemap_editor.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-489) · [LMX adapter: image.lm2:78539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78539)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9588c99fd0c14ae8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_set_dimensions`](../../docs/core_catalog/bindings/image.lm2#L78347)

  returns an array of map_layers shorts. each short is either one of the tile_id values from define_tile, or STBTE_EMPTY

  **Call shape [`stbte_set_dimensions`](../../docs/core_catalog/bindings/image.lm2#L78347):**

  ```lm2
  image\stb\stbte_set_dimensions(input_tm input_max_x input_max_y)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1203) · [LMX adapter: image.lm2:78337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78337)

  Source: [stb_tilemap_editor.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1200) · [LMX adapter: image.lm2:78337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78337) · [stb_tilemap_editor.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-466) · [LMX adapter: image.lm2:78337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78337)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ec07c5eec417aa7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_set_display`](../../docs/core_catalog/bindings/image.lm2#L76715)

  call this repeatedly for each tile to install the tile definitions into the editable tilemap tm : tilemap created by stbte_create_map id : unique identifier for each tile, 0 <= id < 32768 layermask : bitmask of which layers tile is allowed on: 1 = layer 0, 255 = layers 0..7 (note that onscreen, the editor numbers the layers from 1 not 0) layer 0 is the furthest back, layer 1 is just in front of layer 0, etc category : which category this tile is grouped in

  **Call shape [`stbte_set_display`](../../docs/core_catalog/bindings/image.lm2#L76715):**

  ```lm2
  image\stb\stbte_set_display(input_x0 input_y0 input_x1 input_y1)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1094) · [LMX adapter: image.lm2:76701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76701)

  Source: [stb_tilemap_editor.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-379) · [LMX adapter: image.lm2:76701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76701) · [stb_tilemap_editor.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-387) · [LMX adapter: image.lm2:76701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76701)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4df59943f9f126f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_set_layername`](../../docs/core_catalog/bindings/image.lm2#L78332)

  call this to set the spacing of map tiles and the spacing of palette tiles. if you rescale your display, call it again (e.g. you can implement map zooming yourself)

  **Call shape [`stbte_set_layername`](../../docs/core_catalog/bindings/image.lm2#L78332):**

  ```lm2
  image\stb\stbte_set_layername(input_tm input_layer input_layername)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1123) · [LMX adapter: image.lm2:78322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78322)

  Source: [stb_tilemap_editor.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-498) · [LMX adapter: image.lm2:78322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78322) · [stb_tilemap_editor.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-501) · [LMX adapter: image.lm2:78322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78322)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_d7c89bc5cab91b33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_set_link`](../../docs/core_catalog/bindings/image.lm2#L78444)

  set the value of the n'th slot of the tile at x,y

  **Call shape [`stbte_set_link`](../../docs/core_catalog/bindings/image.lm2#L78444):**

  ```lm2
  image\stb\stbte_set_link(input_tm input_x input_y input_destx input_desty)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1190) · [LMX adapter: image.lm2:78431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78431)

  Source: [stb_tilemap_editor.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-478) · [LMX adapter: image.lm2:78431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78431) · [stb_tilemap_editor.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-480) · [LMX adapter: image.lm2:78431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78431)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1191b307ec9adde5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_set_property`](../../docs/core_catalog/bindings/image.lm2#L78409)

  tile is your tile_id from define_tile, or STBTE_EMPTY

  **Call shape [`stbte_set_property`](../../docs/core_catalog/bindings/image.lm2#L78409):**

  ```lm2
  image\stb\stbte_set_property(input_tm input_x input_y input_n input_val)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1174) · [LMX adapter: image.lm2:78396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78396)

  Source: [stb_tilemap_editor.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-475) · [LMX adapter: image.lm2:78396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78396) · [stb_tilemap_editor.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-477) · [LMX adapter: image.lm2:78396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78396)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e09398c2769cea36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_set_sidewidths`](../../docs/core_catalog/bindings/image.lm2#L76627)

  selects the tile to fill the bottom layer with and used to clear bottom tiles to; should be same ID as

  **Call shape [`stbte_set_sidewidths`](../../docs/core_catalog/bindings/image.lm2#L76627):**

  ```lm2
  image\stb\stbte_set_sidewidths(input_left input_right)
  ```

  <a id="worked-capi_eeac7db476c9d225"></a>
  **LMX example · `stbte_set_sidewidths`**

  Call `stbte_set_sidewidths` only after a settings change.

  ```lm2
  if: settingsChanged
      image\stb\stbte_set_sidewidths(left right)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **Implementation in header:** [stb_tilemap_editor.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1088) · [LMX adapter: image.lm2:76620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76620)

  Source: [stb_tilemap_editor.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-490) · [LMX adapter: image.lm2:76620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76620) · [stb_tilemap_editor.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-493) · [LMX adapter: image.lm2:76620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76620)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_eeac7db476c9d225).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_set_spacing`](../../docs/core_catalog/bindings/image.lm2#L78427)

  call this once to set the left & right side widths. don't call it again since the user can change it

  **Call shape [`stbte_set_spacing`](../../docs/core_catalog/bindings/image.lm2#L78427):**

  ```lm2
  image\stb\stbte_set_spacing(input_tm input_spacing_x input_spacing_y input_palette_spacing_x input_palette_spacing_y)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1080) · [LMX adapter: image.lm2:78414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78414)

  Source: [stb_tilemap_editor.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-494) · [LMX adapter: image.lm2:78414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78414) · [stb_tilemap_editor.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-497) · [LMX adapter: image.lm2:78414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78414)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_05f69fb1070ac321).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_set_tile`](../../docs/core_catalog/bindings/image.lm2#L78501)

  clears the map, including the region outside the defined region, so if the user expands the map, they won't see garbage there

  **Call shape [`stbte_set_tile`](../../docs/core_catalog/bindings/image.lm2#L78501):**

  ```lm2
  image\stb\stbte_set_tile(input_tm input_x input_y input_layer input_tile)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1230) · [LMX adapter: image.lm2:78487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78487)

  Source: [stb_tilemap_editor.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-471) · [LMX adapter: image.lm2:78487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78487) · [stb_tilemap_editor.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-474) · [LMX adapter: image.lm2:78487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78487)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8b7857ec52df51c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbte_tick`](../../docs/core_catalog/bindings/image.lm2#L78317)

  **Call shape [`stbte_tick`](../../docs/core_catalog/bindings/image.lm2#L78317):**

  ```lm2
  image\stb\stbte_tick(input_tm input_time_in_seconds_since_last_frame)
  ```

  **Implementation in header:** [stb_tilemap_editor.h:4106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-4106) · [LMX adapter: image.lm2:78311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78311)

  Source: [stb_tilemap_editor.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-398) · [LMX adapter: image.lm2:78311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78311) · [stb_tilemap_editor.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-398) · [LMX adapter: image.lm2:78311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78311)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a6f92922be9c6daf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

[All operator groups](../operators.en.md) · [Images](image.en.md)
