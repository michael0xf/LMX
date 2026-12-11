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
| `pointer` | `const_void_ptr` | pointer to the first coordinate of the first vertex in the array. |
| `stride` | `int` | defines offset in bytes between consecutive vertices. |
| `count` | `int` | number of vertices in contour. |

```c
void tessAddContour ( TESStesselator * tess , int size , const void * pointer , int stride , int count )
```

**Native result:** `void`.

**Call shape [`tessAddContour`](../geo.lm2#L5543):**

```lm2
geo\tessellation\libtess2\tessAddContour(input_tess input_size input_pointer input_stride input_count)
```

**C implementation:** [tess.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-927)

Source: [tesselator.h:200](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L200) · [tesselator.h:208](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L208) · [tesselator.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L207) · [tesselator.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L205) · [tesselator.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L204) · [tesselator.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L206) · [tesselator.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L203)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessAddContour](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L208)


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

**Call shape [`tessDeleteTess`](../geo.lm2#L5661):**

```lm2
geo\tessellation\libtess2\tessDeleteTess(input_tess)
```

**C implementation:** [tess.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-665)

Source: [tesselator.h:195](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L195) · [tesselator.h:198](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L198) · [tesselator.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L197)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessDeleteTess](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L198)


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

**Call shape [`tessGetElementCount`](../geo.lm2#L5618):**

```lm2
geo\tessellation\libtess2\tessGetElementCount(input_tess)
```

**C implementation:** [tess.c:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1119)

Source: [tesselator.h:241](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L241) · [tesselator.h:242](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L242)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetElementCount](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L242)


<a id="method-capi_79947d17440aa25a"></a>
## `tessGetElements`

tessGetElements() - Returns pointer to the first element.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `@const_TESSindex`.

```c
const TESSindex * tessGetElements ( TESStesselator * tess )
```

**Native result:** `const TESSindex *`.

**Call shape [`tessGetElements`](../geo.lm2#L5634):**

```lm2
geo\tessellation\libtess2\tessGetElements(input_tess)
```

**C implementation:** [tess.c:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1124)

Source: [tesselator.h:244](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L244) · [tesselator.h:245](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L245)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetElements](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L245)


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

**Call shape [`tessGetStatus`](../geo.lm2#L5608):**

```lm2
geo\tessellation\libtess2\tessGetStatus(input_tess)
```

**C implementation:** [tess.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1129)

Source: [tesselator.h:253](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L253) · [tesselator.h:257](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L257)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetStatus](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L257)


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

