# text_hash_extra:libtess2 — method reference

Pinned source version: `1.0.3; pinned upstream commit`. License: SGI-B-2.0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_978eb2430789b8f5"></a>
## `tessAddContour`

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

tessAddContour() - Adds a contour to be tesselated. The type of the vertex coordinates is assumed to be TESSreal. Parameters: tess - pointer to tesselator object. size - number of coordinates per vertex. Must be 2 or 3. pointer - pointer to the first coordinate of the first vertex in the array. stride - defines offset in bytes between consecutive vertices. count - number of vertices in contour.

**Native result:** `void`.

**Call shape [`tessAddContour`](../geo.lm2#L5543):**

```lm2
geo\tessellation\libtess2\tessAddContour(input_tess input_size input_pointer input_stride input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tess.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-927)

Source: [tesselator.h:200](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L200) · [tesselator.h:208](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L208) · [tesselator.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L207) · [tesselator.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L205) · [tesselator.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L204) · [tesselator.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L206) · [tesselator.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L203)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessAddContour](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L208)


<a id="method-capi_5e43d201f0e80eea"></a>
## `tessDeleteTess`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | pointer to tesselator object to be deleted. |

```c
void tessDeleteTess ( TESStesselator * tess )
```

tessDeleteTess() - Deletes a tesselator. Parameters: tess - pointer to tesselator object to be deleted.

**Native result:** `void`.

**Call shape [`tessDeleteTess`](../geo.lm2#L5661):**

```lm2
geo\tessellation\libtess2\tessDeleteTess(input_tess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tess.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-665)

Source: [tesselator.h:195](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L195) · [tesselator.h:198](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L198) · [tesselator.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L197)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessDeleteTess](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L198)


<a id="method-capi_91d3e09bf582cb8b"></a>
## `tessGetElementCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `int`.

```c
int tessGetElementCount ( TESStesselator * tess )
```

tessGetElementCount() - Returns number of elements in the the tesselated output.

**Native result:** `int`.

**Call shape [`tessGetElementCount`](../geo.lm2#L5618):**

```lm2
geo\tessellation\libtess2\tessGetElementCount(input_tess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tess.c:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1119)

Source: [tesselator.h:241](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L241) · [tesselator.h:242](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L242)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetElementCount](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L242)


<a id="method-capi_79947d17440aa25a"></a>
## `tessGetElements`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `@const_TESSindex`.

```c
const TESSindex * tessGetElements ( TESStesselator * tess )
```

tessGetElements() - Returns pointer to the first element.

**Native result:** `const TESSindex *`.

**Call shape [`tessGetElements`](../geo.lm2#L5634):**

```lm2
geo\tessellation\libtess2\tessGetElements(input_tess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tess.c:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1124)

Source: [tesselator.h:244](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L244) · [tesselator.h:245](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L245)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetElements](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L245)


<a id="method-capi_491fe1e976dbd214"></a>
## `tessGetStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `TESSstatus`.

```c
TESSstatus tessGetStatus ( TESStesselator * tess )
```

Return the success or failure status. If tessTesselate fails (or will fail, e.g. after invalid data is passed to tessAddContour), this can indicate more specifically why. It can also be checked after tessAddContour to see whether to bail out early.

**Native result:** `TESSstatus`.

