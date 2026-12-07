# geospatial:h3 — method reference

Pinned source version: `4.6.0`. License: Apache-2.0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_f066040a58337ee6"></a>
## `areNeighborCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `destination` | `H3Index` | — |
| `out` | `@int` | — |

**LMX result type:** `H3Error`.

```c
H3Error areNeighborCells ( H3Index origin , H3Index destination , int * out )
```

**Native result:** `H3Error`.

**Call shape [`areNeighborCells`](../geo.lm2#L2867):**

```lm2
geo\h3\areNeighborCells(input_origin input_destination input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:699](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L699)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3e51d32ced145ca7"></a>
## `cellAreaKm2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |
| `out` | `@double` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellAreaKm2 ( H3Index h , double * out )
```

**Native result:** `H3Error`.

**Call shape [`cellAreaKm2`](../geo.lm2#L3252):**

```lm2
geo\h3\cellAreaKm2(input_h input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:405](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L405)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_333076c0a581afb8"></a>
## `cellAreaM2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |
| `out` | `@double` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellAreaM2 ( H3Index h , double * out )
```

**Native result:** `H3Error`.

**Call shape [`cellAreaM2`](../geo.lm2#L3258):**

```lm2
geo\h3\cellAreaM2(input_h input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:408](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L408)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2103ceac69c8bbee"></a>
## `cellAreaRads2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |
| `out` | `@double` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellAreaRads2 ( H3Index h , double * out )
```

**Native result:** `H3Error`.

**Call shape [`cellAreaRads2`](../geo.lm2#L3264):**

```lm2
geo\h3\cellAreaRads2(input_h input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:401](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L401)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8a2a8688257b6f2e"></a>
## `cellToBoundary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h3` | `H3Index` | — |
| `gp` | `@CellBoundary` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellToBoundary ( H3Index h3 , CellBoundary * gp )
```

**Native result:** `H3Error`.

**Upstream usage excerpt:**

```c
}
printf("The index is: %" PRIx64 "\n", indexed);

