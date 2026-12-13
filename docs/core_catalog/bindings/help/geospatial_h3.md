# geospatial:h3 — method reference

Pinned source version: `4.6.0`. License: Apache-2.0.

<a id="example"></a>
## LMX example · `degsToRads`

The input coordinates use degrees and H3 expects radians. Convert the latitude of a point on the equator.

```lm2
EquatorLatitude:
    return: double
    run:
        double: degrees := 0.0
        return: geo\h3\degsToRads(degrees)
```

A latitude of zero stays zero. Apply the same conversion to longitude when preparing the coordinate pair.

[`degsToRads`](#method-capi_3932e2695b69a859)

## Practical examples

- [Aggregating an H3 cell to its parent](#scenario-more_science_cell_parent_aggregation)

## Function examples

[`getBaseCellNumber`](#worked-capi_31873a8f9b583c71) · [`getHexagonEdgeLengthAvgM`](#worked-capi_aea13d36c02cf902) · [`isValidVertex`](#worked-capi_503af3039c6f7c7a) · [`maxPolygonToCellsSize`](#worked-capi_184917989a2e6a8e)

[`radsToDegs`](#worked-capi_18a4a69943cea89d)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_f066040a58337ee6"></a>
## `areNeighborCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `destination` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `out` | `@int` | Receives whether the two cells share an edge. † |

**LMX result type:** `H3Error`.

```c
H3Error areNeighborCells ( H3Index origin , H3Index destination , int * out )
```

**Native result:** `H3Error`.

**Call shape [`areNeighborCells`](../geo.lm2#L2855):**

```lm2
geo\h3\areNeighborCells(input_origin input_destination input_out)
```

**C implementation:** [directedEdge.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-38)

Source: [h3api.h.in:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-699) · [LMX adapter: geo.lm2:2846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2846)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:699 (h3: areNeighborCells)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-699) · [LMX adapter: geo.lm2:2846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2846)


<a id="method-capi_3e51d32ced145ca7"></a>
## `cellAreaKm2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `out` | `@double` | Receives the cell area in square kilometres. † |

**LMX result type:** `H3Error`.

```c
H3Error cellAreaKm2 ( H3Index h , double * out )
```

**Native result:** `H3Error`.

**Call shape [`cellAreaKm2`](../geo.lm2#L3241):**

```lm2
geo\h3\cellAreaKm2(input_h input_out)
```

**C implementation:** [area.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=en#line-210)

Source: [h3api.h.in:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-405) · [LMX adapter: geo.lm2:3234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3234)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:405 (h3: cellAreaKm2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-405) · [LMX adapter: geo.lm2:3234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3234)


<a id="method-capi_333076c0a581afb8"></a>
## `cellAreaM2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `out` | `@double` | Receives the cell area in square metres. † |

**LMX result type:** `H3Error`.

```c
H3Error cellAreaM2 ( H3Index h , double * out )
```

**Native result:** `H3Error`.

**Call shape [`cellAreaM2`](../geo.lm2#L3247):**

```lm2
geo\h3\cellAreaM2(input_h input_out)
```

**C implementation:** [area.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=en#line-225)

Source: [h3api.h.in:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-408) · [LMX adapter: geo.lm2:3234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3234)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:408 (h3: cellAreaM2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-408) · [LMX adapter: geo.lm2:3234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3234)


<a id="method-capi_2103ceac69c8bbee"></a>
## `cellAreaRads2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `out` | `@double` | Receives the cell area in steradians (square radians). † |

**LMX result type:** `H3Error`.

```c
H3Error cellAreaRads2 ( H3Index h , double * out )
```

**Native result:** `H3Error`.

**Call shape [`cellAreaRads2`](../geo.lm2#L3253):**

```lm2
geo\h3\cellAreaRads2(input_h input_out)
```

**C implementation:** [area.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=en#line-120)

Source: [h3api.h.in:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-401) · [LMX adapter: geo.lm2:3234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3234)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:401 (h3: cellAreaRads2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-401) · [LMX adapter: geo.lm2:3234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3234)


<a id="method-capi_8a2a8688257b6f2e"></a>
## `cellToBoundary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h3` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `gp` | `@CellBoundary` | Destination boundary containing the vertex count and geographic coordinates in radians. † |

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

Example license — Apache-2.0.

**Call shape [`cellToBoundary`](../geo.lm2#L3081):**

```lm2
geo\h3\cellToBoundary(input_h3 input_gp)
```

**C implementation:** [h3Index.c:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1211)

Source: [h3api.h.in:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-251) · [LMX adapter: geo.lm2:3074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3074) · [index.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Findex.c&lang=en#line-40)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:251 (h3: cellToBoundary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-251) · [LMX adapter: geo.lm2:3074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3074)


<a id="method-capi_24d3ff62be974c3b"></a>
## `cellToCenterChild`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `childRes` | `int` | Resolution of the requested descendant cells, from 0 to 15. † |
| `child` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error cellToCenterChild ( H3Index h , int childRes , H3Index * child )
```

**Native result:** `H3Error`.

**Call shape [`cellToCenterChild`](../geo.lm2#L2912):**

```lm2
geo\h3\cellToCenterChild(input_h input_childRes input_child)
```

**C implementation:** [h3Index.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-536)

Source: [h3api.h.in:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-616) · [LMX adapter: geo.lm2:2903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2903)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:616 (h3: cellToCenterChild)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-616) · [LMX adapter: geo.lm2:2903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2903)


<a id="method-capi_af917a3d95a1071f"></a>
## `cellToChildPos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `child` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `parentRes` | `int` | Resolution of the ancestor cell used for the hierarchy operation. † |
| `out` | `@int64_t` | Receives the cell's position in the ordered children of the selected ancestor. † |

**LMX result type:** `H3Error`.

```c
H3Error cellToChildPos ( H3Index child , int parentRes , int64_t * out )
```

**Native result:** `H3Error`.

**Call shape [`cellToChildPos`](../geo.lm2#L3045):**

```lm2
geo\h3\cellToChildPos(input_child input_parentRes input_out)
```

**C implementation:** [h3Index.c:1387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1387)

Source: [h3api.h.in:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-626) · [LMX adapter: geo.lm2:3036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3036)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:626 (h3: cellToChildPos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-626) · [LMX adapter: geo.lm2:3036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3036)


<a id="method-capi_ce305b84260d8c92"></a>
## `cellToChildren`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `childRes` | `int` | Resolution of the requested descendant cells, from 0 to 15. † |
| `children` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error cellToChildren ( H3Index h , int childRes , H3Index * children )
```

**Native result:** `H3Error`.

**Call shape [`cellToChildren`](../geo.lm2#L2925):**

```lm2
geo\h3\cellToChildren(input_h input_childRes input_children)
```

**C implementation:** [h3Index.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-499)

Source: [h3api.h.in:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-606) · [LMX adapter: geo.lm2:2916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2916)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:606 (h3: cellToChildren)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-606) · [LMX adapter: geo.lm2:2916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2916)


<a id="method-capi_35d29cbc456ab3eb"></a>
## `cellToChildrenSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `childRes` | `int` | Resolution of the requested descendant cells, from 0 to 15. † |
| `out` | `@int64_t` | Receives the number of descendants at the requested resolution. † |

**LMX result type:** `H3Error`.

```c
H3Error cellToChildrenSize ( H3Index h , int childRes , int64_t * out )
```

**Native result:** `H3Error`.

**Call shape [`cellToChildrenSize`](../geo.lm2#L3058):**

```lm2
geo\h3\cellToChildrenSize(input_h input_childRes input_out)
```

**C implementation:** [h3Index.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-460)

Source: [h3api.h.in:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-602) · [LMX adapter: geo.lm2:3049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3049)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:602 (h3: cellToChildrenSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-602) · [LMX adapter: geo.lm2:3049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3049)


<a id="method-capi_a55975fb79c71cfe"></a>
## `cellToLatLng`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h3` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `g` | `@LatLng` | Geographic latitude/longitude coordinate. † |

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

Example license — Apache-2.0.

**Call shape [`cellToLatLng`](../geo.lm2#L3165):**

```lm2
geo\h3\cellToLatLng(input_h3 input_g)
```

**C implementation:** [h3Index.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1195)

Source: [h3api.h.in:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-243) · [LMX adapter: geo.lm2:3158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3158) · [index.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Findex.c&lang=en#line-54)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:243 (h3: cellToLatLng)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-243) · [LMX adapter: geo.lm2:3158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3158)


<a id="method-capi_44dcf5cef7bc75fa"></a>
## `cellToLocalIj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `h3` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `mode` | `uint32_t` | Coordinate-conversion mode, currently required to be zero. † |
| `out` | `@CoordIJ` | Receives local integer I/J grid coordinates relative to the origin cell. † |

**LMX result type:** `H3Error`.

```c
H3Error cellToLocalIj ( H3Index origin , H3Index h3 , uint32_t mode , CoordIJ * out )
```

**Native result:** `H3Error`.

**Call shape [`cellToLocalIj`](../geo.lm2#L2898):**

```lm2
geo\h3\cellToLocalIj(input_origin input_h3 input_mode input_out)
```

**C implementation:** [localij.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-536)

Source: [h3api.h.in:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-853) · [LMX adapter: geo.lm2:2887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2887)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:853 (h3: cellToLocalIj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-853) · [LMX adapter: geo.lm2:2887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2887)


<a id="method-capi_bd4a8e78ad46336b"></a>
## `cellToParent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `parentRes` | `int` | Resolution of the ancestor cell used for the hierarchy operation. † |
| `parent` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error cellToParent ( H3Index h , int parentRes , H3Index * parent )
```

**Native result:** `H3Error`.

**Call shape [`cellToParent`](../geo.lm2#L2938):**

```lm2
geo\h3\cellToParent(input_h input_parentRes input_parent)
```

**C implementation:** [h3Index.c:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-416)

Source: [h3api.h.in:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-592) · [LMX adapter: geo.lm2:2929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2929)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:592 (h3: cellToParent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-592) · [LMX adapter: geo.lm2:2929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2929)

<a id="scenario-more_science_cell_parent_aggregation"></a>
**Aggregating an H3 cell to its parent**

The identifier 8928308280fffff denotes an H3 cell at resolution 9. Find its resolution-7 parent to group data into larger areas.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/geospatial_h3.lm2"

CellParentAggregation:
    return: int
    run:
        geo\h3\H3Index: cell
        geo\h3\H3Index: parent
        [17]char: text
        Standard\assert(geo\stringToH3("8928308280fffff" @cell) = H3Native\success())
        Standard\assert(geo\isValidCell(cell) && geo\getResolution(cell) = 9)
        Standard\assert(geo\cellToParent(cell 7 @parent) = H3Native\success())
        Standard\assert(geo\isValidCell(parent) && geo\getResolution(parent) = 7)
        Standard\assert(geo\h3ToString(parent @text[0] 17) = H3Native\success())
        Standard\assert(Standard\strcmp(@text[0] "872830828ffffff") = 0)
        Standard\puts("H3 resolution 9 -> 7: 8928308280fffff -> 872830828ffffff")
        return: 0
```

The parent identifier is 872830828ffffff. Check both cells’ validity, their resolutions, and the result’s string representation.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_cell_parent_aggregation.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_cell_parent_aggregation.lm3&lang=en&ref=main#line-1)


<a id="method-capi_3afc2e979db3e655"></a>
## `cellToVertex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `vertexNum` | `int` | Zero-based corner number within the cell boundary. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error cellToVertex ( H3Index origin , int vertexNum , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`cellToVertex`](../geo.lm2#L2985):**

```lm2
geo\h3\cellToVertex(input_origin input_vertexNum input_out)
```

**C implementation:** [vertex.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-213)

Source: [h3api.h.in:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-788) · [LMX adapter: geo.lm2:2976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2976)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:788 (h3: cellToVertex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-788) · [LMX adapter: geo.lm2:2976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2976)


<a id="method-capi_64e6a615579121e0"></a>
## `cellToVertexes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `vertexes` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error cellToVertexes ( H3Index origin , H3Index * vertexes )
```

**Native result:** `H3Error`.

**Call shape [`cellToVertexes`](../geo.lm2#L3139):**

```lm2
geo\h3\cellToVertexes(input_origin input_vertexes)
```

**C implementation:** [vertex.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-301)

Source: [h3api.h.in:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-797) · [LMX adapter: geo.lm2:3132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3132)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:797 (h3: cellToVertexes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-797) · [LMX adapter: geo.lm2:3132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3132)


<a id="method-capi_bba38623cb312db4"></a>
## `cellsToDirectedEdge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `destination` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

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

Example license — Apache-2.0.

**Call shape [`cellsToDirectedEdge`](../geo.lm2#L2828):**

```lm2
geo\h3\cellsToDirectedEdge(input_origin input_destination input_out)
```

**C implementation:** [directedEdge.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-132)

Source: [h3api.h.in:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-709) · [LMX adapter: geo.lm2:2819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2819) · [edge.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fedge.c&lang=en#line-30)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:709 (h3: cellsToDirectedEdge)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-709) · [LMX adapter: geo.lm2:2819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2819)


<a id="method-capi_753a9c285912854e"></a>
## `cellsToLinkedMultiPolygon`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h3Set` | `const: @H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `numHexes` | `const: int` | Number of input H3 cell indices. † |
| `out` | `@LinkedGeoPolygon` | Destination linked polygon structure receiving outer loops and holes. † |

**LMX result type:** `H3Error`.

```c
H3Error cellsToLinkedMultiPolygon ( const H3Index * h3Set , const int numHexes , LinkedGeoPolygon * out )
```

**Native result:** `H3Error`.

**Call shape [`cellsToLinkedMultiPolygon`](../geo.lm2#L3521):**

```lm2
geo\h3\cellsToLinkedMultiPolygon(input_h3Set input_numHexes input_out)
```

**C implementation:** [algos.c:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-1193)

Source: [h3api.h.in:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-343) · [LMX adapter: geo.lm2:3512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3512)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:343 (h3: cellsToLinkedMultiPolygon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-343) · [LMX adapter: geo.lm2:3512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3512)


<a id="method-capi_dfe68878f3b85f2b"></a>
## `childPosToCell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `childPos` | `int64_t` | Ordered descendant position identifying a child at the requested resolution. † |
| `parent` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `childRes` | `int` | Resolution of the requested descendant cells, from 0 to 15. † |
| `child` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error childPosToCell ( int64_t childPos , H3Index parent , int childRes , H3Index * child )
```

**Native result:** `H3Error`.

**Call shape [`childPosToCell`](../geo.lm2#L3299):**

```lm2
geo\h3\childPosToCell(input_childPos input_parent input_childRes input_child)
```

**C implementation:** [h3Index.c:1467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1467)

Source: [h3api.h.in:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-636) · [LMX adapter: geo.lm2:3288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3288)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:636 (h3: childPosToCell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-636) · [LMX adapter: geo.lm2:3288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3288)


<a id="method-capi_f6eeb618b6eec915"></a>
## `compactCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h3Set` | `const: @H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `compactedSet` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `numHexes` | `const: int64_t` | Number of input H3 cell indices. † |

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

Example license — Apache-2.0.

**Call shape [`compactCells`](../geo.lm2#L3535):**

```lm2
geo\h3\compactCells(input_h3Set input_compactedSet input_numHexes)
```

**C implementation:** [h3Index.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-556)

Source: [h3api.h.in:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-645) · [LMX adapter: geo.lm2:3526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3526) · [compactCells.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2FcompactCells.c&lang=en#line-38)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:645 (h3: compactCells)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-645) · [LMX adapter: geo.lm2:3526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3526)


<a id="method-capi_266e7c3c6efa36af"></a>
## `constructCell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | H3 grid resolution from 0 for the coarsest cells to 15 for the finest. † |
| `baseCellNumber` | `int` | Base-cell number selecting the root cell of the index hierarchy. † |
| `digits` | `const: @int` | Resolution-by-resolution child-direction digits forming the cell index. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error constructCell ( int res , int baseCellNumber , const int * digits , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`constructCell`](../geo.lm2#L3315):**

```lm2
geo\h3\constructCell(input_res input_baseCellNumber input_digits input_out)
```

**C implementation:** [h3Index.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-135)

Source: [h3api.h.in:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-545) · [LMX adapter: geo.lm2:3304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3304)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:545 (h3: constructCell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-545) · [LMX adapter: geo.lm2:3304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3304)


<a id="method-capi_3932e2695b69a859"></a>
## `degsToRads`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `degrees` | `double` | Angle in degrees to convert to radians. † |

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

Example license — Apache-2.0.

**Call shape [`degsToRads`](../geo.lm2#L2805):**

```lm2
geo\h3\degsToRads(input_degrees)
```

**C implementation:** [latLng.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-101)

Source: [h3api.h.in:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-356) · [LMX adapter: geo.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2800) · [index.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Findex.c&lang=en#line-28)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:356 (h3: degsToRads)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-356) · [LMX adapter: geo.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2800)


<a id="method-capi_0a6b17b8e1d27366"></a>
## `describeH3Error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `H3Error` | H3 error code whose explanatory text is requested. † |

**LMX result type:** `const: @char`.

```c
const char * describeH3Error ( H3Error err )
```

**Native result:** `const char *`.

**Call shape [`describeH3Error`](../geo.lm2#L2712):**

```lm2
geo\h3\describeH3Error(input_err)
```

**C implementation:** [h3Index.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-74)

Source: [h3api.h.in:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-121) · [LMX adapter: geo.lm2:2707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2707)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:121 (h3: describeH3Error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-121) · [LMX adapter: geo.lm2:2707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2707)


<a id="method-capi_9ee9eb243831f7d9"></a>
## `destroyLinkedMultiPolygon`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `polygon` | `@LinkedGeoPolygon` | Linked geographic polygon structure whose allocated loops and vertices are released. † |

```c
void destroyLinkedMultiPolygon ( LinkedGeoPolygon * polygon )
```

**Native result:** `void`.

**Call shape [`destroyLinkedMultiPolygon`](../geo.lm2#L3583):**

```lm2
geo\h3\destroyLinkedMultiPolygon(input_polygon)
```

**C implementation:** [linkedGeo.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlinkedGeo.c&lang=en#line-112)

Source: [h3api.h.in:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-348) · [LMX adapter: geo.lm2:3578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3578)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:348 (h3: destroyLinkedMultiPolygon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-348) · [LMX adapter: geo.lm2:3578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3578)


<a id="method-capi_39b7c8592f8646ad"></a>
## `directedEdgeToBoundary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `gb` | `@CellBoundary` | Destination boundary containing the vertex count and geographic coordinates in radians. † |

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

Example license — Apache-2.0.

**Call shape [`directedEdgeToBoundary`](../geo.lm2#L3070):**

```lm2
geo\h3\directedEdgeToBoundary(input_edge input_gb)
```

**C implementation:** [directedEdge.c:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-258)

Source: [h3api.h.in:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-770) · [LMX adapter: geo.lm2:3063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3063) · [edge.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fedge.c&lang=en#line-34)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:770 (h3: directedEdgeToBoundary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-770) · [LMX adapter: geo.lm2:3063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3063)


<a id="method-capi_221d20f1c61f282c"></a>
## `directedEdgeToCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `originDestination` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error directedEdgeToCells ( H3Index edge , H3Index * originDestination )
```

**Native result:** `H3Error`.

**Call shape [`directedEdgeToCells`](../geo.lm2#L3094):**

```lm2
geo\h3\directedEdgeToCells(input_edge input_originDestination)
```

**C implementation:** [directedEdge.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-214)

Source: [h3api.h.in:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-750) · [LMX adapter: geo.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3086)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:750 (h3: directedEdgeToCells)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-750) · [LMX adapter: geo.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3086)


<a id="method-capi_125de1f9af5be43f"></a>
## `edgeLengthKm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `length` | `@double` | Receives the directed-edge length in kilometres. † |

**LMX result type:** `H3Error`.

```c
H3Error edgeLengthKm ( H3Index edge , double * length )
```

**Native result:** `H3Error`.

**Call shape [`edgeLengthKm`](../geo.lm2#L3218):**

```lm2
geo\h3\edgeLengthKm(input_edge input_length)
```

**C implementation:** [latLng.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-318)

Source: [h3api.h.in:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-430) · [LMX adapter: geo.lm2:3211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3211)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:430 (h3: edgeLengthKm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-430) · [LMX adapter: geo.lm2:3211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3211)


<a id="method-capi_54ac056232976556"></a>
## `edgeLengthM`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `length` | `@double` | Receives the directed-edge length in metres. † |

**LMX result type:** `H3Error`.

```c
H3Error edgeLengthM ( H3Index edge , double * length )
```

**Native result:** `H3Error`.

**Call shape [`edgeLengthM`](../geo.lm2#L3224):**

```lm2
geo\h3\edgeLengthM(input_edge input_length)
```

**C implementation:** [latLng.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-331)

Source: [h3api.h.in:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-433) · [LMX adapter: geo.lm2:3211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3211)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:433 (h3: edgeLengthM)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-433) · [LMX adapter: geo.lm2:3211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3211)


<a id="method-capi_7a345aaa22f0f387"></a>
## `edgeLengthRads`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `length` | `@double` | Receives the directed-edge angular length in radians. † |

**LMX result type:** `H3Error`.

```c
H3Error edgeLengthRads ( H3Index edge , double * length )
```

**Native result:** `H3Error`.

**Call shape [`edgeLengthRads`](../geo.lm2#L3230):**

```lm2
geo\h3\edgeLengthRads(input_edge input_length)
```

**C implementation:** [latLng.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-294)

Source: [h3api.h.in:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-427) · [LMX adapter: geo.lm2:3211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3211)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:427 (h3: edgeLengthRads)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-427) · [LMX adapter: geo.lm2:3211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3211)


<a id="method-capi_72b0185b62bb82c8"></a>
## `edgeToVertexes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `v1` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `v2` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error edgeToVertexes ( H3Index edge , H3Index * v1 , H3Index * v2 )
```

**Native result:** `H3Error`.

**Call shape [`edgeToVertexes`](../geo.lm2#L3153):**

```lm2
geo\h3\edgeToVertexes(input_edge input_v1 input_v2)
```

**C implementation:** [vertex.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-327)

Source: [h3api.h.in:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-806) · [LMX adapter: geo.lm2:3144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3144)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:806 (h3: edgeToVertexes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-806) · [LMX adapter: geo.lm2:3144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3144)


<a id="method-capi_31873a8f9b583c71"></a>
## `getBaseCellNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `int`.

```c
int getBaseCellNumber ( H3Index h )
```

**Native result:** `int`.

**Call shape [`getBaseCellNumber`](../geo.lm2#L2741):**

```lm2
geo\h3\getBaseCellNumber(input_h)
```

<a id="worked-capi_31873a8f9b583c71"></a>
**LMX example · `getBaseCellNumber`**

Compare the result of `getBaseCellNumber` with a threshold of 16, including the boundary.

```lm2
int: measured := geo\h3\getBaseCellNumber(h)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [h3Index.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-98)

Source: [h3api.h.in:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-524) · [LMX adapter: geo.lm2:2736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:524 (h3: getBaseCellNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-524) · [LMX adapter: geo.lm2:2736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)


<a id="method-capi_50729cf5a7c770b4"></a>
## `getDirectedEdgeDestination`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error getDirectedEdgeDestination ( H3Index edge , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`getDirectedEdgeDestination`](../geo.lm2#L3105):**

```lm2
geo\h3\getDirectedEdgeDestination(input_edge input_out)
```

**C implementation:** [directedEdge.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-172)

Source: [h3api.h.in:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-739) · [LMX adapter: geo.lm2:3098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3098)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:739 (h3: getDirectedEdgeDestination)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-739) · [LMX adapter: geo.lm2:3098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3098)


<a id="method-capi_b0cec00ece02e716"></a>
## `getDirectedEdgeOrigin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error getDirectedEdgeOrigin ( H3Index edge , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`getDirectedEdgeOrigin`](../geo.lm2#L3111):**

```lm2
geo\h3\getDirectedEdgeOrigin(input_edge input_out)
```

**C implementation:** [directedEdge.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-156)

Source: [h3api.h.in:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-729) · [LMX adapter: geo.lm2:3098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3098)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:729 (h3: getDirectedEdgeOrigin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-729) · [LMX adapter: geo.lm2:3098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3098)


<a id="method-capi_8ab747714572200e"></a>
## `getHexagonAreaAvgKm2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | H3 grid resolution from 0 for the coarsest cells to 15 for the finest. † |
| `out` | `@double` | Storage for the result produced by the operation. † |

**LMX result type:** `H3Error`.

```c
H3Error getHexagonAreaAvgKm2 ( int res , double * out )
```

**Native result:** `H3Error`.

**Call shape [`getHexagonAreaAvgKm2`](../geo.lm2#L3339):**

```lm2
geo\h3\getHexagonAreaAvgKm2(input_res input_out)
```

**C implementation:** [latLng.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-223)

Source: [h3api.h.in:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-390) · [LMX adapter: geo.lm2:3332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:390 (h3: getHexagonAreaAvgKm2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-390) · [LMX adapter: geo.lm2:3332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)


<a id="method-capi_89ee8c7c1488fff2"></a>
## `getHexagonAreaAvgM2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | H3 grid resolution from 0 for the coarsest cells to 15 for the finest. † |
| `out` | `@double` | Storage for the result produced by the operation. † |

**LMX result type:** `H3Error`.

```c
H3Error getHexagonAreaAvgM2 ( int res , double * out )
```

**Native result:** `H3Error`.

**Call shape [`getHexagonAreaAvgM2`](../geo.lm2#L3345):**

```lm2
geo\h3\getHexagonAreaAvgM2(input_res input_out)
```

**C implementation:** [latLng.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-238)

Source: [h3api.h.in:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-393) · [LMX adapter: geo.lm2:3332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:393 (h3: getHexagonAreaAvgM2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-393) · [LMX adapter: geo.lm2:3332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)


<a id="method-capi_0ef3b135ec9247be"></a>
## `getHexagonEdgeLengthAvgKm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | H3 grid resolution from 0 for the coarsest cells to 15 for the finest. † |
| `out` | `@double` | Storage for the result produced by the operation. † |

**LMX result type:** `H3Error`.

```c
H3Error getHexagonEdgeLengthAvgKm ( int res , double * out )
```

**Native result:** `H3Error`.

**Call shape [`getHexagonEdgeLengthAvgKm`](../geo.lm2#L3351):**

```lm2
geo\h3\getHexagonEdgeLengthAvgKm(input_res input_out)
```

**C implementation:** [latLng.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-253)

Source: [h3api.h.in:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-416) · [LMX adapter: geo.lm2:3332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:416 (h3: getHexagonEdgeLengthAvgKm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-416) · [LMX adapter: geo.lm2:3332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)


<a id="method-capi_aea13d36c02cf902"></a>
## `getHexagonEdgeLengthAvgM`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | H3 grid resolution from 0 for the coarsest cells to 15 for the finest. † |
| `out` | `@double` | Storage for the result produced by the operation. † |

**LMX result type:** `H3Error`.

```c
H3Error getHexagonEdgeLengthAvgM ( int res , double * out )
```

**Native result:** `H3Error`.

**Call shape [`getHexagonEdgeLengthAvgM`](../geo.lm2#L3357):**

```lm2
geo\h3\getHexagonEdgeLengthAvgM(input_res input_out)
```

<a id="worked-capi_aea13d36c02cf902"></a>
**LMX example · `getHexagonEdgeLengthAvgM`**

Collect the inputs of `getHexagonEdgeLengthAvgM` in one method description.

```lm2
ReadGetHexagonEdgeLengthAvgM:
    int: res
    @double: givenOut
    return: geo\h3\H3Error
    run:
        return: geo\h3\getHexagonEdgeLengthAvgM(res givenOut)
```

Calling `run` yields a `H3Error` value that another method of the same input type can receive.

**C implementation:** [latLng.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-266)

Source: [h3api.h.in:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-419) · [LMX adapter: geo.lm2:3332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:419 (h3: getHexagonEdgeLengthAvgM)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-419) · [LMX adapter: geo.lm2:3332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3332)


<a id="method-capi_60cd446ca5aea357"></a>
## `getIcosahedronFaces`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h3` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `out` | `@int` | Storage for the result produced by the operation. † |

**LMX result type:** `H3Error`.

```c
H3Error getIcosahedronFaces ( H3Index h3 , int * out )
```

**Native result:** `H3Error`.

**Call shape [`getIcosahedronFaces`](../geo.lm2#L3265):**

```lm2
geo\h3\getIcosahedronFaces(input_h3 input_out)
```

**C implementation:** [h3Index.c:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1249)

Source: [h3api.h.in:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-691) · [LMX adapter: geo.lm2:3258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3258)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:691 (h3: getIcosahedronFaces)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-691) · [LMX adapter: geo.lm2:3258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3258)


<a id="method-capi_51284a83e2fcf941"></a>
## `getIndexDigit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `res` | `int` | Hierarchy resolution whose child-direction digit is requested. † |
| `out` | `@int` | Storage for the result produced by the operation. † |

**LMX result type:** `H3Error`.

```c
H3Error getIndexDigit ( H3Index h , int res , int * out )
```

**Native result:** `H3Error`.

**Call shape [`getIndexDigit`](../geo.lm2#L3031):**

```lm2
geo\h3\getIndexDigit(input_h input_res input_out)
```

**C implementation:** [h3Index.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-116)

Source: [h3api.h.in:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-535) · [LMX adapter: geo.lm2:3022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3022)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:535 (h3: getIndexDigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-535) · [LMX adapter: geo.lm2:3022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3022)


<a id="method-capi_956c9057ed34f8f3"></a>
## `getNumCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | H3 grid resolution from 0 for the coarsest cells to 15 for the finest. † |
| `out` | `@int64_t` | Storage for the result produced by the operation. † |

**LMX result type:** `H3Error`.

```c
H3Error getNumCells ( int res , int64_t * out )
```

**Native result:** `H3Error`.

**Call shape [`getNumCells`](../geo.lm2#L3386):**

```lm2
geo\h3\getNumCells(input_res input_out)
```

**C implementation:** [latLng.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-279)

Source: [h3api.h.in:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-482) · [LMX adapter: geo.lm2:3379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3379)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:482 (h3: getNumCells)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-482) · [LMX adapter: geo.lm2:3379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3379)


<a id="method-capi_4c8b23956a5abace"></a>
## `getPentagons`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `int` | H3 grid resolution from 0 for the coarsest cells to 15 for the finest. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error getPentagons ( int res , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`getPentagons`](../geo.lm2#L3327):**

```lm2
geo\h3\getPentagons(input_res input_out)
```

**C implementation:** [h3Index.c:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1337)

Source: [h3api.h.in:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-504) · [LMX adapter: geo.lm2:3320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3320)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:504 (h3: getPentagons)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-504) · [LMX adapter: geo.lm2:3320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3320)


<a id="method-capi_4f07fc1f9ab79720"></a>
## `getRes0Cells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error getRes0Cells ( H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`getRes0Cells`](../geo.lm2#L3573):**

```lm2
geo\h3\getRes0Cells(input_out)
```

**C implementation:** [baseCells.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FbaseCells.c&lang=en#line-931)

Source: [h3api.h.in:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-493) · [LMX adapter: geo.lm2:3568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3568)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:493 (h3: getRes0Cells)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-493) · [LMX adapter: geo.lm2:3568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3568)


<a id="method-capi_8e6b9f63e55b313d"></a>
## `getResolution`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `int`.

```c
int getResolution ( H3Index h )
```

**Native result:** `int`.

**Call shape [`getResolution`](../geo.lm2#L2746):**

```lm2
geo\h3\getResolution(input_h)
```

**C implementation:** [h3Index.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-87)

Source: [h3api.h.in:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-513) · [LMX adapter: geo.lm2:2736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:513 (h3: getResolution)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-513) · [LMX adapter: geo.lm2:2736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)


<a id="method-capi_76877a60f679d8ff"></a>
## `greatCircleDistanceKm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @LatLng` | Geographic latitude/longitude coordinate. † |
| `b` | `const: @LatLng` | Geographic latitude/longitude coordinate. † |

**LMX result type:** `double`.

```c
double greatCircleDistanceKm ( const LatLng * a , const LatLng * b )
```

**Native result:** `double`.

**Call shape [`greatCircleDistanceKm`](../geo.lm2#L3595):**

```lm2
geo\h3\greatCircleDistanceKm(input_a input_b)
```

**C implementation:** [latLng.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-199)

Source: [h3api.h.in:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-377) · [LMX adapter: geo.lm2:3588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3588)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:377 (h3: greatCircleDistanceKm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-377) · [LMX adapter: geo.lm2:3588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3588)


<a id="method-capi_23d24954330c976f"></a>
## `greatCircleDistanceM`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @LatLng` | Geographic latitude/longitude coordinate. † |
| `b` | `const: @LatLng` | Geographic latitude/longitude coordinate. † |

**LMX result type:** `double`.

```c
double greatCircleDistanceM ( const LatLng * a , const LatLng * b )
```

**Native result:** `double`.

**Call shape [`greatCircleDistanceM`](../geo.lm2#L3601):**

```lm2
geo\h3\greatCircleDistanceM(input_a input_b)
```

**C implementation:** [latLng.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-211)

Source: [h3api.h.in:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-381) · [LMX adapter: geo.lm2:3588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3588)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:381 (h3: greatCircleDistanceM)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-381) · [LMX adapter: geo.lm2:3588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3588)


<a id="method-capi_bee0d31ea285f2ba"></a>
## `greatCircleDistanceRads`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @LatLng` | Geographic latitude/longitude coordinate. † |
| `b` | `const: @LatLng` | Geographic latitude/longitude coordinate. † |

**LMX result type:** `double`.

```c
double greatCircleDistanceRads ( const LatLng * a , const LatLng * b )
```

**Native result:** `double`.

**Call shape [`greatCircleDistanceRads`](../geo.lm2#L3607):**

```lm2
geo\h3\greatCircleDistanceRads(input_a input_b)
```

**C implementation:** [latLng.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-171)

Source: [h3api.h.in:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-372) · [LMX adapter: geo.lm2:3588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3588)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:372 (h3: greatCircleDistanceRads)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-372) · [LMX adapter: geo.lm2:3588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3588)


<a id="method-capi_fc3c954075692378"></a>
## `gridDisk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `k` | `int` | Grid radius measured in cell-to-cell steps from the origin. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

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

Example license — Apache-2.0.

**Call shape [`gridDisk`](../geo.lm2#L2951):**

```lm2
geo\h3\gridDisk(input_origin input_k input_out)
```

**C implementation:** [algos.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-201)

Source: [h3api.h.in:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-281) · [LMX adapter: geo.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942) · [neighbors.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fneighbors.c&lang=en#line-33)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:281 (h3: gridDisk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-281) · [LMX adapter: geo.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942)


<a id="method-capi_df231f6cd707e666"></a>
## `gridDiskDistances`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `k` | `int` | Grid radius measured in cell-to-cell steps from the origin. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `distances` | `@int` | Output array of step distances corresponding to the returned cell indices. † |

**LMX result type:** `H3Error`.

```c
H3Error gridDiskDistances ( H3Index origin , int k , H3Index * out , int * distances )
```

**Native result:** `H3Error`.

**Call shape [`gridDiskDistances`](../geo.lm2#L3001):**

```lm2
geo\h3\gridDiskDistances(input_origin input_k input_out input_distances)
```

**C implementation:** [algos.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-222)

Source: [h3api.h.in:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-290) · [LMX adapter: geo.lm2:2990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2990)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:290 (h3: gridDiskDistances)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-290) · [LMX adapter: geo.lm2:2990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2990)


<a id="method-capi_b1ac80c3058d483a"></a>
## `gridDiskDistancesSafe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `k` | `int` | Grid radius measured in cell-to-cell steps from the origin. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `distances` | `@int` | Output array of step distances corresponding to the returned cell indices. † |

**LMX result type:** `H3Error`.

```c
H3Error gridDiskDistancesSafe ( H3Index origin , int k , H3Index * out , int * distances )
```

**Native result:** `H3Error`.

**Call shape [`gridDiskDistancesSafe`](../geo.lm2#L3009):**

```lm2
geo\h3\gridDiskDistancesSafe(input_origin input_k input_out input_distances)
```

**C implementation:** [algos.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-328)

Source: [h3api.h.in:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-273) · [LMX adapter: geo.lm2:2990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2990)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:273 (h3: gridDiskDistancesSafe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-273) · [LMX adapter: geo.lm2:2990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2990)


<a id="method-capi_2f19d7530c33aa03"></a>
## `gridDiskDistancesUnsafe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `k` | `int` | Grid radius measured in cell-to-cell steps from the origin. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `distances` | `@int` | Output array of step distances corresponding to the returned cell indices. † |

**LMX result type:** `H3Error`.

```c
H3Error gridDiskDistancesUnsafe ( H3Index origin , int k , H3Index * out , int * distances )
```

**Native result:** `H3Error`.

**Call shape [`gridDiskDistancesUnsafe`](../geo.lm2#L3017):**

```lm2
geo\h3\gridDiskDistancesUnsafe(input_origin input_k input_out input_distances)
```

**C implementation:** [algos.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-671)

Source: [h3api.h.in:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-267) · [LMX adapter: geo.lm2:2990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2990)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:267 (h3: gridDiskDistancesUnsafe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-267) · [LMX adapter: geo.lm2:2990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2990)


<a id="method-capi_f739fc4c8ebe7ee0"></a>
## `gridDiskUnsafe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `k` | `int` | Grid radius measured in cell-to-cell steps from the origin. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error gridDiskUnsafe ( H3Index origin , int k , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`gridDiskUnsafe`](../geo.lm2#L2958):**

```lm2
geo\h3\gridDiskUnsafe(input_origin input_k input_out)
```

**C implementation:** [algos.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-649)

Source: [h3api.h.in:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-262) · [LMX adapter: geo.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:262 (h3: gridDiskUnsafe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-262) · [LMX adapter: geo.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942)


<a id="method-capi_575e3033f7fd3a21"></a>
## `gridDisksUnsafe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h3Set` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `length` | `int` | Number of origin cells whose grid disks are generated. † |
| `k` | `int` | Grid radius measured in cell-to-cell steps from the origin. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error gridDisksUnsafe ( H3Index * h3Set , int length , int k , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`gridDisksUnsafe`](../geo.lm2#L3402):**

```lm2
geo\h3\gridDisksUnsafe(input_h3Set input_length input_k input_out)
```

**C implementation:** [algos.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-767)

Source: [h3api.h.in:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-277) · [LMX adapter: geo.lm2:3391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3391)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:277 (h3: gridDisksUnsafe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-277) · [LMX adapter: geo.lm2:3391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3391)


<a id="method-capi_5baf05c450c4bb59"></a>
## `gridDistance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `h3` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `distance` | `@int64_t` | Receives the shortest grid-step distance between the cells. † |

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

Example license — Apache-2.0.

**Call shape [`gridDistance`](../geo.lm2#L2869):**

```lm2
geo\h3\gridDistance(input_origin input_h3 input_distance)
```

**C implementation:** [localij.c:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-597)

Source: [h3api.h.in:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-831) · [LMX adapter: geo.lm2:2860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2860) · [distance.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fdistance.c&lang=en#line-65)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:831 (h3: gridDistance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-831) · [LMX adapter: geo.lm2:2860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2860)


<a id="method-capi_dd0aafced9f18e7d"></a>
## `gridPathCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `end` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error gridPathCells ( H3Index start , H3Index end , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`gridPathCells`](../geo.lm2#L2841):**

```lm2
geo\h3\gridPathCells(input_start input_end input_out)
```

**C implementation:** [localij.c:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-768)

Source: [h3api.h.in:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-844) · [LMX adapter: geo.lm2:2832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2832)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:844 (h3: gridPathCells)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-844) · [LMX adapter: geo.lm2:2832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2832)


<a id="method-capi_2c4d276507f722f1"></a>
## `gridPathCellsSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `end` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `size` | `@int64_t` | Receives the number of cells needed to store the grid path. † |

**LMX result type:** `H3Error`.

```c
H3Error gridPathCellsSize ( H3Index start , H3Index end , int64_t * size )
```

**Native result:** `H3Error`.

**Call shape [`gridPathCellsSize`](../geo.lm2#L2882):**

```lm2
geo\h3\gridPathCellsSize(input_start input_end input_size)
```

**C implementation:** [localij.c:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-624)

Source: [h3api.h.in:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-840) · [LMX adapter: geo.lm2:2873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2873)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:840 (h3: gridPathCellsSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-840) · [LMX adapter: geo.lm2:2873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2873)


<a id="method-capi_432ac1b89b76b0b2"></a>
## `gridRing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `k` | `int` | Grid radius measured in cell-to-cell steps from the origin. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error gridRing ( H3Index origin , int k , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`gridRing`](../geo.lm2#L2965):**

```lm2
geo\h3\gridRing(input_origin input_k input_out)
```

**C implementation:** [algos.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-369)

Source: [h3api.h.in:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-305) · [LMX adapter: geo.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:305 (h3: gridRing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-305) · [LMX adapter: geo.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942)


<a id="method-capi_68e10bdd4d951359"></a>
## `gridRingUnsafe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `k` | `int` | Grid radius measured in cell-to-cell steps from the origin. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error gridRingUnsafe ( H3Index origin , int k , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`gridRingUnsafe`](../geo.lm2#L2972):**

```lm2
geo\h3\gridRingUnsafe(input_origin input_k input_out)
```

**C implementation:** [algos.c:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-797)

Source: [h3api.h.in:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-302) · [LMX adapter: geo.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:302 (h3: gridRingUnsafe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-302) · [LMX adapter: geo.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2942)


<a id="method-capi_40e67fe347553716"></a>
## `h3ToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `sz` | `size_t` | Capacity of the textual index buffer in bytes, including the terminating zero. † |

**LMX result type:** `H3Error`.

```c
H3Error h3ToString ( H3Index h , char * str , size_t sz )
```

**Native result:** `H3Error`.

**Call shape [`h3ToString`](../geo.lm2#L3190):**

```lm2
geo\h3\h3ToString(input_h input_str input_sz)
```

**C implementation:** [h3Index.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-196)

Source: [h3api.h.in:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-562) · [LMX adapter: geo.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3181)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:562 (h3: h3ToString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-562) · [LMX adapter: geo.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3181)


<a id="method-capi_b10655bafa20744c"></a>
## `isPentagon`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `int`.

```c
int isPentagon ( H3Index h )
```

**Native result:** `int`.

**Call shape [`isPentagon`](../geo.lm2#L2751):**

```lm2
geo\h3\isPentagon(input_h)
```

**C implementation:** [h3Index.c:845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-845)

Source: [h3api.h.in:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-680) · [LMX adapter: geo.lm2:2736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:680 (h3: isPentagon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-680) · [LMX adapter: geo.lm2:2736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)


<a id="method-capi_610d238030215e20"></a>
## `isResClassIII`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `int`.

```c
int isResClassIII ( H3Index h )
```

**Native result:** `int`.

**Call shape [`isResClassIII`](../geo.lm2#L2756):**

```lm2
geo\h3\isResClassIII(input_h)
```

**C implementation:** [h3Index.c:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-838)

Source: [h3api.h.in:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-672) · [LMX adapter: geo.lm2:2736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:672 (h3: isResClassIII)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-672) · [LMX adapter: geo.lm2:2736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)


<a id="method-capi_0aeaebae5977e899"></a>
## `isValidCell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `int`.

```c
int isValidCell ( H3Index h )
```

**Native result:** `int`.

**Call shape [`isValidCell`](../geo.lm2#L2761):**

```lm2
geo\h3\isValidCell(input_h)
```

**C implementation:** [h3Index.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-343)

Source: [h3api.h.in:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-572) · [LMX adapter: geo.lm2:2736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:572 (h3: isValidCell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-572) · [LMX adapter: geo.lm2:2736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)


<a id="method-capi_ca90ebd573a554e3"></a>
## `isValidDirectedEdge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `int`.

```c
int isValidDirectedEdge ( H3Index edge )
```

**Native result:** `int`.

**Call shape [`isValidDirectedEdge`](../geo.lm2#L2732):**

```lm2
geo\h3\isValidDirectedEdge(input_edge)
```

**C implementation:** [directedEdge.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-189)

Source: [h3api.h.in:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-719) · [LMX adapter: geo.lm2:2727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2727)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:719 (h3: isValidDirectedEdge)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-719) · [LMX adapter: geo.lm2:2727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2727)


<a id="method-capi_db4208d0f2ad0004"></a>
## `isValidIndex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `int`.

```c
int isValidIndex ( H3Index h )
```

**Native result:** `int`.

**Call shape [`isValidIndex`](../geo.lm2#L2766):**

```lm2
geo\h3\isValidIndex(input_h)
```

**C implementation:** [h3Index.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-388)

Source: [h3api.h.in:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-583) · [LMX adapter: geo.lm2:2736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:583 (h3: isValidIndex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-583) · [LMX adapter: geo.lm2:2736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2736)


<a id="method-capi_503af3039c6f7c7a"></a>
## `isValidVertex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vertex` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `int`.

```c
int isValidVertex ( H3Index vertex )
```

**Native result:** `int`.

**Call shape [`isValidVertex`](../geo.lm2#L2775):**

```lm2
geo\h3\isValidVertex(input_vertex)
```

<a id="worked-capi_503af3039c6f7c7a"></a>
**LMX example · `isValidVertex`**

Compare the result of `isValidVertex` with a reference value `expected` of the same type.

```lm2
int: observed := geo\h3\isValidVertex(vertex)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [vertex.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-396)

Source: [h3api.h.in:823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-823) · [LMX adapter: geo.lm2:2770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2770)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:823 (h3: isValidVertex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-823) · [LMX adapter: geo.lm2:2770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2770)


<a id="method-capi_d81ed50642d3e02d"></a>
## `latLngToCell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `const: @LatLng` | Geographic latitude/longitude coordinate. † |
| `res` | `int` | H3 grid resolution from 0 for the coarsest cells to 15 for the finest. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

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

Example license — Apache-2.0.

**Call shape [`latLngToCell`](../geo.lm2#L3549):**

```lm2
geo\h3\latLngToCell(input_g input_res input_out)
```

**C implementation:** [h3Index.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1042)

Source: [h3api.h.in:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-234) · [LMX adapter: geo.lm2:3540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3540) · [index.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Findex.c&lang=en#line-32)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:234 (h3: latLngToCell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-234) · [LMX adapter: geo.lm2:3540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3540)


<a id="method-capi_cf491c4731dbb942"></a>
## `localIjToCell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `ij` | `const: @CoordIJ` | Local integer I/J coordinates interpreted relative to the origin cell. † |
| `mode` | `uint32_t` | Coordinate-conversion mode, currently required to be zero. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error localIjToCell ( H3Index origin , const CoordIJ * ij , uint32_t mode , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`localIjToCell`](../geo.lm2#L3206):**

```lm2
geo\h3\localIjToCell(input_origin input_ij input_mode input_out)
```

**C implementation:** [localij.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=en#line-570)

Source: [h3api.h.in:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-862) · [LMX adapter: geo.lm2:3195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3195)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:862 (h3: localIjToCell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-862) · [LMX adapter: geo.lm2:3195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3195)


<a id="method-capi_7856ce16ab390a59"></a>
## `maxFaceCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h3` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `out` | `@int` | Receives the maximum number of icosahedron faces intersected by the cell. † |

**LMX result type:** `H3Error`.

```c
H3Error maxFaceCount ( H3Index h3 , int * out )
```

**Native result:** `H3Error`.

**Call shape [`maxFaceCount`](../geo.lm2#L3271):**

```lm2
geo\h3\maxFaceCount(input_h3 input_out)
```

**C implementation:** [h3Index.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1233)

Source: [h3api.h.in:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-688) · [LMX adapter: geo.lm2:3258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3258)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:688 (h3: maxFaceCount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-688) · [LMX adapter: geo.lm2:3258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3258)


<a id="method-capi_cd976581dc68084a"></a>
## `maxGridDiskSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | Grid radius measured in cell-to-cell steps from the origin. † |
| `out` | `@int64_t` | Receives the maximum number of cell indices required for the requested grid neighbourhood. † |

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

Example license — Apache-2.0.

**Call shape [`maxGridDiskSize`](../geo.lm2#L3369):**

```lm2
geo\h3\maxGridDiskSize(input_k input_out)
```

**C implementation:** [algos.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-169)

Source: [h3api.h.in:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-259) · [LMX adapter: geo.lm2:3362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3362) · [neighbors.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fneighbors.c&lang=en#line-31)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:259 (h3: maxGridDiskSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-259) · [LMX adapter: geo.lm2:3362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3362)


<a id="method-capi_2e3d0bbfc419643b"></a>
## `maxGridRingSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `int` | Grid radius measured in cell-to-cell steps from the origin. † |
| `out` | `@int64_t` | Receives the maximum number of cell indices required for the requested grid neighbourhood. † |

**LMX result type:** `H3Error`.

```c
H3Error maxGridRingSize ( int k , int64_t * out )
```

**Native result:** `H3Error`.

**Call shape [`maxGridRingSize`](../geo.lm2#L3375):**

```lm2
geo\h3\maxGridRingSize(input_k input_out)
```

**C implementation:** [algos.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-345)

Source: [h3api.h.in:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-299) · [LMX adapter: geo.lm2:3362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3362)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:299 (h3: maxGridRingSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-299) · [LMX adapter: geo.lm2:3362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3362)


<a id="method-capi_184917989a2e6a8e"></a>
## `maxPolygonToCellsSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `geoPolygon` | `const: @GeoPolygon` | Geographic polygon containing an outer loop and optional holes, with angular coordinates in radians. † |
| `res` | `int` | H3 grid resolution from 0 for the coarsest cells to 15 for the finest. † |
| `flags` | `uint32_t` | Reserved polygon-fill options, required to be zero by this API variant. † |
| `out` | `@int64_t` | Receives an upper bound on the number of output cell indices needed for polygon coverage. † |

**LMX result type:** `H3Error`.

```c
H3Error maxPolygonToCellsSize ( const GeoPolygon * geoPolygon , int res , uint32_t flags , int64_t * out )
```

**Native result:** `H3Error`.

**Call shape [`maxPolygonToCellsSize`](../geo.lm2#L3455):**

```lm2
geo\h3\maxPolygonToCellsSize(input_geoPolygon input_res input_flags input_out)
```

<a id="worked-capi_184917989a2e6a8e"></a>
**LMX example · `maxPolygonToCellsSize`**

Collect the inputs of `maxPolygonToCellsSize` in one method description.

```lm2
ReadMaxPolygonToCellsSize:
    const: @geo\h3\GeoPolygon: geoPolygon
    int: res
    uint32_t: flags
    @int64_t: givenOut
    return: geo\h3\H3Error
    run:
        return: geo\h3\maxPolygonToCellsSize(geoPolygon res flags givenOut)
```

Calling `run` yields a `H3Error` value that another method of the same input type can receive.

**C implementation:** [algos.c:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-880)

Source: [h3api.h.in:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-313) · [LMX adapter: geo.lm2:3443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3443)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:313 (h3: maxPolygonToCellsSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-313) · [LMX adapter: geo.lm2:3443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3443)


<a id="method-capi_c219833ef68684a4"></a>
## `maxPolygonToCellsSizeExperimental`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `polygon` | `const: @GeoPolygon` | Geographic polygon containing an outer loop and optional holes, with angular coordinates in radians. † |
| `res` | `int` | H3 grid resolution from 0 for the coarsest cells to 15 for the finest. † |
| `flags` | `uint32_t` | Containment selection: cell centre, full cell, any overlap or bounding-box overlap. † |
| `out` | `@int64_t` | Receives an upper bound on the number of output cell indices needed for polygon coverage. † |

**LMX result type:** `H3Error`.

```c
H3Error maxPolygonToCellsSizeExperimental ( const GeoPolygon * polygon , int res , uint32_t flags , int64_t * out )
```

**Native result:** `H3Error`.

**Call shape [`maxPolygonToCellsSizeExperimental`](../geo.lm2#L3471):**

```lm2
geo\h3\maxPolygonToCellsSizeExperimental(input_polygon input_res input_flags input_out)
```

**C implementation:** [polyfill.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fpolyfill.c&lang=en#line-732)

Source: [h3api.h.in:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-329) · [LMX adapter: geo.lm2:3459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3459)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:329 (h3: maxPolygonToCellsSizeExperimental)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-329) · [LMX adapter: geo.lm2:3459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3459)


<a id="method-capi_e0a76693bbd8bf53"></a>
## `originToDirectedEdges`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `origin` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `edges` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error originToDirectedEdges ( H3Index origin , H3Index * edges )
```

**Native result:** `H3Error`.

**Call shape [`originToDirectedEdges`](../geo.lm2#L3128):**

```lm2
geo\h3\originToDirectedEdges(input_origin input_edges)
```

**C implementation:** [directedEdge.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-234)

Source: [h3api.h.in:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-761) · [LMX adapter: geo.lm2:3121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3121)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:761 (h3: originToDirectedEdges)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-761) · [LMX adapter: geo.lm2:3121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3121)


<a id="method-capi_b5117897b2caca08"></a>
## `pentagonCount`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int pentagonCount ( void )
```

**Native result:** `int`.

**Call shape [`pentagonCount`](../geo.lm2#L3558):**

```lm2
geo\h3\pentagonCount()
```

**C implementation:** [h3Index.c:1329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-1329)

Source: [h3api.h.in:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-501) · [LMX adapter: geo.lm2:3553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3553)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:501 (h3: pentagonCount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-501) · [LMX adapter: geo.lm2:3553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3553)


<a id="method-capi_e050cc2764f77753"></a>
## `polygonToCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `geoPolygon` | `const: @GeoPolygon` | Geographic polygon containing an outer loop and optional holes, with angular coordinates in radians. † |
| `res` | `int` | H3 grid resolution from 0 for the coarsest cells to 15 for the finest. † |
| `flags` | `uint32_t` | Reserved polygon-fill options, required to be zero by this API variant. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error polygonToCells ( const GeoPolygon * geoPolygon , int res , uint32_t flags , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`polygonToCells`](../geo.lm2#L3438):**

```lm2
geo\h3\polygonToCells(input_geoPolygon input_res input_flags input_out)
```

**C implementation:** [algos.c:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=en#line-1004)

Source: [h3api.h.in:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-318) · [LMX adapter: geo.lm2:3426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3426)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:318 (h3: polygonToCells)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-318) · [LMX adapter: geo.lm2:3426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3426)


<a id="method-capi_1db77bd830cba99e"></a>
## `polygonToCellsExperimental`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `polygon` | `const: @GeoPolygon` | Geographic polygon containing an outer loop and optional holes, with angular coordinates in radians. † |
| `res` | `int` | H3 grid resolution from 0 for the coarsest cells to 15 for the finest. † |
| `flags` | `uint32_t` | Containment selection: cell centre, full cell, any overlap or bounding-box overlap. † |
| `size` | `int64_t` | Capacity of the output array measured in H3 indices. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error polygonToCellsExperimental ( const GeoPolygon * polygon , int res , uint32_t flags , int64_t size , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`polygonToCellsExperimental`](../geo.lm2#L3421):**

```lm2
geo\h3\polygonToCellsExperimental(input_polygon input_res input_flags input_size input_out)
```

**C implementation:** [polyfill.c:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fpolyfill.c&lang=en#line-700)

Source: [h3api.h.in:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-333) · [LMX adapter: geo.lm2:3407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3407)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:333 (h3: polygonToCellsExperimental)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-333) · [LMX adapter: geo.lm2:3407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3407)


<a id="method-capi_18a4a69943cea89d"></a>
## `radsToDegs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `radians` | `double` | Angle in radians to convert to degrees. † |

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

Example license — Apache-2.0.

**Call shape [`radsToDegs`](../geo.lm2#L2814):**

```lm2
geo\h3\radsToDegs(input_radians)
```

<a id="worked-capi_18a4a69943cea89d"></a>
**LMX example · `radsToDegs`**

Convert latitude from radians to degrees for a map label.

```lm2
double: latitude := 0.785398163397
double: degrees := geo\h3\radsToDegs(latitude)
```

The result is approximately 45° north.

**C implementation:** [latLng.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=en#line-109)

Source: [h3api.h.in:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-364) · [LMX adapter: geo.lm2:2809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2809) · [edge.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fedge.c&lang=en#line-37)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:364 (h3: radsToDegs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-364) · [LMX adapter: geo.lm2:2809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-2809)


<a id="method-capi_cb5557d3d9934e9a"></a>
## `res0CellCount`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int res0CellCount ( void )
```

**Native result:** `int`.

**Call shape [`res0CellCount`](../geo.lm2#L3563):**

```lm2
geo\h3\res0CellCount()
```

**C implementation:** [baseCells.c:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FbaseCells.c&lang=en#line-922)

Source: [h3api.h.in:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-490) · [LMX adapter: geo.lm2:3553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3553)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:490 (h3: res0CellCount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-490) · [LMX adapter: geo.lm2:3553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3553)


<a id="method-capi_fc3faceedced63bf"></a>
## `reverseDirectedEdge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `edge` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

**LMX result type:** `H3Error`.

```c
H3Error reverseDirectedEdge ( H3Index edge , H3Index * out )
```

**Native result:** `H3Error`.

**Call shape [`reverseDirectedEdge`](../geo.lm2#L3117):**

```lm2
geo\h3\reverseDirectedEdge(input_edge input_out)
```

**C implementation:** [directedEdge.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=en#line-301)

Source: [h3api.h.in:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-780) · [LMX adapter: geo.lm2:3098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3098)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:780 (h3: reverseDirectedEdge)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-780) · [LMX adapter: geo.lm2:3098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3098)


<a id="method-capi_1e0c6888c45e6c9a"></a>
## `stringToH3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `out` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |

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

Example license — Apache-2.0.

**Call shape [`stringToH3`](../geo.lm2#L3283):**

```lm2
geo\h3\stringToH3(input_str input_out)
```

**C implementation:** [h3Index.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-179)

Source: [h3api.h.in:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-554) · [LMX adapter: geo.lm2:3276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3276) · [distance.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2Fdistance.c&lang=en#line-54)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:554 (h3: stringToH3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-554) · [LMX adapter: geo.lm2:3276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3276)


<a id="method-capi_2dc53834cea3e3c3"></a>
## `uncompactCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compactedSet` | `const: @H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `numCompacted` | `const: int64_t` | Number of input compacted cell indices. † |
| `outSet` | `@H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `numOut` | `const: int64_t` | Capacity of the expanded output cell-index array. † |
| `res` | `const: int` | H3 grid resolution from 0 for the coarsest cells to 15 for the finest. † |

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

Example license — Apache-2.0.

**Call shape [`uncompactCells`](../geo.lm2#L3507):**

```lm2
geo\h3\uncompactCells(input_compactedSet input_numCompacted input_outSet input_numOut input_res)
```

**C implementation:** [h3Index.c:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-779)

Source: [h3api.h.in:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-661) · [LMX adapter: geo.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3493) · [compactCells.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2FcompactCells.c&lang=en#line-58)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:661 (h3: uncompactCells)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-661) · [LMX adapter: geo.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3493)


<a id="method-capi_24aa6b1d4314f7e9"></a>
## `uncompactCellsSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compactedSet` | `const: @H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `numCompacted` | `const: int64_t` | Number of input compacted cell indices. † |
| `res` | `const: int` | H3 grid resolution from 0 for the coarsest cells to 15 for the finest. † |
| `out` | `@int64_t` | Receives the required number of cell indices after expansion to the target resolution. † |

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

Example license — Apache-2.0.

**Call shape [`uncompactCellsSize`](../geo.lm2#L3488):**

```lm2
geo\h3\uncompactCellsSize(input_compactedSet input_numCompacted input_res input_out)
```

**C implementation:** [h3Index.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=en#line-806)

Source: [h3api.h.in:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-656) · [LMX adapter: geo.lm2:3476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3476) · [compactCells.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fh3%2Fexamples%2FcompactCells.c&lang=en#line-54)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:656 (h3: uncompactCellsSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-656) · [LMX adapter: geo.lm2:3476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3476)


<a id="method-capi_5f918e1cda055832"></a>
## `vertexToLatLng`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vertex` | `H3Index` | H3 index identifying a cell, edge or vertex as required by the selected operation. † |
| `point` | `@LatLng` | Geographic latitude/longitude coordinate. † |

**LMX result type:** `H3Error`.

```c
H3Error vertexToLatLng ( H3Index vertex , LatLng * point )
```

**Native result:** `H3Error`.

**Call shape [`vertexToLatLng`](../geo.lm2#L3176):**

```lm2
geo\h3\vertexToLatLng(input_vertex input_point)
```

**C implementation:** [vertex.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=en#line-364)

Source: [h3api.h.in:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-815) · [LMX adapter: geo.lm2:3169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3169)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Discrete global grid](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Wikipedia: Geographic information system](https://en.wikipedia.org/wiki/Geographic_information_system) · [C source: h3api.h.in:815 (h3: vertexToLatLng)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Finclude%2Fh3api.h.in&lang=en#line-815) · [LMX adapter: geo.lm2:3169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-3169)
