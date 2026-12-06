# text_hash_extra:libtess2 — method reference

Pinned source version: `1.0.3; pinned upstream commit`. License: SGI-B-2.0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_978eb2430789b8f5"></a>
## `tessAddContour`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tess` | `TESStesselator *` | Parameter of the source C declaration. |
| `size` | `int` | Parameter of the source C declaration. |
| `pointer` | `const void *` | Parameter of the source C declaration. |
| `stride` | `int` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |

```c
void tessAddContour ( TESStesselator * tess , int size , const void * pointer , int stride , int count )
```

tessAddContour() - Adds a contour to be tesselated. The type of the vertex coordinates is assumed to be TESSreal. Parameters: tess - pointer to tesselator object. size - number of coordinates per vertex. Must be 2 or 3. pointer - pointer to the first coordinate of the first vertex in the array. stride - defines offset in bytes between consecutive vertices. count - number of vertices in contour.

**Native result:** `void`.

**Call shape:**

```lm2
geo\tessellation\libtess2\tessAddContour(tess := input_tess; size := input_size; pointer := input_pointer; stride := input_stride; count := input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tesselator.h:200](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L200) · [tesselator.h:208](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L208)


<a id="method-capi_5e43d201f0e80eea"></a>
## `tessDeleteTess`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tess` | `TESStesselator *` | Parameter of the source C declaration. |

```c
void tessDeleteTess ( TESStesselator * tess )
```

tessDeleteTess() - Deletes a tesselator. Parameters: tess - pointer to tesselator object to be deleted.

**Native result:** `void`.

**Call shape:**

```lm2
geo\tessellation\libtess2\tessDeleteTess(tess := input_tess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tesselator.h:195](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L195) · [tesselator.h:198](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L198)


<a id="method-capi_91d3e09bf582cb8b"></a>
## `tessGetElementCount`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tess` | `TESStesselator *` | Parameter of the source C declaration. |

```c
int tessGetElementCount ( TESStesselator * tess )
```

tessGetElementCount() - Returns number of elements in the the tesselated output.

**Native result:** `int`.

**Call shape:**

```lm2
geo\tessellation\libtess2\tessGetElementCount(tess := input_tess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tesselator.h:241](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L241) · [tesselator.h:242](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L242)


<a id="method-capi_79947d17440aa25a"></a>
## `tessGetElements`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tess` | `TESStesselator *` | Parameter of the source C declaration. |

```c
const TESSindex * tessGetElements ( TESStesselator * tess )
```

tessGetElements() - Returns pointer to the first element.

**Native result:** `const TESSindex *`.

**Call shape:**

```lm2
geo\tessellation\libtess2\tessGetElements(tess := input_tess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tesselator.h:244](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L244) · [tesselator.h:245](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L245)


<a id="method-capi_491fe1e976dbd214"></a>
## `tessGetStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tess` | `TESStesselator *` | Parameter of the source C declaration. |

```c
TESSstatus tessGetStatus ( TESStesselator * tess )
```

Return the success or failure status. If tessTesselate fails (or will fail, e.g. after invalid data is passed to tessAddContour), this can indicate more specifically why. It can also be checked after tessAddContour to see whether to bail out early.

**Native result:** `TESSstatus`.

**Call shape:**

```lm2
geo\tessellation\libtess2\tessGetStatus(tess := input_tess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tesselator.h:253](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L253) · [tesselator.h:257](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L257)


<a id="method-capi_26428dc780dcabde"></a>
## `tessGetVertexCount`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tess` | `TESStesselator *` | Parameter of the source C declaration. |

```c
int tessGetVertexCount ( TESStesselator * tess )
```

tessGetVertexCount() - Returns number of vertices in the tesselated output.

**Native result:** `int`.

**Call shape:**

```lm2
geo\tessellation\libtess2\tessGetVertexCount(tess := input_tess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tesselator.h:229](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L229) · [tesselator.h:230](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L230)


<a id="method-capi_23b1ed6ae05fe9de"></a>
## `tessGetVertexIndices`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tess` | `TESStesselator *` | Parameter of the source C declaration. |