// Get the vertices of the H3 index.
CellBoundary boundary;
if (cellToBoundary(indexed, &boundary) != E_SUCCESS) {
    printf("Failed\n");
    return 1;
}
// Indexes can have different number of vertices under some cases,
// which is why boundary.numVerts is needed.
for (int v = 0; v < boundary.numVerts; v++) {
    printf("Boundary vertex #%d: %lf, %lf\n", v,
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

**Call shape [`cellToBoundary`](../geo.lm2#L3093):**

```lm2
geo\h3\cellToBoundary(input_h3 input_gp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:251](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L251) · [index.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24d3ff62be974c3b"></a>
## `cellToCenterChild`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |
| `childRes` | `int` | — |
| `child` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellToCenterChild ( H3Index h , int childRes , H3Index * child )
```

**Native result:** `H3Error`.

**Call shape [`cellToCenterChild`](../geo.lm2#L2924):**

```lm2
geo\h3\cellToCenterChild(input_h input_childRes input_child)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:616](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L616)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_af917a3d95a1071f"></a>
## `cellToChildPos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `child` | `H3Index` | — |
| `parentRes` | `int` | — |
| `out` | `@int64_t` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellToChildPos ( H3Index child , int parentRes , int64_t * out )
```

**Native result:** `H3Error`.

**Call shape [`cellToChildPos`](../geo.lm2#L3057):**

```lm2
geo\h3\cellToChildPos(input_child input_parentRes input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:626](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L626)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ce305b84260d8c92"></a>
## `cellToChildren`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |
| `childRes` | `int` | — |
| `children` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellToChildren ( H3Index h , int childRes , H3Index * children )
```

**Native result:** `H3Error`.

**Call shape [`cellToChildren`](../geo.lm2#L2937):**

```lm2
geo\h3\cellToChildren(input_h input_childRes input_children)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:606](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L606)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_35d29cbc456ab3eb"></a>
## `cellToChildrenSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |
| `childRes` | `int` | — |
| `out` | `@int64_t` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellToChildrenSize ( H3Index h , int childRes , int64_t * out )
```

**Native result:** `H3Error`.

**Call shape [`cellToChildrenSize`](../geo.lm2#L3070):**

```lm2
geo\h3\cellToChildrenSize(input_h input_childRes input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:602](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L602)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a55975fb79c71cfe"></a>
## `cellToLatLng`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h3` | `H3Index` | — |
| `g` | `@LatLng` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellToLatLng ( H3Index h3 , LatLng * g )
```

**Native result:** `H3Error`.

**Upstream usage excerpt:**

```c
               radsToDegs(boundary.verts[v].lng));
    }

    // Get the center coordinates.
    LatLng center;
    if (cellToLatLng(indexed, &center) != E_SUCCESS) {
        printf("Failed\n");
        return 1;
    }
    printf("Center coordinates: %lf, %lf\n", radsToDegs(center.lat),
           radsToDegs(center.lng));
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

**Call shape [`cellToLatLng`](../geo.lm2#L3176):**

```lm2
geo\h3\cellToLatLng(input_h3 input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:243](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L243) · [index.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_44dcf5cef7bc75fa"></a>
## `cellToLocalIj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `h3` | `H3Index` | — |
| `mode` | `uint32_t` | — |
| `out` | `@CoordIJ` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellToLocalIj ( H3Index origin , H3Index h3 , uint32_t mode , CoordIJ * out )
```

**Native result:** `H3Error`.

**Call shape [`cellToLocalIj`](../geo.lm2#L2910):**

```lm2
geo\h3\cellToLocalIj(input_origin input_h3 input_mode input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:853](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L853)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bd4a8e78ad46336b"></a>
## `cellToParent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |
| `parentRes` | `int` | — |
| `parent` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellToParent ( H3Index h , int parentRes , H3Index * parent )
```

**Native result:** `H3Error`.

**Call shape [`cellToParent`](../geo.lm2#L2950):**

```lm2
geo\h3\cellToParent(input_h input_parentRes input_parent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:592](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L592)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3afc2e979db3e655"></a>
## `cellToVertex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `vertexNum` | `int` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellToVertex ( H3Index origin , int vertexNum , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`cellToVertex`](../geo.lm2#L2997):**

```lm2
geo\h3\cellToVertex(input_origin input_vertexNum input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:788](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L788)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_64e6a615579121e0"></a>
## `cellToVertexes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `vertexes` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellToVertexes ( H3Index origin , H3Index * vertexes )
```

**Native result:** `H3Error`.

**Call shape [`cellToVertexes`](../geo.lm2#L3150):**

```lm2
geo\h3\cellToVertexes(input_origin input_vertexes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:797](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L797)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bba38623cb312db4"></a>
## `cellsToDirectedEdge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `destination` | `H3Index` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellsToDirectedEdge ( H3Index origin , H3Index destination , H3Index * out )
```

**Native result:** `H3Error`.

**Upstream usage excerpt:**

```c
int main(int argc, char *argv[]) {
    H3Index origin = 0x8a2a1072b59ffffL;
    H3Index destination = 0x8a2a1072b597fffL;  // north of the origin

    H3Index edge;
    cellsToDirectedEdge(origin, destination, &edge);
    printf("The edge is %" PRIx64 "\n", edge);

    CellBoundary boundary;
    directedEdgeToBoundary(edge, &boundary);
    for (int v = 0; v < boundary.numVerts; v++) {
        printf("Edge vertex #%d: %lf, %lf\n", v,
               radsToDegs(boundary.verts[v].lat),
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

**Call shape [`cellsToDirectedEdge`](../geo.lm2#L2840):**

```lm2
geo\h3\cellsToDirectedEdge(input_origin input_destination input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:709](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L709) · [edge.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_753a9c285912854e"></a>
## `cellsToLinkedMultiPolygon`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h3Set` | `@const_H3Index` | — |
| `numHexes` | `const_int` | — |
| `out` | `@LinkedGeoPolygon` | — |

**LMX result type:** `H3Error`.

```c
H3Error cellsToLinkedMultiPolygon ( const H3Index * h3Set , const int numHexes , LinkedGeoPolygon * out )
```

**Native result:** `H3Error`.

**Call shape [`cellsToLinkedMultiPolygon`](../geo.lm2#L3526):**

```lm2
geo\h3\cellsToLinkedMultiPolygon(input_h3Set input_numHexes input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:343](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L343)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dfe68878f3b85f2b"></a>
## `childPosToCell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `childPos` | `int64_t` | — |
| `parent` | `H3Index` | — |
| `childRes` | `int` | — |
| `child` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error childPosToCell ( int64_t childPos , H3Index parent , int childRes , H3Index * child )
```

**Native result:** `H3Error`.

**Call shape [`childPosToCell`](../geo.lm2#L3310):**

```lm2
geo\h3\childPosToCell(input_childPos input_parent input_childRes input_child)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:636](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L636)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f6eeb618b6eec915"></a>
## `compactCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h3Set` | `@const_H3Index` | — |
| `compactedSet` | `@H3Index` | — |
| `numHexes` | `const_int64_t` | — |

**LMX result type:** `H3Error`.

```c
H3Error compactCells ( const H3Index * h3Set , H3Index * compactedSet , const int64_t numHexes )
```

**Native result:** `H3Error`.

**Upstream usage excerpt:**

```c
    0x8a2a1070c96ffffL, 0x8a2a1072b4b7fffL, 0x8a2a1072b4a7fffL};
int inputSize = sizeof(input) / sizeof(H3Index);
printf("Starting with %d indexes.\n", inputSize);

H3Index *compacted = calloc(inputSize, sizeof(H3Index));
H3Error err = compactCells(input, compacted, inputSize);
// An error case can occur on e.g. duplicate input.
assert(err == E_SUCCESS);

int compactedCount = 0;
printf("Compacted:\n");
for (int i = 0; i < inputSize; i++) {
    if (compacted[i] != 0) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

**Call shape [`compactCells`](../geo.lm2#L3540):**

```lm2
geo\h3\compactCells(input_h3Set input_compactedSet input_numHexes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:645](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L645) · [compactCells.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_266e7c3c6efa36af"></a>
## `constructCell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | — |
| `baseCellNumber` | `int` | — |
| `digits` | `const_int_ptr` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error constructCell ( int res , int baseCellNumber , const int * digits , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`constructCell`](../geo.lm2#L3326):**

```lm2
geo\h3\constructCell(input_res input_baseCellNumber input_digits input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:545](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L545)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3932e2695b69a859"></a>
## `degsToRads`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `degrees` | `double` | — |

**LMX result type:** `double`.

```c
double degsToRads ( double degrees )
```

**Native result:** `double`.

**Upstream usage excerpt:**

```c
#include <stdio.h>

int main(int argc, char *argv[]) {
    // Get the H3 index of some location and print it.
    LatLng location;
    location.lat = degsToRads(40.689167);
    location.lng = degsToRads(-74.044444);
    int resolution = 10;
    H3Index indexed;
    if (latLngToCell(&location, resolution, &indexed) != E_SUCCESS) {
        printf("Failed\n");
        return 1;
    }
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

**Call shape [`degsToRads`](../geo.lm2#L2817):**

```lm2
geo\h3\degsToRads(input_degrees)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:356](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L356) · [index.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0a6b17b8e1d27366"></a>
## `describeH3Error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `H3Error` | — |

**LMX result type:** `const_char_ptr`.

```c
const char * describeH3Error ( H3Error err )
```

**Native result:** `const char *`.

**Call shape [`describeH3Error`](../geo.lm2#L2684):**

```lm2
geo\h3\describeH3Error(input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:121](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L121)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9ee9eb243831f7d9"></a>
## `destroyLinkedMultiPolygon`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `polygon` | `@LinkedGeoPolygon` | — |

```c
void destroyLinkedMultiPolygon ( LinkedGeoPolygon * polygon )
```

**Native result:** `void`.

**Call shape [`destroyLinkedMultiPolygon`](../geo.lm2#L3587):**

```lm2
geo\h3\destroyLinkedMultiPolygon(input_polygon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:348](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L348)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_39b7c8592f8646ad"></a>
## `directedEdgeToBoundary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | — |
| `gb` | `@CellBoundary` | — |

**LMX result type:** `H3Error`.

```c
H3Error directedEdgeToBoundary ( H3Index edge , CellBoundary * gb )
```

**Native result:** `H3Error`.

**Upstream usage excerpt:**

```c
H3Index edge;
cellsToDirectedEdge(origin, destination, &edge);
printf("The edge is %" PRIx64 "\n", edge);

CellBoundary boundary;
directedEdgeToBoundary(edge, &boundary);
for (int v = 0; v < boundary.numVerts; v++) {
    printf("Edge vertex #%d: %lf, %lf\n", v,
           radsToDegs(boundary.verts[v].lat),
           radsToDegs(boundary.verts[v].lng));
}
// Output:
// The edge is 16a2a1072b59ffff
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

**Call shape [`directedEdgeToBoundary`](../geo.lm2#L3082):**

```lm2
geo\h3\directedEdgeToBoundary(input_edge input_gb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:770](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L770) · [edge.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_221d20f1c61f282c"></a>
## `directedEdgeToCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | — |
| `originDestination` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error directedEdgeToCells ( H3Index edge , H3Index * originDestination )
```

**Native result:** `H3Error`.

**Call shape [`directedEdgeToCells`](../geo.lm2#L3105):**

```lm2
geo\h3\directedEdgeToCells(input_edge input_originDestination)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:750](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L750)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_125de1f9af5be43f"></a>
## `edgeLengthKm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | — |
| `length` | `@double` | — |

**LMX result type:** `H3Error`.

```c
H3Error edgeLengthKm ( H3Index edge , double * length )
```

**Native result:** `H3Error`.

**Call shape [`edgeLengthKm`](../geo.lm2#L3229):**

```lm2
geo\h3\edgeLengthKm(input_edge input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:430](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L430)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_54ac056232976556"></a>
## `edgeLengthM`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | — |
| `length` | `@double` | — |

**LMX result type:** `H3Error`.

```c
H3Error edgeLengthM ( H3Index edge , double * length )
```

**Native result:** `H3Error`.

**Call shape [`edgeLengthM`](../geo.lm2#L3235):**

```lm2
geo\h3\edgeLengthM(input_edge input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:433](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L433)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a345aaa22f0f387"></a>
## `edgeLengthRads`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | — |
| `length` | `@double` | — |

**LMX result type:** `H3Error`.

```c
H3Error edgeLengthRads ( H3Index edge , double * length )
```

**Native result:** `H3Error`.

**Call shape [`edgeLengthRads`](../geo.lm2#L3241):**

```lm2
geo\h3\edgeLengthRads(input_edge input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:427](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L427)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_72b0185b62bb82c8"></a>
## `edgeToVertexes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | — |
| `v1` | `@H3Index` | — |
| `v2` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error edgeToVertexes ( H3Index edge , H3Index * v1 , H3Index * v2 )
```

**Native result:** `H3Error`.

**Call shape [`edgeToVertexes`](../geo.lm2#L3164):**

```lm2
geo\h3\edgeToVertexes(input_edge input_v1 input_v2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:806](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L806)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_31873a8f9b583c71"></a>
## `getBaseCellNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |

**LMX result type:** `int`.

```c
int getBaseCellNumber ( H3Index h )
```

**Native result:** `int`.

**Call shape [`getBaseCellNumber`](../geo.lm2#L2713):**

```lm2
geo\h3\getBaseCellNumber(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:524](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L524)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50729cf5a7c770b4"></a>
## `getDirectedEdgeDestination`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error getDirectedEdgeDestination ( H3Index edge , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`getDirectedEdgeDestination`](../geo.lm2#L3116):**

```lm2
geo\h3\getDirectedEdgeDestination(input_edge input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:739](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L739)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b0cec00ece02e716"></a>
## `getDirectedEdgeOrigin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error getDirectedEdgeOrigin ( H3Index edge , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`getDirectedEdgeOrigin`](../geo.lm2#L3122):**

```lm2
geo\h3\getDirectedEdgeOrigin(input_edge input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:729](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L729)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8ab747714572200e"></a>
## `getHexagonAreaAvgKm2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | — |
| `out` | `@double` | — |

**LMX result type:** `H3Error`.

```c
H3Error getHexagonAreaAvgKm2 ( int res , double * out )
```

**Native result:** `H3Error`.

**Call shape [`getHexagonAreaAvgKm2`](../geo.lm2#L3350):**

```lm2
geo\h3\getHexagonAreaAvgKm2(input_res input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:390](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L390)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_89ee8c7c1488fff2"></a>
## `getHexagonAreaAvgM2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | — |
| `out` | `@double` | — |

**LMX result type:** `H3Error`.

```c
H3Error getHexagonAreaAvgM2 ( int res , double * out )
```

**Native result:** `H3Error`.

**Call shape [`getHexagonAreaAvgM2`](../geo.lm2#L3356):**

```lm2
geo\h3\getHexagonAreaAvgM2(input_res input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:393](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L393)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ef3b135ec9247be"></a>
## `getHexagonEdgeLengthAvgKm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | — |
| `out` | `@double` | — |

**LMX result type:** `H3Error`.

```c
H3Error getHexagonEdgeLengthAvgKm ( int res , double * out )
```

**Native result:** `H3Error`.

**Call shape [`getHexagonEdgeLengthAvgKm`](../geo.lm2#L3362):**

```lm2
geo\h3\getHexagonEdgeLengthAvgKm(input_res input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:416](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L416)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aea13d36c02cf902"></a>
## `getHexagonEdgeLengthAvgM`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | — |
| `out` | `@double` | — |

**LMX result type:** `H3Error`.

```c
H3Error getHexagonEdgeLengthAvgM ( int res , double * out )
```

**Native result:** `H3Error`.

**Call shape [`getHexagonEdgeLengthAvgM`](../geo.lm2#L3368):**

```lm2
geo\h3\getHexagonEdgeLengthAvgM(input_res input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:419](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L419)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_60cd446ca5aea357"></a>
## `getIcosahedronFaces`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h3` | `H3Index` | — |
| `out` | `@int` | — |

**LMX result type:** `H3Error`.

```c
H3Error getIcosahedronFaces ( H3Index h3 , int * out )
```

**Native result:** `H3Error`.

**Call shape [`getIcosahedronFaces`](../geo.lm2#L3276):**

```lm2
geo\h3\getIcosahedronFaces(input_h3 input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:691](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L691)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_51284a83e2fcf941"></a>
## `getIndexDigit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |
| `res` | `int` | — |
| `out` | `@int` | — |

**LMX result type:** `H3Error`.

```c
H3Error getIndexDigit ( H3Index h , int res , int * out )
```

**Native result:** `H3Error`.

**Call shape [`getIndexDigit`](../geo.lm2#L3043):**

```lm2
geo\h3\getIndexDigit(input_h input_res input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:535](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L535)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_956c9057ed34f8f3"></a>
## `getNumCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | — |
| `out` | `@int64_t` | — |

**LMX result type:** `H3Error`.

```c
H3Error getNumCells ( int res , int64_t * out )
```

**Native result:** `H3Error`.

**Call shape [`getNumCells`](../geo.lm2#L3397):**

```lm2
geo\h3\getNumCells(input_res input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:482](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L482)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c8b23956a5abace"></a>
## `getPentagons`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error getPentagons ( int res , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`getPentagons`](../geo.lm2#L3338):**

```lm2
geo\h3\getPentagons(input_res input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:504](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L504)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f07fc1f9ab79720"></a>
## `getRes0Cells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error getRes0Cells ( H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`getRes0Cells`](../geo.lm2#L3578):**

```lm2
geo\h3\getRes0Cells(input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:493](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L493)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8e6b9f63e55b313d"></a>
## `getResolution`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |

**LMX result type:** `int`.

```c
int getResolution ( H3Index h )
```

**Native result:** `int`.

**Call shape [`getResolution`](../geo.lm2#L2718):**

```lm2
geo\h3\getResolution(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:513](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L513)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_76877a60f679d8ff"></a>
## `greatCircleDistanceKm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_LatLng` | — |
| `b` | `@const_LatLng` | — |

**LMX result type:** `double`.

```c
double greatCircleDistanceKm ( const LatLng * a , const LatLng * b )
```

**Native result:** `double`.

**Call shape [`greatCircleDistanceKm`](../geo.lm2#L3599):**

```lm2
geo\h3\greatCircleDistanceKm(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:377](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L377)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_23d24954330c976f"></a>
## `greatCircleDistanceM`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_LatLng` | — |
| `b` | `@const_LatLng` | — |

**LMX result type:** `double`.

```c
double greatCircleDistanceM ( const LatLng * a , const LatLng * b )
```

**Native result:** `double`.

**Call shape [`greatCircleDistanceM`](../geo.lm2#L3605):**

```lm2
geo\h3\greatCircleDistanceM(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:381](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L381)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bee0d31ea285f2ba"></a>
## `greatCircleDistanceRads`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_LatLng` | — |
| `b` | `@const_LatLng` | — |

**LMX result type:** `double`.

```c
double greatCircleDistanceRads ( const LatLng * a , const LatLng * b )
```

**Native result:** `double`.

**Call shape [`greatCircleDistanceRads`](../geo.lm2#L3611):**

```lm2
geo\h3\greatCircleDistanceRads(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:372](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L372)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc3c954075692378"></a>
## `gridDisk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `k` | `int` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error gridDisk ( H3Index origin , int k , H3Index * out )
```

**Native result:** `H3Error`.

**Upstream usage excerpt:**

```c
int k = 2;

int64_t maxNeighboring;
maxGridDiskSize(k, &maxNeighboring);
H3Index *neighboring = calloc(maxNeighboring, sizeof(H3Index));
gridDisk(indexed, k, neighboring);

printf("Neighbors:\n");
for (int i = 0; i < maxNeighboring; i++) {
    // Some indexes may be 0 to indicate fewer than the maximum
    // number of indexes.
    if (neighboring[i] != 0) {
        printf("%" PRIx64 "\n", neighboring[i]);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

**Call shape [`gridDisk`](../geo.lm2#L2963):**

```lm2
geo\h3\gridDisk(input_origin input_k input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:281](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L281) · [neighbors.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/neighbors.c#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df231f6cd707e666"></a>
## `gridDiskDistances`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `k` | `int` | — |
| `out` | `@H3Index` | — |
| `distances` | `@int` | — |

**LMX result type:** `H3Error`.

```c
H3Error gridDiskDistances ( H3Index origin , int k , H3Index * out , int * distances )
```

**Native result:** `H3Error`.

**Call shape [`gridDiskDistances`](../geo.lm2#L3013):**

```lm2
geo\h3\gridDiskDistances(input_origin input_k input_out input_distances)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:290](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L290)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b1ac80c3058d483a"></a>
## `gridDiskDistancesSafe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `k` | `int` | — |
| `out` | `@H3Index` | — |
| `distances` | `@int` | — |

**LMX result type:** `H3Error`.

```c
H3Error gridDiskDistancesSafe ( H3Index origin , int k , H3Index * out , int * distances )
```

**Native result:** `H3Error`.

**Call shape [`gridDiskDistancesSafe`](../geo.lm2#L3021):**

```lm2
geo\h3\gridDiskDistancesSafe(input_origin input_k input_out input_distances)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:273](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L273)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2f19d7530c33aa03"></a>
## `gridDiskDistancesUnsafe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `k` | `int` | — |
| `out` | `@H3Index` | — |
| `distances` | `@int` | — |

**LMX result type:** `H3Error`.

```c
H3Error gridDiskDistancesUnsafe ( H3Index origin , int k , H3Index * out , int * distances )
```

**Native result:** `H3Error`.

**Call shape [`gridDiskDistancesUnsafe`](../geo.lm2#L3029):**

```lm2
geo\h3\gridDiskDistancesUnsafe(input_origin input_k input_out input_distances)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:267](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L267)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f739fc4c8ebe7ee0"></a>
## `gridDiskUnsafe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `k` | `int` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error gridDiskUnsafe ( H3Index origin , int k , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`gridDiskUnsafe`](../geo.lm2#L2970):**

```lm2
geo\h3\gridDiskUnsafe(input_origin input_k input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:262](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L262)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_575e3033f7fd3a21"></a>
## `gridDisksUnsafe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h3Set` | `@H3Index` | — |
| `length` | `int` | — |
| `k` | `int` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error gridDisksUnsafe ( H3Index * h3Set , int length , int k , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`gridDisksUnsafe`](../geo.lm2#L3413):**

```lm2
geo\h3\gridDisksUnsafe(input_h3Set input_length input_k input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:277](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L277)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5baf05c450c4bb59"></a>
## `gridDistance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `h3` | `H3Index` | — |
| `distance` | `@int64_t` | — |

**LMX result type:** `H3Error`.

```c
H3Error gridDistance ( H3Index origin , H3Index h3 , int64_t * distance )
```

**Native result:** `H3Error`.

**Upstream usage excerpt:**

```c
LatLng geoHQ2 = {0};
cellToLatLng(h3HQ1, &geoHQ1);
cellToLatLng(h3HQ2, &geoHQ2);

int64_t distance = 0;
assert(gridDistance(h3HQ1, h3HQ2, &distance) == E_SUCCESS);

printf(
    "origin: (%lf, %lf)\n"
    "destination: (%lf, %lf)\n"
    "grid distance: %" PRId64
    "\n"
    "distance in km: %lfkm\n",
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

**Call shape [`gridDistance`](../geo.lm2#L2881):**

```lm2
geo\h3\gridDistance(input_origin input_h3 input_distance)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:831](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L831) · [distance.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/distance.c#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dd0aafced9f18e7d"></a>
## `gridPathCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start` | `H3Index` | — |
| `end` | `H3Index` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error gridPathCells ( H3Index start , H3Index end , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`gridPathCells`](../geo.lm2#L2853):**

```lm2
geo\h3\gridPathCells(input_start input_end input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:844](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L844)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2c4d276507f722f1"></a>
## `gridPathCellsSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start` | `H3Index` | — |
| `end` | `H3Index` | — |
| `size` | `@int64_t` | — |

**LMX result type:** `H3Error`.

```c
H3Error gridPathCellsSize ( H3Index start , H3Index end , int64_t * size )
```

**Native result:** `H3Error`.

**Call shape [`gridPathCellsSize`](../geo.lm2#L2894):**

```lm2
geo\h3\gridPathCellsSize(input_start input_end input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:840](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L840)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_432ac1b89b76b0b2"></a>
## `gridRing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `k` | `int` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error gridRing ( H3Index origin , int k , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`gridRing`](../geo.lm2#L2977):**

```lm2
geo\h3\gridRing(input_origin input_k input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:305](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L305)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_68e10bdd4d951359"></a>
## `gridRingUnsafe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `k` | `int` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error gridRingUnsafe ( H3Index origin , int k , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`gridRingUnsafe`](../geo.lm2#L2984):**

```lm2
geo\h3\gridRingUnsafe(input_origin input_k input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:302](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L302)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_40e67fe347553716"></a>
## `h3ToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |
| `str` | `@char` | — |
| `sz` | `size_t` | — |

**LMX result type:** `H3Error`.

```c
H3Error h3ToString ( H3Index h , char * str , size_t sz )
```

**Native result:** `H3Error`.

**Call shape [`h3ToString`](../geo.lm2#L3201):**

```lm2
geo\h3\h3ToString(input_h input_str input_sz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:562](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L562)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b10655bafa20744c"></a>
## `isPentagon`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |

**LMX result type:** `int`.

```c
int isPentagon ( H3Index h )
```

**Native result:** `int`.

**Call shape [`isPentagon`](../geo.lm2#L2723):**

```lm2
geo\h3\isPentagon(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:680](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L680)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_610d238030215e20"></a>
## `isResClassIII`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |

**LMX result type:** `int`.

```c
int isResClassIII ( H3Index h )
```

**Native result:** `int`.

**Call shape [`isResClassIII`](../geo.lm2#L2728):**

```lm2
geo\h3\isResClassIII(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:672](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L672)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0aeaebae5977e899"></a>
## `isValidCell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |

**LMX result type:** `int`.

```c
int isValidCell ( H3Index h )
```

**Native result:** `int`.

**Call shape [`isValidCell`](../geo.lm2#L2733):**

```lm2
geo\h3\isValidCell(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:572](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L572)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ca90ebd573a554e3"></a>
## `isValidDirectedEdge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | — |

**LMX result type:** `int`.

```c
int isValidDirectedEdge ( H3Index edge )
```

**Native result:** `int`.

**Call shape [`isValidDirectedEdge`](../geo.lm2#L2704):**

```lm2
geo\h3\isValidDirectedEdge(input_edge)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:719](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L719)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db4208d0f2ad0004"></a>
## `isValidIndex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | — |

**LMX result type:** `int`.

```c
int isValidIndex ( H3Index h )
```

**Native result:** `int`.

**Call shape [`isValidIndex`](../geo.lm2#L2738):**

```lm2
geo\h3\isValidIndex(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:583](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L583)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_503af3039c6f7c7a"></a>
## `isValidVertex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vertex` | `H3Index` | — |

**LMX result type:** `int`.

```c
int isValidVertex ( H3Index vertex )
```

**Native result:** `int`.

**Call shape [`isValidVertex`](../geo.lm2#L2747):**

```lm2
geo\h3\isValidVertex(input_vertex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:823](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L823)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d81ed50642d3e02d"></a>
## `latLngToCell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@const_LatLng` | — |
| `res` | `int` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error latLngToCell ( const LatLng * g , int res , H3Index * out )
```

**Native result:** `H3Error`.

**Upstream usage excerpt:**

```c
LatLng location;
location.lat = degsToRads(40.689167);
location.lng = degsToRads(-74.044444);
int resolution = 10;
H3Index indexed;
if (latLngToCell(&location, resolution, &indexed) != E_SUCCESS) {
    printf("Failed\n");
    return 1;
}
printf("The index is: %" PRIx64 "\n", indexed);

// Get the vertices of the H3 index.
CellBoundary boundary;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

**Call shape [`latLngToCell`](../geo.lm2#L3554):**

```lm2
geo\h3\latLngToCell(input_g input_res input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:234](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L234) · [index.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf491c4731dbb942"></a>
## `localIjToCell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `ij` | `@const_CoordIJ` | — |
| `mode` | `uint32_t` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error localIjToCell ( H3Index origin , const CoordIJ * ij , uint32_t mode , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`localIjToCell`](../geo.lm2#L3217):**

```lm2
geo\h3\localIjToCell(input_origin input_ij input_mode input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:862](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L862)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7856ce16ab390a59"></a>
## `maxFaceCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h3` | `H3Index` | — |
| `out` | `@int` | — |

**LMX result type:** `H3Error`.

```c
H3Error maxFaceCount ( H3Index h3 , int * out )
```

**Native result:** `H3Error`.

**Call shape [`maxFaceCount`](../geo.lm2#L3282):**

```lm2
geo\h3\maxFaceCount(input_h3 input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:688](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L688)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd976581dc68084a"></a>
## `maxGridDiskSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | — |
| `out` | `@int64_t` | — |

**LMX result type:** `H3Error`.

```c
H3Error maxGridDiskSize ( int k , int64_t * out )
```

**Native result:** `H3Error`.

**Upstream usage excerpt:**

```c
H3Index indexed = 0x8a2a1072b59ffffL;
// Distance away from the origin to find:
int k = 2;

int64_t maxNeighboring;
maxGridDiskSize(k, &maxNeighboring);
H3Index *neighboring = calloc(maxNeighboring, sizeof(H3Index));
gridDisk(indexed, k, neighboring);

printf("Neighbors:\n");
for (int i = 0; i < maxNeighboring; i++) {
    // Some indexes may be 0 to indicate fewer than the maximum
    // number of indexes.
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

**Call shape [`maxGridDiskSize`](../geo.lm2#L3380):**

```lm2
geo\h3\maxGridDiskSize(input_k input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:259](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L259) · [neighbors.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/neighbors.c#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2e3d0bbfc419643b"></a>
## `maxGridRingSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | — |
| `out` | `@int64_t` | — |

**LMX result type:** `H3Error`.

```c
H3Error maxGridRingSize ( int k , int64_t * out )
```

**Native result:** `H3Error`.

**Call shape [`maxGridRingSize`](../geo.lm2#L3386):**

```lm2
geo\h3\maxGridRingSize(input_k input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:299](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L299)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_184917989a2e6a8e"></a>
## `maxPolygonToCellsSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `geoPolygon` | `@const_GeoPolygon` | — |
| `res` | `int` | — |
| `flags` | `uint32_t` | — |
| `out` | `@int64_t` | — |

**LMX result type:** `H3Error`.

```c
H3Error maxPolygonToCellsSize ( const GeoPolygon * geoPolygon , int res , uint32_t flags , int64_t * out )
```

**Native result:** `H3Error`.

**Call shape [`maxPolygonToCellsSize`](../geo.lm2#L3463):**

```lm2
geo\h3\maxPolygonToCellsSize(input_geoPolygon input_res input_flags input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:313](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L313)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c219833ef68684a4"></a>
## `maxPolygonToCellsSizeExperimental`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `polygon` | `@const_GeoPolygon` | — |
| `res` | `int` | — |
| `flags` | `uint32_t` | — |
| `out` | `@int64_t` | — |

**LMX result type:** `H3Error`.

```c
H3Error maxPolygonToCellsSizeExperimental ( const GeoPolygon * polygon , int res , uint32_t flags , int64_t * out )
```

**Native result:** `H3Error`.

**Call shape [`maxPolygonToCellsSizeExperimental`](../geo.lm2#L3478):**

```lm2
geo\h3\maxPolygonToCellsSizeExperimental(input_polygon input_res input_flags input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:329](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L329)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e0a76693bbd8bf53"></a>
## `originToDirectedEdges`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | — |
| `edges` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error originToDirectedEdges ( H3Index origin , H3Index * edges )
```

**Native result:** `H3Error`.

**Call shape [`originToDirectedEdges`](../geo.lm2#L3139):**

```lm2
geo\h3\originToDirectedEdges(input_origin input_edges)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:761](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L761)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b5117897b2caca08"></a>
## `pentagonCount`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int pentagonCount ( void )
```

**Native result:** `int`.

**Call shape [`pentagonCount`](../geo.lm2#L3563):**

```lm2
geo\h3\pentagonCount()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [h3api.h.in:501](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L501)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e050cc2764f77753"></a>
## `polygonToCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `geoPolygon` | `@const_GeoPolygon` | — |
| `res` | `int` | — |
| `flags` | `uint32_t` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error polygonToCells ( const GeoPolygon * geoPolygon , int res , uint32_t flags , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`polygonToCells`](../geo.lm2#L3447):**

```lm2
geo\h3\polygonToCells(input_geoPolygon input_res input_flags input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:318](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L318)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1db77bd830cba99e"></a>
## `polygonToCellsExperimental`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `polygon` | `@const_GeoPolygon` | — |
| `res` | `int` | — |
| `flags` | `uint32_t` | — |
| `size` | `int64_t` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error polygonToCellsExperimental ( const GeoPolygon * polygon , int res , uint32_t flags , int64_t size , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`polygonToCellsExperimental`](../geo.lm2#L3431):**

```lm2
geo\h3\polygonToCellsExperimental(input_polygon input_res input_flags input_size input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:333](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L333)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_18a4a69943cea89d"></a>
## `radsToDegs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `radians` | `double` | — |

**LMX result type:** `double`.

```c
double radsToDegs ( double radians )
```

**Native result:** `double`.

**Upstream usage excerpt:**

```c

    CellBoundary boundary;
    directedEdgeToBoundary(edge, &boundary);
    for (int v = 0; v < boundary.numVerts; v++) {
        printf("Edge vertex #%d: %lf, %lf\n", v,
               radsToDegs(boundary.verts[v].lat),
               radsToDegs(boundary.verts[v].lng));
    }
    // Output:
    // The edge is 16a2a1072b59ffff
    // Edge vertex #0: 40.690059, -74.044152
    // Edge vertex #1: 40.689908, -74.045062
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

**Call shape [`radsToDegs`](../geo.lm2#L2826):**

```lm2
geo\h3\radsToDegs(input_radians)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:364](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L364) · [edge.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cb5557d3d9934e9a"></a>
## `res0CellCount`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int res0CellCount ( void )
```

**Native result:** `int`.

**Call shape [`res0CellCount`](../geo.lm2#L3568):**

```lm2
geo\h3\res0CellCount()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [h3api.h.in:490](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L490)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc3faceedced63bf"></a>
## `reverseDirectedEdge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error reverseDirectedEdge ( H3Index edge , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`reverseDirectedEdge`](../geo.lm2#L3128):**

```lm2
geo\h3\reverseDirectedEdge(input_edge input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:780](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L780)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e0c6888c45e6c9a"></a>
## `stringToH3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | — |
| `out` | `@H3Index` | — |

**LMX result type:** `H3Error`.

```c
H3Error stringToH3 ( const char * str , H3Index * out )
```

**Native result:** `H3Error`.

**Upstream usage excerpt:**

```c
}

int main(int argc, char *argv[]) {
    // 1455 Market St @ resolution 15
    H3Index h3HQ1 = 0;
    stringToH3("8f2830828052d25", &h3HQ1);
    // 555 Market St @ resolution 15
    H3Index h3HQ2 = 0;
    stringToH3("8f283082a30e623", &h3HQ2);

    LatLng geoHQ1 = {0};
    LatLng geoHQ2 = {0};
    cellToLatLng(h3HQ1, &geoHQ1);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

**Call shape [`stringToH3`](../geo.lm2#L3294):**

```lm2
geo\h3\stringToH3(input_str input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:554](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L554) · [distance.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/distance.c#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2dc53834cea3e3c3"></a>
## `uncompactCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compactedSet` | `@const_H3Index` | — |
| `numCompacted` | `const_int64_t` | — |
| `outSet` | `@H3Index` | — |
| `numOut` | `const_int64_t` | — |
| `res` | `const_int` | — |

**LMX result type:** `H3Error`.

```c
H3Error uncompactCells ( const H3Index * compactedSet , const int64_t numCompacted , H3Index * outSet , const int64_t numOut , const int res )
```

**Native result:** `H3Error`.

**Upstream usage excerpt:**

```c
int64_t uncompactedSize;
H3Error err2 = uncompactCellsSize(compacted, inputSize, uncompactRes,
                                  &uncompactedSize);
assert(err2 == E_SUCCESS);
H3Index *uncompacted = calloc(uncompactedSize, sizeof(H3Index));
int err3 = uncompactCells(compacted, compactedCount, uncompacted,
                          uncompactedSize, uncompactRes);
// An error case could happen if the output array is too small, or indexes
// have a higher resolution than uncompactRes.
assert(err3 == E_SUCCESS);

int uncompactedCount = 0;
printf("Uncompacted:\n");
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

**Call shape [`uncompactCells`](../geo.lm2#L3512):**

```lm2
geo\h3\uncompactCells(input_compactedSet input_numCompacted input_outSet input_numOut input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:661](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L661) · [compactCells.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L58)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24aa6b1d4314f7e9"></a>
## `uncompactCellsSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compactedSet` | `@const_H3Index` | — |
| `numCompacted` | `const_int64_t` | — |
| `res` | `const_int` | — |
| `out` | `@int64_t` | — |

**LMX result type:** `H3Error`.

```c
H3Error uncompactCellsSize ( const H3Index * compactedSet , const int64_t numCompacted , const int res , int64_t * out )
```

**Native result:** `H3Error`.

**Upstream usage excerpt:**

```c
}
printf("Compacted to %d indexes.\n", compactedCount);

int uncompactRes = 10;
int64_t uncompactedSize;
H3Error err2 = uncompactCellsSize(compacted, inputSize, uncompactRes,
                                  &uncompactedSize);
assert(err2 == E_SUCCESS);
H3Index *uncompacted = calloc(uncompactedSize, sizeof(H3Index));
int err3 = uncompactCells(compacted, compactedCount, uncompacted,
                          uncompactedSize, uncompactRes);
// An error case could happen if the output array is too small, or indexes
// have a higher resolution than uncompactRes.
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

**Call shape [`uncompactCellsSize`](../geo.lm2#L3494):**

```lm2
geo\h3\uncompactCellsSize(input_compactedSet input_numCompacted input_res input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:656](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L656) · [compactCells.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5f918e1cda055832"></a>
## `vertexToLatLng`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vertex` | `H3Index` | — |
| `point` | `@LatLng` | — |

**LMX result type:** `H3Error`.

```c
H3Error vertexToLatLng ( H3Index vertex , LatLng * point )
```

**Native result:** `H3Error`.

**Call shape [`vertexToLatLng`](../geo.lm2#L3187):**

```lm2
geo\h3\vertexToLatLng(input_vertex input_point)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h3api.h.in:815](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L815)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
