# Tessellation

Tessellation — the libtess2 library.

[All operator groups](../operators.en.md)

Group: `geo\tessellation`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libtess2 | [Help](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_hash_extra_libtess2.lm3) | [Catalog](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx) |

<a id="purpose-projection"></a>
## Coordinates and map projections

- [`geo\tessellation\tessAddContour`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L45) — tessAddContour() - Adds a contour to be tesselated.
- [`geo\tessellation\tessDeleteTess`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L46) — tessDeleteTess() - Deletes a tesselator.
- [`geo\tessellation\tessGetElementCount`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L47) — tessGetElementCount() - Returns number of elements in the the tesselated output.
- [`geo\tessellation\tessGetElements`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L48) — tessGetElements() - Returns pointer to the first element.
- [`geo\tessellation\tessGetStatus`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L49)
- [`geo\tessellation\tessGetVertexCount`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L50) — tessGetVertexCount() - Returns number of vertices in the tesselated output.
- [`geo\tessellation\tessGetVertexIndices`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L51) — tessGetVertexIndices() - Returns pointer to first vertex index.
- [`geo\tessellation\tessGetVertices`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L52) — tessGetVertices() - Returns pointer to first coordinate of first vertex.
- [`geo\tessellation\tessNewTess`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L53) — tessNewTess() - Creates a new tesselator.
- [`geo\tessellation\tessSetOption`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L54) — tessSetOption() - Toggles optional tessellation parameters
- [`geo\tessellation\tessTesselate`](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx#L55) — tessTesselate() - tesselate contours.

<a id="example-capi_91d3e09bf582cb8b"></a>
### Example: `geo\tessellation\tessGetElementCount`

Tessellate the triangle (0,0), (1,0), (0,1) and count one triangular element.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_libtess2\capi_91d3e09bf582cb8b(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_tess` | A live TESStesselator after tessAddContour with the three two-dimensional vertices and a successful tessTesselate using TESS_WINDING_ODD, TESS_POLYGONS, polySize=3 and vertexSize=2. |

Conditions of this example:

- Create the tessellator successfully and check tessTesselate returned 1 before reading output counts. Use the selected TESSreal layout and correct vertex stride.
- The tessellator owns generated vertex and index arrays. Keep it live while reading results and destroy it with tessDeleteTess.

The example check expects: `1`.

[Example and result check](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx)

[All operator groups](../operators.en.md)