```c
const TESSindex * tessGetVertexIndices ( TESStesselator * tess )
```

tessGetVertexIndices() - Returns pointer to first vertex index. Vertex indices can be used to map the generated vertices to the original vertices. Every point added using tessAddContour() will get a new index starting at 0. New vertices generated at the intersections of segments are assigned value TESS_UNDEF.

**Native result:** `const TESSindex *`.

**Call shape:**

```lm2
geo\tessellation\libtess2\tessGetVertexIndices(tess := input_tess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tesselator.h:235](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L235) · [tesselator.h:239](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L239)


<a id="method-capi_837d0492d29616a5"></a>
## `tessGetVertices`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tess` | `TESStesselator *` | Parameter of the source C declaration. |

```c
const TESSreal * tessGetVertices ( TESStesselator * tess )
```

tessGetVertices() - Returns pointer to first coordinate of first vertex.

**Native result:** `const TESSreal *`.

**Call shape:**

```lm2
geo\tessellation\libtess2\tessGetVertices(tess := input_tess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tesselator.h:232](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L232) · [tesselator.h:233](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L233)


<a id="method-capi_0523c7767eee8e2b"></a>
## `tessNewTess`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `alloc` | `TESSalloc *` | Parameter of the source C declaration. |

```c
TESStesselator * tessNewTess ( TESSalloc * alloc )
```

Example use:

tessNewTess() - Creates a new tesselator.
Use tessDeleteTess() to delete the tesselator.
Parameters:
alloc - pointer to a filled TESSalloc struct or NULL to use default malloc based allocator.

**Result:** new tesselator object.

**Call shape:**

```lm2
geo\tessellation\libtess2\tessNewTess(alloc := input_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tesselator.h:180](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L180) · [tesselator.h:193](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L193)


<a id="method-capi_62ed488404da0ee2"></a>
## `tessSetOption`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tess` | `TESStesselator *` | Parameter of the source C declaration. |
| `option` | `int` | Parameter of the source C declaration. |
| `value` | `int` | Parameter of the source C declaration. |

```c
void tessSetOption ( TESStesselator * tess , int option , int value )
```

tessSetOption() - Toggles optional tessellation parameters Parameters: option - one of TessOption value - 1 if enabled, 0 if disabled.

**Native result:** `void`.

**Call shape:**

```lm2
geo\tessellation\libtess2\tessSetOption(tess := input_tess; option := input_option; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tesselator.h:210](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L210) · [tesselator.h:214](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L214)


<a id="method-capi_c8e1f5868b0f5b0f"></a>
## `tessTesselate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tess` | `TESStesselator *` | Parameter of the source C declaration. |
| `windingRule` | `int` | Parameter of the source C declaration. |
| `elementType` | `int` | Parameter of the source C declaration. |
| `polySize` | `int` | Parameter of the source C declaration. |
| `vertexSize` | `int` | Parameter of the source C declaration. |
| `normal` | `const TESSreal *` | Parameter of the source C declaration. |

```c
int tessTesselate ( TESStesselator * tess , int windingRule , int elementType , int polySize , int vertexSize , const TESSreal * normal )
```

tessTesselate() - tesselate contours. Parameters: tess - pointer to tesselator object. windingRule - winding rules used for tesselation, must be one of TessWindingRule. elementType - defines the tesselation result element type, must be one of TessElementType. polySize - defines maximum vertices per polygons if output is polygons. vertexSize - defines the number of coordinates in tesselation result vertex, must be 2 or 3. normal - defines the normal of the input contours, of null the normal is calculated automatically.

**Result:** 1 if succeed, 0 if failed (tessGetStatus can be used after to get a more
specific failure status)

**Call shape:**

```lm2
geo\tessellation\libtess2\tessTesselate(tess := input_tess; windingRule := input_windingRule; elementType := input_elementType; polySize := input_polySize; vertexSize := input_vertexSize; normal := input_normal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tesselator.h:216](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L216) · [tesselator.h:227](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L227)
