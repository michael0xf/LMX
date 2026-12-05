# Tessellation

Tessellation — the libtess2 library.

[All operator groups](../operators.en.md)

Group: `geo\tessellation`.

Tessellation turns contours into vertices and element indexes. Create a tessellator, add contours, choose the winding rule and output type, then read the vertex and element arrays before releasing the object.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libtess2 | [Help](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_hash_extra_libtess2.lm3) | Polygon tessellation produces vertices and element indices for contours under a selected winding rule. |

<a id="purpose-projection"></a>
## Contours and tessellation output

`tessAddContour` accepts one contour, `tessTesselate` constructs the result, and `tessGetVertices` and `tessGetElements` expose its arrays. The selected tessellation type determines the element layout.

- `geo\tessellation\tessAddContour` — tessAddContour() - Adds a contour to be tesselated.
- `geo\tessellation\tessDeleteTess` — tessDeleteTess() - Deletes a tesselator.
- `geo\tessellation\tessGetElementCount` — tessGetElementCount() - Returns number of elements in the the tesselated output.
- `geo\tessellation\tessGetElements` — tessGetElements() - Returns pointer to the first element.
- `geo\tessellation\tessGetStatus`
- `geo\tessellation\tessGetVertexCount` — tessGetVertexCount() - Returns number of vertices in the tesselated output.
- `geo\tessellation\tessGetVertexIndices` — tessGetVertexIndices() - Returns pointer to first vertex index.
- `geo\tessellation\tessGetVertices` — tessGetVertices() - Returns pointer to first coordinate of first vertex.
- `geo\tessellation\tessNewTess` — tessNewTess() - Creates a new tesselator.
- `geo\tessellation\tessSetOption` — tessSetOption() - Toggles optional tessellation parameters
- `geo\tessellation\tessTesselate` — tessTesselate() - tesselate contours.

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

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx#L62)


[All operator groups](../operators.en.md)