**Call shape [`tessGetVertexCount`](../geo.lm2#L5624):**

```lm2
geo\tessellation\libtess2\tessGetVertexCount(input_tess)
```

<a id="worked-capi_26428dc780dcabde"></a>
**LMX example · `tessGetVertexCount`**

Compare the result of `tessGetVertexCount` with a threshold of 16, including the boundary.

```lm2
int: measured geo\tessellation\libtess2\tessGetVertexCount(tess)
int: atLeast16 measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [tess.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1104)

Source: [tesselator.h:229](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L229) · [tesselator.h:230](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L230)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetVertexCount](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L230)


<a id="method-capi_23b1ed6ae05fe9de"></a>
## `tessGetVertexIndices`

tessGetVertexIndices() - Returns pointer to first vertex index. Vertex indices can be used to map the generated vertices to the original vertices. Every point added using tessAddContour() will get a new index starting at 0. New vertices generated at the intersections of segments are assigned value TESS_UNDEF.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `@const_TESSindex`.

```c
const TESSindex * tessGetVertexIndices ( TESStesselator * tess )
```

**Native result:** `const TESSindex *`.

**Call shape [`tessGetVertexIndices`](../geo.lm2#L5642):**

```lm2
geo\tessellation\libtess2\tessGetVertexIndices(input_tess)
```

**C implementation:** [tess.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1114)

Source: [tesselator.h:235](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L235) · [tesselator.h:239](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L239)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetVertexIndices](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L239)


<a id="method-capi_837d0492d29616a5"></a>
## `tessGetVertices`

tessGetVertices() - Returns pointer to first coordinate of first vertex.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `@const_TESSreal`.

```c
const TESSreal * tessGetVertices ( TESStesselator * tess )
```

**Native result:** `const TESSreal *`.

**Call shape [`tessGetVertices`](../geo.lm2#L5652):**

```lm2
geo\tessellation\libtess2\tessGetVertices(input_tess)
```

**C implementation:** [tess.c:1109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1109)

Source: [tesselator.h:232](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L232) · [tesselator.h:233](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L233)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetVertices](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L233)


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

**Call shape [`tessNewTess`](../geo.lm2#L5595):**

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

Source: [tesselator.h:180](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L180) · [tesselator.h:193](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L193) · [tesselator.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L190)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessNewTess](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L193)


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

**Call shape [`tessSetOption`](../geo.lm2#L5558):**

```lm2
geo\tessellation\libtess2\tessSetOption(input_tess input_option input_value)
```

**C implementation:** [tess.c:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-999)

Source: [tesselator.h:210](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L210) · [tesselator.h:214](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L214) · [tesselator.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L212) · [tesselator.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L213)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessSetOption](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L214)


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
| `normal` | `@const_TESSreal` | defines the normal of the input contours, of null the normal is calculated automatically. |

**LMX result type:** `int`.

```c
int tessTesselate ( TESStesselator * tess , int windingRule , int elementType , int polySize , int vertexSize , const TESSreal * normal )
```

**Result:** 1 if succeed, 0 if failed (tessGetStatus can be used after to get a more
specific failure status)

**Call shape [`tessTesselate`](../geo.lm2#L5583):**

```lm2
geo\tessellation\libtess2\tessTesselate(input_tess input_windingRule input_elementType input_polySize input_vertexSize input_normal)
```

**C implementation:** [tess.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1013)

Source: [tesselator.h:216](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L216) · [tesselator.h:227](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L227) · [tesselator.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L220) · [tesselator.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L223) · [tesselator.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L221) · [tesselator.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L218) · [tesselator.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L222) · [tesselator.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L219)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessTesselate](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L227)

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
        [8]float: contour [0, 0, 2, 0, 2, 2, 0, 2]
        @geo\tessellation\libtess2\TESStesselator: tess geo\tessellation\tessNewTess(0)
        Standard\assert(tess != 0)
        geo\tessellation\tessAddContour(tess 2 @contour[0] 2 * sizeof(float) 4)
        Standard\assert(geo\tessellation\tessTesselate(tess LibTess2Native\oddWinding() LibTess2Native\polygonElements() 3 2 0))
        int: count geo\tessellation\tessGetElementCount(tess)
        Standard\assert(count = 2)
        const_float_ptr: vertices geo\tessellation\tessGetVertices(tess)
        const_int_ptr: indices geo\tessellation\tessGetElements(tess)
        double: area 0
        int: i 0
        while: i < count
            int: a indices[3 * i]
            int: b indices[3 * i + 1]
            int: third indices[3 * i + 2]
            Standard\assert(a != LibTess2Native\undefinedIndex() && b != LibTess2Native\undefinedIndex() && third != LibTess2Native\undefinedIndex())
            double: ux vertices[2 * b] - vertices[2 * a]
            double: uy vertices[2 * b + 1] - vertices[2 * a + 1]
            double: vx vertices[2 * third] - vertices[2 * a]
            double: vy vertices[2 * third + 1] - vertices[2 * a + 1]
            area := area + 0.5 * math\fabs(ux * vy - uy * vx)
            i := i + 1
        Standard\assert(math\fabs(area - 4) < 1e-6)
        geo\tessellation\tessDeleteTess(tess)
        Standard\puts("square triangulation = 2 triangles; total area = 4")
        return: 0
```

The output contains two triangles. Compute their areas independently from their vertices and verify that the total is 4, then free the tessellator.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_triangulation.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_triangulation.lm3&lang=en&ref=main#line-1)
