# Tessellation

Tessellation — the libtess2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `geo\tessellation`.

Tessellation turns contours into vertices and element indexes. Create a tessellator, add contours, choose the winding rule and output type, then read the vertex and element arrays before releasing the object.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libtess2 | [Help](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L5474) | Polygon tessellation produces vertices and element indices for contours under a selected winding rule. |

<a id="purpose-projection"></a>
## Contours and tessellation output

`tessAddContour` accepts one contour, `tessTesselate` constructs the result, and `tessGetVertices` and `tessGetElements` expose its arrays. The selected tessellation type determines the element layout.

| Arguments | Meaning and use |
| --- | --- |
| `tess`, `alloc` | Tessellator state and optional allocation callbacks. |
| `pointer`, `size`, `stride`, `count` | Input contour vertices: `size` is 2 or 3 coordinates per vertex, `stride` is bytes between vertices and `count` is vertex count. |
| `windingRule`, `elementType`, `polySize` | Winding rule, output type and maximum output-polygon vertex count. |
| `vertexSize`, `normal` | Output vertex coordinate count (2/3) and plane normal; a null pointer requests normal calculation. |
| `option`, `value` | Algorithm option and 0/1 to disable/enable it. |

- [`geo\tessellation\tessAddContour`](../../docs/core_catalog/bindings/geo.lm2#L5543)

  tessAddContour() - Adds a contour to be tesselated. The type of the vertex coordinates is assumed to be TESSreal. Parameters: tess - pointer to tesselator object. size - number of coordinates per vertex. Must be 2 or 3. pointer - pointer to the first coordinate of the first vertex in the array. stride - defines offset in bytes between consecutive vertices. count - number of vertices in contour.

  **Call shape [`tessAddContour`](../../docs/core_catalog/bindings/geo.lm2#L5543):**

  ```lm2
  geo\tessellation\libtess2\tessAddContour(input_tess input_size input_pointer input_stride input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tess.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-927)

  Source: [tesselator.h:200](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L200) · [tesselator.h:208](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_978eb2430789b8f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessAddContour](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L208)

- [`geo\tessellation\tessDeleteTess`](../../docs/core_catalog/bindings/geo.lm2#L5661)

  tessDeleteTess() - Deletes a tesselator. Parameters: tess - pointer to tesselator object to be deleted.

  **Call shape [`tessDeleteTess`](../../docs/core_catalog/bindings/geo.lm2#L5661):**

  ```lm2
  geo\tessellation\libtess2\tessDeleteTess(input_tess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tess.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-665)

  Source: [tesselator.h:195](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L195) · [tesselator.h:198](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_5e43d201f0e80eea).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessDeleteTess](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L198)

- [`geo\tessellation\tessGetElementCount`](../../docs/core_catalog/bindings/geo.lm2#L5618)

  tessGetElementCount() - Returns number of elements in the the tesselated output.

  **Call shape [`tessGetElementCount`](../../docs/core_catalog/bindings/geo.lm2#L5618):**

  ```lm2
  geo\tessellation\libtess2\tessGetElementCount(input_tess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tess.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1119)

  Source: [tesselator.h:241](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L241) · [tesselator.h:242](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_91d3e09bf582cb8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetElementCount](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L242)

- [`geo\tessellation\tessGetElements`](../../docs/core_catalog/bindings/geo.lm2#L5634)

  tessGetElements() - Returns pointer to the first element.

  **Call shape [`tessGetElements`](../../docs/core_catalog/bindings/geo.lm2#L5634):**

  ```lm2
  geo\tessellation\libtess2\tessGetElements(input_tess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tess.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1124)

  Source: [tesselator.h:244](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L244) · [tesselator.h:245](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_79947d17440aa25a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetElements](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L245)

- [`geo\tessellation\tessGetStatus`](../../docs/core_catalog/bindings/geo.lm2#L5608)

  Return the success or failure status. If tessTesselate fails (or will fail, e.g. after invalid data is passed to tessAddContour), this can indicate more specifically why. It can also be checked after tessAddContour to see whether to bail out early.

  **Call shape [`tessGetStatus`](../../docs/core_catalog/bindings/geo.lm2#L5608):**

  ```lm2
  geo\tessellation\libtess2\tessGetStatus(input_tess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tess.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1129)

  Source: [tesselator.h:253](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L253) · [tesselator.h:257](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_491fe1e976dbd214).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetStatus](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L257)

- [`geo\tessellation\tessGetVertexCount`](../../docs/core_catalog/bindings/geo.lm2#L5624)

  tessGetVertexCount() - Returns number of vertices in the tesselated output.

  **Call shape [`tessGetVertexCount`](../../docs/core_catalog/bindings/geo.lm2#L5624):**

  ```lm2
  geo\tessellation\libtess2\tessGetVertexCount(input_tess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tess.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1104)

  Source: [tesselator.h:229](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L229) · [tesselator.h:230](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_26428dc780dcabde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetVertexCount](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L230)

- [`geo\tessellation\tessGetVertexIndices`](../../docs/core_catalog/bindings/geo.lm2#L5642)

  tessGetVertexIndices() - Returns pointer to first vertex index. Vertex indices can be used to map the generated vertices to the original vertices. Every point added using tessAddContour() will get a new index starting at 0. New vertices generated at the intersections of segments are assigned value TESS_UNDEF.

  **Call shape [`tessGetVertexIndices`](../../docs/core_catalog/bindings/geo.lm2#L5642):**

  ```lm2
  geo\tessellation\libtess2\tessGetVertexIndices(input_tess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tess.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1114)

  Source: [tesselator.h:235](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L235) · [tesselator.h:239](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_23b1ed6ae05fe9de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetVertexIndices](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L239)

- [`geo\tessellation\tessGetVertices`](../../docs/core_catalog/bindings/geo.lm2#L5652)

  tessGetVertices() - Returns pointer to first coordinate of first vertex.

  **Call shape [`tessGetVertices`](../../docs/core_catalog/bindings/geo.lm2#L5652):**

  ```lm2
  geo\tessellation\libtess2\tessGetVertices(input_tess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tess.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1109)

  Source: [tesselator.h:232](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L232) · [tesselator.h:233](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_837d0492d29616a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetVertices](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L233)

- [`geo\tessellation\tessNewTess`](../../docs/core_catalog/bindings/geo.lm2#L5595)

  Example use:

  **Result:** new tesselator object.

  **Call shape [`tessNewTess`](../../docs/core_catalog/bindings/geo.lm2#L5595):**

  ```lm2
  geo\tessellation\libtess2\tessNewTess(input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tess.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-601)

  Source: [tesselator.h:180](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L180) · [tesselator.h:193](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_0523c7767eee8e2b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessNewTess](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L193)

- [`geo\tessellation\tessSetOption`](../../docs/core_catalog/bindings/geo.lm2#L5558)

  tessSetOption() - Toggles optional tessellation parameters Parameters: option - one of TessOption value - 1 if enabled, 0 if disabled.

  **Call shape [`tessSetOption`](../../docs/core_catalog/bindings/geo.lm2#L5558):**

  ```lm2
  geo\tessellation\libtess2\tessSetOption(input_tess input_option input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tess.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-999)

  Source: [tesselator.h:210](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L210) · [tesselator.h:214](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_62ed488404da0ee2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessSetOption](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L214)

- [`geo\tessellation\tessTesselate`](../../docs/core_catalog/bindings/geo.lm2#L5583)

  tessTesselate() - tesselate contours. Parameters: tess - pointer to tesselator object. windingRule - winding rules used for tesselation, must be one of TessWindingRule. elementType - defines the tesselation result element type, must be one of TessElementType. polySize - defines maximum vertices per polygons if output is polygons. vertexSize - defines the number of coordinates in tesselation result vertex, must be 2 or 3. normal - defines the normal of the input contours, of null the normal is calculated automatically.

  **Result:** 1 if succeed, 0 if failed (tessGetStatus can be used after to get a more
  specific failure status)

  **Call shape [`tessTesselate`](../../docs/core_catalog/bindings/geo.lm2#L5583):**

  ```lm2
  geo\tessellation\libtess2\tessTesselate(input_tess input_windingRule input_elementType input_polySize input_vertexSize input_normal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tess.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1013)

  Source: [tesselator.h:216](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L216) · [tesselator.h:227](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_c8e1f5868b0f5b0f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessTesselate](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L227)

<a id="example-capi_91d3e09bf582cb8b"></a>
### Call template: `geo\tessellation\tessGetElementCount`

Tessellate the triangle (0,0), (1,0), (0,1) and count one triangular element.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @geo\tessellation\libtess2\TESStesselator: tess
        return: int
        run:
            return: geo\tessellation\tessGetElementCount(tess)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `tess` | A live TESStesselator after tessAddContour with the three two-dimensional vertices and a successful tessTesselate using TESS_WINDING_ODD, TESS_POLYGONS, polySize=3 and vertexSize=2. |

Conditions of this example:

- Create the tessellator successfully and check tessTesselate returned 1 before reading output counts. Use the selected TESSreal layout and correct vertex stride.
- The tessellator owns generated vertex and index arrays. Keep it live while reading results and destroy it with tessDeleteTess.

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2#L48) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2#L61)

Test execution status: `NOT_RUN`.
