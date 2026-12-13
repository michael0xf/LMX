# text_hash_extra:libtess2 — method reference

Pinned source version: `1.0.3; pinned upstream commit`. License: SGI-B-2.0.

<a id="example"></a>
## LMX example · `tessGetElementCount`

Supply the contour (0, 0), (1, 0), (0, 1). Use `tessTesselate` to make three-vertex polygons and query the output count after success.

```lm2
TriangleCount:
    @geo\tessellation\libtess2\TESStesselator: mesh
    return: int
    run:
        return: geo\tessellation\libtess2\tessGetElementCount(mesh)
```

The contour is already triangular. Three vertices produce one element.

[`tessGetElementCount`](#method-capi_91d3e09bf582cb8b)

## Practical examples

- [Triangulating a square](#scenario-more_science_square_triangulation)

## Function examples

[`tessGetVertexCount`](#worked-capi_26428dc780dcabde)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_978eb2430789b8f5"></a>
## `tessAddContour`

tessAddContour() - Adds a contour to be tesselated. The type of the vertex coordinates is assumed to be TESSreal. Parameters: tess - pointer to tesselator object. size - number of coordinates per vertex. Must be 2 or 3. pointer - pointer to the first coordinate of the first vertex in the array. stride - defines offset in bytes between consecutive vertices. count - number of vertices in contour.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | pointer to tesselator object. |
| `size` | `int` | number of coordinates per vertex. Must be 2 or 3. |
| `pointer` | `const: @` | pointer to the first coordinate of the first vertex in the array. |
| `stride` | `int` | defines offset in bytes between consecutive vertices. |
| `count` | `int` | number of vertices in contour. |

```c
void tessAddContour ( TESStesselator * tess , int size , const void * pointer , int stride , int count )
```

**Native result:** `void`.

**Call shape [`tessAddContour`](../geo.lm2#L5528):**

```lm2
geo\tessellation\libtess2\tessAddContour(input_tess input_size input_pointer input_stride input_count)
```

**C implementation:** [tess.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-927)

Source: [tesselator.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-200) · [LMX adapter: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5513) · [tesselator.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-208) · [LMX adapter: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5513) · [tesselator.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-207) · [LMX adapter: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5513) · [tesselator.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-205) · [LMX adapter: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5513) · [tesselator.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-204) · [LMX adapter: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5513) · [tesselator.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-206) · [LMX adapter: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5513) · [tesselator.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-203) · [LMX adapter: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5513)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:208 (libtess2: tessAddContour)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-208) · [LMX adapter: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5513)


<a id="method-capi_5e43d201f0e80eea"></a>
## `tessDeleteTess`

tessDeleteTess() - Deletes a tesselator. Parameters: tess - pointer to tesselator object to be deleted.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | pointer to tesselator object to be deleted. |

```c
void tessDeleteTess ( TESStesselator * tess )
```

**Native result:** `void`.

**Call shape [`tessDeleteTess`](../geo.lm2#L5649):**

```lm2
geo\tessellation\libtess2\tessDeleteTess(input_tess)
```

**C implementation:** [tess.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-665)

Source: [tesselator.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-195) · [LMX adapter: geo.lm2:5644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5644) · [tesselator.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-198) · [LMX adapter: geo.lm2:5644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5644) · [tesselator.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-197) · [LMX adapter: geo.lm2:5644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5644)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:198 (libtess2: tessDeleteTess)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-198) · [LMX adapter: geo.lm2:5644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5644)


<a id="method-capi_91d3e09bf582cb8b"></a>
## `tessGetElementCount`

tessGetElementCount() - Returns number of elements in the the tesselated output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `int`.

```c
int tessGetElementCount ( TESStesselator * tess )
```

**Native result:** `int`.

**Call shape [`tessGetElementCount`](../geo.lm2#L5602):**

```lm2
geo\tessellation\libtess2\tessGetElementCount(input_tess)
```

**C implementation:** [tess.c:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1119)

Source: [tesselator.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-241) · [LMX adapter: geo.lm2:5595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5595) · [tesselator.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-242) · [LMX adapter: geo.lm2:5595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5595)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:242 (libtess2: tessGetElementCount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-242) · [LMX adapter: geo.lm2:5595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5595)


<a id="method-capi_79947d17440aa25a"></a>
## `tessGetElements`

tessGetElements() - Returns pointer to the first element.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `const: @TESSindex`.

```c
const TESSindex * tessGetElements ( TESStesselator * tess )
```

**Native result:** `const TESSindex *`.

**Call shape [`tessGetElements`](../geo.lm2#L5620):**

```lm2
geo\tessellation\libtess2\tessGetElements(input_tess)
```

**C implementation:** [tess.c:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1124)

Source: [tesselator.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-244) · [LMX adapter: geo.lm2:5613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5613) · [tesselator.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-245) · [LMX adapter: geo.lm2:5613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5613)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:245 (libtess2: tessGetElements)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-245) · [LMX adapter: geo.lm2:5613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5613)


<a id="method-capi_491fe1e976dbd214"></a>
## `tessGetStatus`

Return the success or failure status. If tessTesselate fails (or will fail, e.g. after invalid data is passed to tessAddContour), this can indicate more specifically why. It can also be checked after tessAddContour to see whether to bail out early.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `TESSstatus`.

```c
TESSstatus tessGetStatus ( TESStesselator * tess )
```

**Native result:** `TESSstatus`.

**Call shape [`tessGetStatus`](../geo.lm2#L5591):**

```lm2
geo\tessellation\libtess2\tessGetStatus(input_tess)
```

**C implementation:** [tess.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1129)

Source: [tesselator.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-253) · [LMX adapter: geo.lm2:5582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5582) · [tesselator.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-257) · [LMX adapter: geo.lm2:5582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5582)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:257 (libtess2: tessGetStatus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-257) · [LMX adapter: geo.lm2:5582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5582)


<a id="method-capi_26428dc780dcabde"></a>
## `tessGetVertexCount`

tessGetVertexCount() - Returns number of vertices in the tesselated output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `int`.

```c
int tessGetVertexCount ( TESStesselator * tess )
```

**Native result:** `int`.

**Call shape [`tessGetVertexCount`](../geo.lm2#L5609):**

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

**C implementation:** [tess.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1104)

Source: [tesselator.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-229) · [LMX adapter: geo.lm2:5595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5595) · [tesselator.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-230) · [LMX adapter: geo.lm2:5595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5595)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:230 (libtess2: tessGetVertexCount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-230) · [LMX adapter: geo.lm2:5595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5595)


<a id="method-capi_23b1ed6ae05fe9de"></a>
## `tessGetVertexIndices`

tessGetVertexIndices() - Returns pointer to first vertex index. Vertex indices can be used to map the generated vertices to the original vertices. Every point added using tessAddContour() will get a new index starting at 0. New vertices generated at the intersections of segments are assigned value TESS_UNDEF.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `const: @TESSindex`.

```c
const TESSindex * tessGetVertexIndices ( TESStesselator * tess )
```

**Native result:** `const TESSindex *`.

**Call shape [`tessGetVertexIndices`](../geo.lm2#L5629):**

```lm2
geo\tessellation\libtess2\tessGetVertexIndices(input_tess)
```

**C implementation:** [tess.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1114)

Source: [tesselator.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-235) · [LMX adapter: geo.lm2:5613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5613) · [tesselator.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-239) · [LMX adapter: geo.lm2:5613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5613)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:239 (libtess2: tessGetVertexIndices)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-239) · [LMX adapter: geo.lm2:5613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5613)


<a id="method-capi_837d0492d29616a5"></a>
## `tessGetVertices`

tessGetVertices() - Returns pointer to first coordinate of first vertex.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `const: @TESSreal`.

```c
const TESSreal * tessGetVertices ( TESStesselator * tess )
```

**Native result:** `const TESSreal *`.

**Call shape [`tessGetVertices`](../geo.lm2#L5640):**

```lm2
geo\tessellation\libtess2\tessGetVertices(input_tess)
```

**C implementation:** [tess.c:1109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1109)

Source: [tesselator.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-232) · [LMX adapter: geo.lm2:5633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5633) · [tesselator.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-233) · [LMX adapter: geo.lm2:5633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5633)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:233 (libtess2: tessGetVertices)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-233) · [LMX adapter: geo.lm2:5633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5633)


<a id="method-capi_0523c7767eee8e2b"></a>
## `tessNewTess`

Example use:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alloc` | `@TESSalloc` | pointer to a filled TESSalloc struct or NULL to use default malloc based allocator. |

**LMX result type:** `@TESStesselator`.

```c
TESStesselator * tessNewTess ( TESSalloc * alloc )
```

**Result:** new tesselator object.

**Call shape [`tessNewTess`](../geo.lm2#L5577):**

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

**C implementation:** [tess.c:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-601)

Source: [tesselator.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-180) · [LMX adapter: geo.lm2:5570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5570) · [tesselator.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-193) · [LMX adapter: geo.lm2:5570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5570) · [tesselator.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-190) · [LMX adapter: geo.lm2:5570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5570)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:193 (libtess2: tessNewTess)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-193) · [LMX adapter: geo.lm2:5570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5570)


<a id="method-capi_62ed488404da0ee2"></a>
## `tessSetOption`

tessSetOption() - Toggles optional tessellation parameters Parameters: option - one of TessOption value - 1 if enabled, 0 if disabled.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |
| `option` | `int` | one of TessOption |
| `value` | `int` | 1 if enabled, 0 if disabled. |

```c
void tessSetOption ( TESStesselator * tess , int option , int value )
```

**Native result:** `void`.

**Call shape [`tessSetOption`](../geo.lm2#L5543):**

```lm2
geo\tessellation\libtess2\tessSetOption(input_tess input_option input_value)
```

**C implementation:** [tess.c:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-999)

Source: [tesselator.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-210) · [LMX adapter: geo.lm2:5533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5533) · [tesselator.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-214) · [LMX adapter: geo.lm2:5533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5533) · [tesselator.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-212) · [LMX adapter: geo.lm2:5533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5533) · [tesselator.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-213) · [LMX adapter: geo.lm2:5533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5533)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:214 (libtess2: tessSetOption)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-214) · [LMX adapter: geo.lm2:5533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5533)


<a id="method-capi_c8e1f5868b0f5b0f"></a>
## `tessTesselate`

tessTesselate() - tesselate contours. Parameters: tess - pointer to tesselator object. windingRule - winding rules used for tesselation, must be one of TessWindingRule. elementType - defines the tesselation result element type, must be one of TessElementType. polySize - defines maximum vertices per polygons if output is polygons. vertexSize - defines the number of coordinates in tesselation result vertex, must be 2 or 3. normal - defines the normal of the input contours, of null the normal is calculated automatically.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | pointer to tesselator object. |
| `windingRule` | `int` | winding rules used for tesselation, must be one of TessWindingRule. |
| `elementType` | `int` | defines the tesselation result element type, must be one of TessElementType. |
| `polySize` | `int` | defines maximum vertices per polygons if output is polygons. |
| `vertexSize` | `int` | defines the number of coordinates in tesselation result vertex, must be 2 or 3. |
| `normal` | `const: @TESSreal` | defines the normal of the input contours, of null the normal is calculated automatically. |

**LMX result type:** `int`.

```c
int tessTesselate ( TESStesselator * tess , int windingRule , int elementType , int polySize , int vertexSize , const TESSreal * normal )
```

**Result:** 1 if succeed, 0 if failed (tessGetStatus can be used after to get a more
specific failure status)

**Call shape [`tessTesselate`](../geo.lm2#L5565):**

```lm2
geo\tessellation\libtess2\tessTesselate(input_tess input_windingRule input_elementType input_polySize input_vertexSize input_normal)
```

**C implementation:** [tess.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1013)

Source: [tesselator.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-216) · [LMX adapter: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5548) · [tesselator.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-227) · [LMX adapter: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5548) · [tesselator.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-220) · [LMX adapter: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5548) · [tesselator.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-223) · [LMX adapter: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5548) · [tesselator.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-221) · [LMX adapter: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5548) · [tesselator.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-218) · [LMX adapter: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5548) · [tesselator.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-222) · [LMX adapter: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5548) · [tesselator.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-219) · [LMX adapter: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5548)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [C source: tesselator.h:227 (libtess2: tessTesselate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=en#line-227) · [LMX adapter: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-5548)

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
            area := area + 0.5 * math\fabs(ux * vy - uy * vx)
            i := i + 1
        Standard\assert(math\fabs(area - 4) < 1e-6)
        geo\tessellation\tessDeleteTess(tess)
        Standard\puts("square triangulation = 2 triangles; total area = 4")
        return: 0
```

The output contains two triangles. Compute their areas independently from their vertices and verify that the total is 4, then free the tessellator.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_triangulation.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_triangulation.lm3&lang=en&ref=main#line-1)