**Call shape [`tessGetStatus`](../geo.lm2#L5608):**

```lm2
geo\tessellation\libtess2\tessGetStatus(input_tess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tess.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1129)

Source: [tesselator.h:253](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L253) · [tesselator.h:257](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L257)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetStatus](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L257)


<a id="method-capi_26428dc780dcabde"></a>
## `tessGetVertexCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `int`.

```c
int tessGetVertexCount ( TESStesselator * tess )
```

tessGetVertexCount() - Returns number of vertices in the tesselated output.

**Native result:** `int`.

**Call shape [`tessGetVertexCount`](../geo.lm2#L5624):**

```lm2
geo\tessellation\libtess2\tessGetVertexCount(input_tess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tess.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1104)

Source: [tesselator.h:229](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L229) · [tesselator.h:230](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L230)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetVertexCount](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L230)


<a id="method-capi_23b1ed6ae05fe9de"></a>
## `tessGetVertexIndices`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `@const_TESSindex`.

```c
const TESSindex * tessGetVertexIndices ( TESStesselator * tess )
```

tessGetVertexIndices() - Returns pointer to first vertex index. Vertex indices can be used to map the generated vertices to the original vertices. Every point added using tessAddContour() will get a new index starting at 0. New vertices generated at the intersections of segments are assigned value TESS_UNDEF.

**Native result:** `const TESSindex *`.

**Call shape [`tessGetVertexIndices`](../geo.lm2#L5642):**

```lm2
geo\tessellation\libtess2\tessGetVertexIndices(input_tess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tess.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1114)

Source: [tesselator.h:235](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L235) · [tesselator.h:239](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L239)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetVertexIndices](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L239)


<a id="method-capi_837d0492d29616a5"></a>
## `tessGetVertices`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |

**LMX result type:** `@const_TESSreal`.

```c
const TESSreal * tessGetVertices ( TESStesselator * tess )
```

tessGetVertices() - Returns pointer to first coordinate of first vertex.

**Native result:** `const TESSreal *`.

**Call shape [`tessGetVertices`](../geo.lm2#L5652):**

```lm2
geo\tessellation\libtess2\tessGetVertices(input_tess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tess.c:1109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1109)

Source: [tesselator.h:232](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L232) · [tesselator.h:233](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L233)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessGetVertices](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L233)


<a id="method-capi_0523c7767eee8e2b"></a>
## `tessNewTess`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alloc` | `@TESSalloc` | pointer to a filled TESSalloc struct or NULL to use default malloc based allocator. |

**LMX result type:** `@TESStesselator`.

```c
TESStesselator * tessNewTess ( TESSalloc * alloc )
```

Example use:

tessNewTess() - Creates a new tesselator.
Use tessDeleteTess() to delete the tesselator.
Parameters:
alloc - pointer to a filled TESSalloc struct or NULL to use default malloc based allocator.

**Result:** new tesselator object.

**Call shape [`tessNewTess`](../geo.lm2#L5595):**

```lm2
geo\tessellation\libtess2\tessNewTess(input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tess.c:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-601)

Source: [tesselator.h:180](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L180) · [tesselator.h:193](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L193) · [tesselator.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L190)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessNewTess](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L193)


<a id="method-capi_62ed488404da0ee2"></a>
## `tessSetOption`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tess` | `@TESStesselator` | Tessellator state holding input contours, generated vertices/elements, options and operation status. † |
| `option` | `int` | one of TessOption |
| `value` | `int` | 1 if enabled, 0 if disabled. |

```c
void tessSetOption ( TESStesselator * tess , int option , int value )
```

tessSetOption() - Toggles optional tessellation parameters Parameters: option - one of TessOption value - 1 if enabled, 0 if disabled.

**Native result:** `void`.

**Call shape [`tessSetOption`](../geo.lm2#L5558):**

```lm2
geo\tessellation\libtess2\tessSetOption(input_tess input_option input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tess.c:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-999)

Source: [tesselator.h:210](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L210) · [tesselator.h:214](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L214) · [tesselator.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L212) · [tesselator.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L213)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessSetOption](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L214)


<a id="method-capi_c8e1f5868b0f5b0f"></a>
## `tessTesselate`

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

tessTesselate() - tesselate contours. Parameters: tess - pointer to tesselator object. windingRule - winding rules used for tesselation, must be one of TessWindingRule. elementType - defines the tesselation result element type, must be one of TessElementType. polySize - defines maximum vertices per polygons if output is polygons. vertexSize - defines the number of coordinates in tesselation result vertex, must be 2 or 3. normal - defines the normal of the input contours, of null the normal is calculated automatically.

**Result:** 1 if succeed, 0 if failed (tessGetStatus can be used after to get a more
specific failure status)

**Call shape [`tessTesselate`](../geo.lm2#L5583):**

```lm2
geo\tessellation\libtess2\tessTesselate(input_tess input_windingRule input_elementType input_polySize input_vertexSize input_normal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tess.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=en#line-1013)

Source: [tesselator.h:216](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L216) · [tesselator.h:227](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L227) · [tesselator.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L220) · [tesselator.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L223) · [tesselator.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L221) · [tesselator.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L218) · [tesselator.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L222) · [tesselator.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L219)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Polygon triangulation](https://en.wikipedia.org/wiki/Polygon_triangulation) · [Repository: libtess2: tessTesselate](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L227)
