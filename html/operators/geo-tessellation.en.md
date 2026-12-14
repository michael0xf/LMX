# Tessellation

Tessellation — the libtess2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `geo\tessellation`.

Tessellation turns contours into vertices and element indexes. Create a tessellator, add contours, choose the winding rule and output type, then read the vertex and element arrays before releasing the object.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libtess2 | [Help](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#example) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L5450) | Polygon tessellation produces vertices and element indices for contours under a selected winding rule. |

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

- [`geo\tessellation\tessAddContour`](../../docs/core_catalog/bindings/geo.lm2#L5528)

  tessAddContour() - Adds a contour to be tesselated. The type of the vertex coordinates is assumed to be TESSreal. Parameters: tess - pointer to tesselator object. size - number of coordinates per vertex. Must be 2 or 3. pointer - pointer to the first coordinate of the first vertex in the array. stride - defines offset in bytes between consecutive vertices. count - number of vertices in contour.

  **Call shape [`tessAddContour`](../../docs/core_catalog/bindings/geo.lm2#L5528):**

  ```lm2
  geo\tessellation\libtess2\tessAddContour(input_tess input_size input_pointer input_stride input_count)
  ```

  **C implementation:** [tess.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-927)

  Source: [tesselator.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-200) · [LMX adapter: geo.lm2:5513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5513) · [tesselator.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-208) · [LMX adapter: geo.lm2:5513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5513)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_978eb2430789b8f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:208 (libtess2: tessAddContour)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-208) · [LMX adapter: geo.lm2:5513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5513)

- [`geo\tessellation\tessDeleteTess`](../../docs/core_catalog/bindings/geo.lm2#L5649)

  tessDeleteTess() - Deletes a tesselator. Parameters: tess - pointer to tesselator object to be deleted.

  **Call shape [`tessDeleteTess`](../../docs/core_catalog/bindings/geo.lm2#L5649):**

  ```lm2
  geo\tessellation\libtess2\tessDeleteTess(input_tess)
  ```

  **C implementation:** [tess.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-665)

  Source: [tesselator.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-195) · [LMX adapter: geo.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5644) · [tesselator.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-198) · [LMX adapter: geo.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5644)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_5e43d201f0e80eea).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:198 (libtess2: tessDeleteTess)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-198) · [LMX adapter: geo.lm2:5644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5644)

- [`geo\tessellation\tessGetElementCount`](../../docs/core_catalog/bindings/geo.lm2#L5602)

  tessGetElementCount() - Returns number of elements in the the tesselated output.

  **Call shape [`tessGetElementCount`](../../docs/core_catalog/bindings/geo.lm2#L5602):**

  ```lm2
  geo\tessellation\libtess2\tessGetElementCount(input_tess)
  ```

  **C implementation:** [tess.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1119)

  Source: [tesselator.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-241) · [LMX adapter: geo.lm2:5595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5595) · [tesselator.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-242) · [LMX adapter: geo.lm2:5595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5595)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_91d3e09bf582cb8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:242 (libtess2: tessGetElementCount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-242) · [LMX adapter: geo.lm2:5595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5595)

- [`geo\tessellation\tessGetElements`](../../docs/core_catalog/bindings/geo.lm2#L5620)

  tessGetElements() - Returns pointer to the first element.

  **Call shape [`tessGetElements`](../../docs/core_catalog/bindings/geo.lm2#L5620):**

  ```lm2
  geo\tessellation\libtess2\tessGetElements(input_tess)
  ```

  **C implementation:** [tess.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1124)

  Source: [tesselator.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-244) · [LMX adapter: geo.lm2:5613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5613) · [tesselator.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-245) · [LMX adapter: geo.lm2:5613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5613)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_79947d17440aa25a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:245 (libtess2: tessGetElements)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-245) · [LMX adapter: geo.lm2:5613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5613)

- [`geo\tessellation\tessGetStatus`](../../docs/core_catalog/bindings/geo.lm2#L5591)

  Return the success or failure status. If tessTesselate fails (or will fail, e.g. after invalid data is passed to tessAddContour), this can indicate more specifically why. It can also be checked after tessAddContour to see whether to bail out early.

  **Call shape [`tessGetStatus`](../../docs/core_catalog/bindings/geo.lm2#L5591):**

  ```lm2
  geo\tessellation\libtess2\tessGetStatus(input_tess)
  ```

  **C implementation:** [tess.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1129)

  Source: [tesselator.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-253) · [LMX adapter: geo.lm2:5582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5582) · [tesselator.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-257) · [LMX adapter: geo.lm2:5582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5582)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_491fe1e976dbd214).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:257 (libtess2: tessGetStatus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-257) · [LMX adapter: geo.lm2:5582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5582)

- [`geo\tessellation\tessGetVertexCount`](../../docs/core_catalog/bindings/geo.lm2#L5609)

  tessGetVertexCount() - Returns number of vertices in the tesselated output.

  **Call shape [`tessGetVertexCount`](../../docs/core_catalog/bindings/geo.lm2#L5609):**

  ```lm2
  geo\tessellation\libtess2\tessGetVertexCount(input_tess)
  ```

  <a id="worked-capi_26428dc780dcabde"></a>
  **LMX example · `tessGetVertexCount`**

  Compare the result of `tessGetVertexCount` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := geo\tessellation\libtess2\tessGetVertexCount(tess)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [tess.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1104)

  Source: [tesselator.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-229) · [LMX adapter: geo.lm2:5595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5595) · [tesselator.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-230) · [LMX adapter: geo.lm2:5595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5595)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_26428dc780dcabde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:230 (libtess2: tessGetVertexCount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-230) · [LMX adapter: geo.lm2:5595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5595)

- [`geo\tessellation\tessGetVertexIndices`](../../docs/core_catalog/bindings/geo.lm2#L5629)

  tessGetVertexIndices() - Returns pointer to first vertex index. Vertex indices can be used to map the generated vertices to the original vertices. Every point added using tessAddContour() will get a new index starting at 0. New vertices generated at the intersections of segments are assigned value TESS_UNDEF.

  **Call shape [`tessGetVertexIndices`](../../docs/core_catalog/bindings/geo.lm2#L5629):**

  ```lm2
  geo\tessellation\libtess2\tessGetVertexIndices(input_tess)
  ```

  **C implementation:** [tess.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1114)

  Source: [tesselator.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-235) · [LMX adapter: geo.lm2:5613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5613) · [tesselator.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-239) · [LMX adapter: geo.lm2:5613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5613)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_23b1ed6ae05fe9de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:239 (libtess2: tessGetVertexIndices)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-239) · [LMX adapter: geo.lm2:5613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5613)

- [`geo\tessellation\tessGetVertices`](../../docs/core_catalog/bindings/geo.lm2#L5640)

  tessGetVertices() - Returns pointer to first coordinate of first vertex.

  **Call shape [`tessGetVertices`](../../docs/core_catalog/bindings/geo.lm2#L5640):**

  ```lm2
  geo\tessellation\libtess2\tessGetVertices(input_tess)
  ```

  **C implementation:** [tess.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1109)

  Source: [tesselator.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-232) · [LMX adapter: geo.lm2:5633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5633) · [tesselator.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-233) · [LMX adapter: geo.lm2:5633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5633)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_837d0492d29616a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:233 (libtess2: tessGetVertices)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-233) · [LMX adapter: geo.lm2:5633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5633)

- [`geo\tessellation\tessNewTess`](../../docs/core_catalog/bindings/geo.lm2#L5577)

  Example use:

  **Result:** new tesselator object.

  **Call shape [`tessNewTess`](../../docs/core_catalog/bindings/geo.lm2#L5577):**

  ```lm2
  geo\tessellation\libtess2\tessNewTess(input_alloc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  tessNewTess() - Creates a new tesselator.
  Use tessDeleteTess() to delete the tesselator.
  Parameters:
  alloc - pointer to a filled TESSalloc struct or NULL to use default malloc based allocator.

  </details>

  **C implementation:** [tess.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-601)

  Source: [tesselator.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-180) · [LMX adapter: geo.lm2:5570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5570) · [tesselator.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-193) · [LMX adapter: geo.lm2:5570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5570)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_0523c7767eee8e2b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:193 (libtess2: tessNewTess)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-193) · [LMX adapter: geo.lm2:5570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5570)

- [`geo\tessellation\tessSetOption`](../../docs/core_catalog/bindings/geo.lm2#L5543)

  tessSetOption() - Toggles optional tessellation parameters Parameters: option - one of TessOption value - 1 if enabled, 0 if disabled.

  **Call shape [`tessSetOption`](../../docs/core_catalog/bindings/geo.lm2#L5543):**

  ```lm2
  geo\tessellation\libtess2\tessSetOption(input_tess input_option input_value)
  ```

  **C implementation:** [tess.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-999)

  Source: [tesselator.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-210) · [LMX adapter: geo.lm2:5533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5533) · [tesselator.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-214) · [LMX adapter: geo.lm2:5533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5533)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_62ed488404da0ee2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:214 (libtess2: tessSetOption)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-214) · [LMX adapter: geo.lm2:5533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5533)

- [`geo\tessellation\tessTesselate`](../../docs/core_catalog/bindings/geo.lm2#L5565)

  tessTesselate() - tesselate contours. Parameters: tess - pointer to tesselator object. windingRule - winding rules used for tesselation, must be one of TessWindingRule. elementType - defines the tesselation result element type, must be one of TessElementType. polySize - defines maximum vertices per polygons if output is polygons. vertexSize - defines the number of coordinates in tesselation result vertex, must be 2 or 3. normal - defines the normal of the input contours, of null the normal is calculated automatically.

  **Result:** 1 if succeed, 0 if failed (tessGetStatus can be used after to get a more
  specific failure status)

  **Call shape [`tessTesselate`](../../docs/core_catalog/bindings/geo.lm2#L5565):**

  ```lm2
  geo\tessellation\libtess2\tessTesselate(input_tess input_windingRule input_elementType input_polySize input_vertexSize input_normal)
  ```

  **C implementation:** [tess.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1013)

  Source: [tesselator.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-216) · [LMX adapter: geo.lm2:5548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5548) · [tesselator.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-227) · [LMX adapter: geo.lm2:5548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5548)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_c8e1f5868b0f5b0f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:227 (libtess2: tessTesselate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-227) · [LMX adapter: geo.lm2:5548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5548)

  <a id="scenario-more_science_square_triangulation"></a>
  **Triangulating a square**

  Pass the contour of a square of area 4 to the tessellator and request triangles. Tessellation converts a contour into simple faces for rendering or calculation.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"
  include: "../bindings/extensions/text_hash_extra_libtess2.lm2"

  SquareTriangulation:
      return: int
      run:
          [8]float: contour := [0, 0, 2, 0, 2, 2, 0, 2]
          @geo\tessellation\libtess2\TESStesselator: tess := geo\tessellation\tessNewTess(0)
          Standard\assert(tess != 0)
          geo\tessellation\tessAddContour(tess 2 @contour[0] 2 * sizeof(float) 4)
          Standard\assert(geo\tessellation\tessTesselate(tess LibTess2Native\oddWinding() LibTess2Native\polygonElements() 3 2 0))
          int: count := geo\tessellation\tessGetElementCount(tess)
          Standard\assert(count = 2)
          const: @float: vertices := geo\tessellation\tessGetVertices(tess)
          const: @int: indices := geo\tessellation\tessGetElements(tess)
          double: area := 0
          int: i := 0
          while: i < count
              int:
                  a := indices[3 * i]
                  b := indices[3 * i + 1]
                  third := indices[3 * i + 2]
              Standard\assert(a != LibTess2Native\undefinedIndex() && b != LibTess2Native\undefinedIndex() && third != LibTess2Native\undefinedIndex())
              double:
                  ux := vertices[2 * b] - vertices[2 * a]
                  uy := vertices[2 * b + 1] - vertices[2 * a + 1]
                  vx := vertices[2 * third] - vertices[2 * a]
                  vy := vertices[2 * third + 1] - vertices[2 * a + 1]
              area := area + 0.5 * math.fabs(ux * vy - uy * vx)
              i := i + 1
          Standard\assert(math.fabs(area - 4) < 1e-6)
          geo\tessellation\tessDeleteTess(tess)
          Standard\puts("square triangulation = 2 triangles; total area = 4")
          return: 0
  ```

  The output contains two triangles. Compute their areas independently from their vertices and verify that the total is 4, then free the tessellator.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_triangulation.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_triangulation.lm3&lang=en&ref=main#line-1)

<a id="example-capi_91d3e09bf582cb8b"></a>
### LMX example · `tessGetElementCount`

Supply the contour (0, 0), (1, 0), (0, 1). Use `tessTesselate` to make three-vertex polygons and query the output count after success.

```lm2
TriangleCount:
    @geo\tessellation\libtess2\TESStesselator: mesh
    return: int
    run:
        return: geo\tessellation\libtess2\tessGetElementCount(mesh)
```

The contour is already triangular. Three vertices produce one element.

[`tessGetElementCount`](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_91d3e09bf582cb8b) · [Reference inputs](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2#L54) · [Call check](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2#L68)

**Practical examples**

- [Triangulating a square](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#scenario-more_science_square_triangulation)
