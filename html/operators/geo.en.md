# Geometry and coordinates

Geometry and coordinates — the GeographicLib C, H3, minmea, rtree.c and Shapelib libraries.

[All operator groups](../operators.en.md)

Group: `geo`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| GeographicLib C | [Help](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geospatial_geodesic.lm3) | [Catalog](../../docs/core_catalog/catalog/geospatial_geodesic.lmx) |
| H3 | [Help](../../docs/core_catalog/bindings/geospatial_h3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geospatial_h3.lm3) | [Catalog](../../docs/core_catalog/catalog/geospatial_h3.lmx) |
| minmea | [Help](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geospatial_minmea.lm3) | [Catalog](../../docs/core_catalog/catalog/geospatial_minmea.lmx) |
| rtree.c | [Help](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geospatial_rtree.lm3) | [Catalog](../../docs/core_catalog/catalog/geospatial_rtree.lmx) |
| Shapelib | [Help](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geospatial_shapelib.lm3) | [Catalog](../../docs/core_catalog/catalog/geospatial_shapelib.lmx) |

## Related groups

- [Intersections and collisions](geo-collision.en.md) — `geo\collision`.
- [Tessellation](geo-tessellation.en.md) — `geo\tessellation`.

## Contents

- [Coordinates and map projections](#purpose-projection)
- [Intersections and collisions](#purpose-intersection)
- [Shapes and bounds](#purpose-shapes)
- [Triangulation and mesh generation](#purpose-mesh)
- [Distances, areas and orientation](#purpose-measures)
- [Contexts and calculation options](#purpose-support)

<a id="purpose-projection"></a>
## Coordinates and map projections

- [`geo\DBFCloneEmpty`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L52)
- [`geo\cellToLatLng`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L71)
- [`geo\geod_direct`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L43) — Solve the direct geodesic problem.
- [`geo\geod_directline`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L44) — Initialize a geod_geodesicline object in terms of the direct geodesic problem.
- [`geo\geod_gendirect`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L45) — The general direct geodesic problem.
- [`geo\geod_gendirectline`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L46) — Initialize a geod_geodesicline object in terms of the direct geodesic problem specified in terms of either distance or arc length.
- [`geo\geod_geninverse`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L47) — The general inverse geodesic calculation.
- [`geo\geod_genposition`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L48) — The general position function.
- [`geo\geod_gensetdistance`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L49) — Specify position of point 3 in terms of either distance or arc length.
- [`geo\geod_init`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L50) — Initialize a geod_geodesic object.
- [`geo\geod_inverse`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L51) — Solve the inverse geodesic problem.
- [`geo\geod_inverseline`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L52) — Initialize a geod_geodesicline object in terms of the inverse geodesic problem.
- [`geo\geod_lineinit`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L53) — Initialize a geod_geodesicline object.
- [`geo\geod_polygon_addedge`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L54) — Add an edge to the polygon or polyline.
- [`geo\geod_polygon_addpoint`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L55) — Add a point to the polygon or polyline.
- [`geo\geod_polygon_clear`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L56) — Clear the polygon, allowing a new polygon to be started.
- [`geo\geod_polygon_compute`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L57)
- [`geo\geod_polygon_init`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L58) — Initialize a geod_polygon object.
- [`geo\geod_polygon_testedge`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L59)
- [`geo\geod_polygon_testpoint`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L60)
- [`geo\geod_polygonarea`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L61) — A simple interface for computing the area of a geodesic polygon.
- [`geo\geod_position`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L62) — Compute the position along a geod_geodesicline.
- [`geo\geod_setdistance`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L63) — Specify position of point 3 in terms of distance.
- [`geo\latLngToCell`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L124)
- [`geo\minmea_tocoord`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L60) — Convert a raw coordinate to a floating point DD.DDD... value.
- [`geo\rtree_clone`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L41) — Clone the R-tree using copy-on-write for modified nodes.
- [`geo\vertexToLatLng`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L141)

<a id="example-capi_526003efb9fc7595"></a>
### Example: `geo\geod_geninverse`

The inverse arc and distance between identical equatorial coordinates are zero.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_geospatial_geodesic\capi_526003efb9fc7595(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `g` | Live geod_geodesic initialized by geod_init with semi-major axis 6378137 and flattening 1/298.257223563. |
| `lat1` | `0.0` — First latitude in degrees. |
| `lon1` | `0.0` — First longitude in degrees. |
| `lat2` | `0.0` — The same latitude. |
| `lon2` | `0.0` — The same longitude. |
| `ps12` | Writable native double for distance in meters. |
| `pazi1` | Admitted null double pointer; azimuth is not requested. |
| `pazi2` | Admitted null double pointer; azimuth is not requested. |
| `pm12` | Admitted null double pointer; reduced length is not requested. |
| `pM12` | Admitted null double pointer; scale is not requested. |
| `pM21` | Admitted null double pointer; scale is not requested. |
| `pS12` | Admitted null double pointer; area is not requested. |

Conditions of this example:

- The saved declaration includes GEOD_DLL in the C type and currently exposes NativeValue; admit an explicit double projection.

The example check expects: `0.0`.

[Example and result check](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx)

<a id="purpose-intersection"></a>
## Intersections and collisions

- [`geo\SHPCheckBoundsOverlap`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L106)

<a id="purpose-shapes"></a>
## Shapes and bounds

- [`geo\DBFWriteAttributeDirectly`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L79)
- [`geo\cellsToDirectedEdge`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L76)
- [`geo\cellsToLinkedMultiPolygon`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L77)
- [`geo\destroyLinkedMultiPolygon`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L83)
- [`geo\directedEdgeToBoundary`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L84)
- [`geo\directedEdgeToCells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L85)
- [`geo\getDirectedEdgeDestination`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L91)
- [`geo\getDirectedEdgeOrigin`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L92)
- [`geo\greatCircleDistanceKm`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L103)
- [`geo\greatCircleDistanceM`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L104)
- [`geo\greatCircleDistanceRads`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L105)
- [`geo\isValidDirectedEdge`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L121)
- [`geo\maxPolygonToCellsSize`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L129)
- [`geo\maxPolygonToCellsSizeExperimental`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L130)
- [`geo\originToDirectedEdges`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L131)
- [`geo\polygonToCells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L133)
- [`geo\polygonToCellsExperimental`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L134)
- [`geo\reverseDirectedEdge`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L137)
- [`geo\rtree_rect`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L50) — rtree_rect returns the MBR.

<a id="purpose-mesh"></a>
## Triangulation and mesh generation

- [`geo\cellToVertex`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L74)
- [`geo\cellToVertexes`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L75)
- [`geo\edgeToVertexes`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L89)
- [`geo\isValidVertex`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L123)

<a id="purpose-measures"></a>
## Distances, areas and orientation

- [`geo\cellAreaKm2`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L63)
- [`geo\cellAreaM2`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L64)
- [`geo\cellAreaRads2`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L65)
- [`geo\getHexagonAreaAvgKm2`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L93)
- [`geo\getHexagonAreaAvgM2`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L94)
- [`geo\gridDiskDistances`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L107)
- [`geo\gridDiskDistancesSafe`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L108)
- [`geo\gridDiskDistancesUnsafe`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L109)
- [`geo\gridDistance`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L112)

<a id="purpose-support"></a>
## Contexts and calculation options

- [`geo\DBFAddField`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L49)
- [`geo\DBFAddNativeFieldType`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L50)
- [`geo\DBFAlterFieldDefn`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L51)
- [`geo\DBFClose`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L53)
- [`geo\DBFCreate`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L54)
- [`geo\DBFCreateEx`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L55)
- [`geo\DBFCreateLL`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L56)
- [`geo\DBFDeleteField`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L57)
- [`geo\DBFGetCodePage`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L58)
- [`geo\DBFGetFieldCount`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L59)
- [`geo\DBFGetFieldIndex`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L60)
- [`geo\DBFGetFieldInfo`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L61)
- [`geo\DBFGetNativeFieldType`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L62)
- [`geo\DBFGetRecordCount`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L63)
- [`geo\DBFIsAttributeNULL`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L64)
- [`geo\DBFIsRecordDeleted`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L65)
- [`geo\DBFMarkRecordDeleted`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L66)
- [`geo\DBFOpen`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L67)
- [`geo\DBFOpenLL`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L68)
- [`geo\DBFReadDateAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L69)
- [`geo\DBFReadDoubleAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L70)
- [`geo\DBFReadIntegerAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L71)
- [`geo\DBFReadLogicalAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L72)
- [`geo\DBFReadStringAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L73)
- [`geo\DBFReadTuple`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L74)
- [`geo\DBFReorderFields`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L75)
- [`geo\DBFSetLastModifiedDate`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L76)
- [`geo\DBFSetWriteEndOfFileChar`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L77)
- [`geo\DBFUpdateHeader`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L78)
- [`geo\DBFWriteDateAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L80)
- [`geo\DBFWriteDoubleAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L81)
- [`geo\DBFWriteIntegerAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L82)
- [`geo\DBFWriteLogicalAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L83)
- [`geo\DBFWriteNULLAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L84)
- [`geo\DBFWriteStringAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L85)
- [`geo\DBFWriteTuple`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L86)
- [`geo\SASetupDefaultHooks`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L96)
- [`geo\SASetupUtf8Hooks`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L97)
- [`geo\SBNCloseDiskTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L98)
- [`geo\SBNOpenDiskTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L99)
- [`geo\SBNSearchDiskTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L100)
- [`geo\SBNSearchDiskTreeInteger`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L101)
- [`geo\SBNSearchFreeIds`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L102)
- [`geo\SHPClose`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L107)
- [`geo\SHPCloseDiskTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L108)
- [`geo\SHPComputeExtents`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L109)
- [`geo\SHPCreate`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L110)
- [`geo\SHPCreateLL`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L111)
- [`geo\SHPCreateObject`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L112)
- [`geo\SHPCreateSimpleObject`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L113)
- [`geo\SHPCreateTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L114)
- [`geo\SHPDestroyObject`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L115)
- [`geo\SHPDestroyTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L116)
- [`geo\SHPGetInfo`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L117)
- [`geo\SHPOpen`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L118)
- [`geo\SHPOpenDiskTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L119)
- [`geo\SHPOpenLL`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L120)
- [`geo\SHPOpenLLEx`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L121)
- [`geo\SHPPartTypeName`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L122)
- [`geo\SHPReadObject`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L123)
- [`geo\SHPRestoreSHX`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L124)
- [`geo\SHPRewindObject`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L125)
- [`geo\SHPSearchDiskTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L126)
- [`geo\SHPSearchDiskTreeEx`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L127)
- [`geo\SHPSetFastModeReadObject`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L128)
- [`geo\SHPTreeAddShapeId`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L129)
- [`geo\SHPTreeFindLikelyShapes`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L130)
- [`geo\SHPTreeTrimExtraNodes`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L131)
- [`geo\SHPTypeName`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L132)
- [`geo\SHPWriteHeader`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L133)
- [`geo\SHPWriteObject`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L134)
- [`geo\SHPWriteTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L135)
- [`geo\SHPWriteTreeLL`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L136)
- [`geo\areNeighborCells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L62)
- [`geo\cellToBoundary`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L66)
- [`geo\cellToCenterChild`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L67)
- [`geo\cellToChildPos`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L68)
- [`geo\cellToChildren`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L69)
- [`geo\cellToChildrenSize`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L70)
- [`geo\cellToLocalIj`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L72)
- [`geo\cellToParent`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L73)
- [`geo\childPosToCell`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L78)
- [`geo\compactCells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L79)
- [`geo\constructCell`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L80)
- [`geo\degsToRads`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L81)
- [`geo\describeH3Error`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L82)
- [`geo\edgeLengthKm`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L86)
- [`geo\edgeLengthM`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L87)
- [`geo\edgeLengthRads`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L88)
- [`geo\getBaseCellNumber`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L90)
- [`geo\getHexagonEdgeLengthAvgKm`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L95)
- [`geo\getHexagonEdgeLengthAvgM`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L96)
- [`geo\getIcosahedronFaces`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L97)
- [`geo\getIndexDigit`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L98)
- [`geo\getNumCells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L99)
- [`geo\getPentagons`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L100)
- [`geo\getRes0Cells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L101)
- [`geo\getResolution`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L102)
- [`geo\gridDisk`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L106)
- [`geo\gridDiskUnsafe`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L110)
- [`geo\gridDisksUnsafe`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L111)
- [`geo\gridPathCells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L113)
- [`geo\gridPathCellsSize`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L114)
- [`geo\gridRing`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L115)
- [`geo\gridRingUnsafe`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L116)
- [`geo\h3ToString`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L117)
- [`geo\isPentagon`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L118)
- [`geo\isResClassIII`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L119)
- [`geo\isValidCell`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L120)
- [`geo\isValidIndex`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L122)
- [`geo\localIjToCell`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L125)
- [`geo\maxFaceCount`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L126)
- [`geo\maxGridDiskSize`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L127)
- [`geo\maxGridRingSize`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L128)
- [`geo\minmea_check`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L41) — Check sentence validity and checksum.
- [`geo\minmea_checksum`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L42) — Calculate raw sentence checksum.
- [`geo\minmea_getdatetime`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L43) — Convert GPS UTC date/time representation to a UNIX calendar time.
- [`geo\minmea_gettime`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L44) — Convert GPS UTC date/time representation to a UNIX timestamp.
- [`geo\minmea_isfield`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L45) — Check whether a character belongs to the set of characters allowed in a sentence data field.
- [`geo\minmea_parse_gbs`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L46)
- [`geo\minmea_parse_gga`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L47)
- [`geo\minmea_parse_gll`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L48)
- [`geo\minmea_parse_gsa`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L49)
- [`geo\minmea_parse_gst`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L50)
- [`geo\minmea_parse_gsv`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L51)
- [`geo\minmea_parse_rmc`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L52)
- [`geo\minmea_parse_vtg`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L53)
- [`geo\minmea_parse_zda`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L54)
- [`geo\minmea_rescale`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L55) — Rescale a fixed-point value to a different scale.
- [`geo\minmea_scan`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L56) — Scanf-like processor for NMEA sentences.
- [`geo\minmea_sentence`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L57) — Get sentence id as string.
- [`geo\minmea_sentence_id`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L58)
- [`geo\minmea_talker_id`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L59)
- [`geo\minmea_tofloat`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L61) — Convert a fixed-point value to a floating-point value.
- [`geo\pentagonCount`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L132)
- [`geo\radsToDegs`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L135)
- [`geo\res0CellCount`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L136)
- [`geo\rtree_count`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L42) — rtree_count returns the number of items in the rtree.
- [`geo\rtree_delete`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L43) — rtree_delete deletes an item from the rtree.
- [`geo\rtree_delete_with_comparator`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L44) — rtree_delete_with_comparator deletes an item from the rtree.
- [`geo\rtree_free`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L45) — rtree_free frees an rtree
- [`geo\rtree_insert`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L46) — rtree_insert inserts an item into the rtree.
- [`geo\rtree_new`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L47) — rtree_new returns a new rtree
- [`geo\rtree_new_with_allocator`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L48)
- [`geo\rtree_opt_relaxed_atomics`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L49)
- [`geo\rtree_scan`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L51) — rtree_scan iterates over every item in the rtree.
- [`geo\rtree_search`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L52) — rtree_search searches the rtree and iterates over each item that intersect the provided rectangle.
- [`geo\rtree_set_item_callbacks`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L53) — rtree_set_item_callbacks sets the item clone and free callbacks that will be called internally by the rtree when items are inserted and removed.
- [`geo\rtree_set_udata`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L54) — rtree_set_udata sets the user-defined data.
- [`geo\stringToH3`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L138)
- [`geo\uncompactCells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L139)
- [`geo\uncompactCellsSize`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L140)

<a id="example-capi_3932e2695b69a859"></a>
### Example: `geo\degsToRads`

Convert zero degrees to exactly zero radians.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_geospatial_h3\capi_3932e2695b69a859(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `degrees` | `0.0` — Angle in degrees. |

The example check expects: `0.0`.

[Example and result check](../../docs/core_catalog/bindings/geospatial_h3.help.lmx)

<a id="example-capi_5c12e8e371fabc52"></a>
### Example: `geo\minmea_tofloat`

Convert value 25 with scale 10 to 2.5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_geospatial_minmea\capi_5c12e8e371fabc52(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `f` | Live minmea_float with value=25 and scale=10. |

The example check expects: `2.5`.

[Example and result check](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx)

<a id="example-capi_d9aef1298360f406"></a>
### Example: `geo\rtree_count`

Count two successfully inserted disjoint rectangles.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_geospatial_rtree\capi_d9aef1298360f406(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `tr` | Live default-dimensional rtree after successful insertion of two distinct rectangles, [0,0]-[1,1] and [2,2]-[3,3], with two live item handles. |

Conditions of this example:

- Require the retained two-dimensional DIMS configuration (RTREE_DIMS=2 when overridden) for the stated coordinate fixture; adapt all coordinates if a different dimension is selected.
- Check both insertion results; destroy the tree and release separately owned item resources after the call.

The example check expects: `2`.

[Example and result check](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx)

<a id="example-capi_cf7b23ed3f7790a9"></a>
### Example: `geo\DBFGetFieldCount`

Inspect a DBF fixture whose schema has exactly two fields.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_geospatial_shapelib\capi_cf7b23ed3f7790a9(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `psDBF` | Live DBFHandle opened read-only on an isolated fixture with fields NAME (character) and VALUE (numeric), and no other fields. |

Conditions of this example:

- Keep the DBF handle open through the call and close it afterwards; this test does not alter the file.

The example check expects: `2`.

[Example and result check](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx)

[All operator groups](../operators.en.md)
