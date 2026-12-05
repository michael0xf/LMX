# Geometry and coordinates

Geometry and coordinates — the GeographicLib C, H3, minmea, rtree.c and Shapelib libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `geo`.

Choose the representation that fits the task: geographic coordinates, grid cells, indexed rectangles or file geometry. H3 accepts angles in radians; ellipsoidal geodesic operations use degrees and distances in meters.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| GeographicLib C | [Help](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geospatial_geodesic.lm3) | Solve direct and inverse geodesic problems on an initialized ellipsoid; distances are meters and angular inputs are degrees. |
| H3 | [Help](../../docs/core_catalog/bindings/geospatial_h3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geospatial_h3.lm3) | H3 indexes locations on a hierarchical hexagonal grid; its coordinate API uses radians. |
| minmea | [Help](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geospatial_minmea.lm3) | Parse NMEA navigation messages and convert the parser fixed-point values to native floating point. |
| rtree.c | [Help](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geospatial_rtree.lm3) | Index axis-aligned rectangles and query their intersections; tree ownership is separate from application item ownership. |
| Shapelib | [Help](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geospatial_shapelib.lm3) | Read and write shapefiles and their DBF attribute tables through explicit handles. |

## Related groups

- [Intersections and collisions](geo-collision.en.md) — `geo\collision`.
- [Tessellation](geo-tessellation.en.md) — `geo\tessellation`.

## Contents

- [Coordinates and map projections](#purpose-projection)
- [Intersections and collisions](#purpose-intersection)
- [Shapes and bounds](#purpose-shapes)
- [Grid-cell vertices](#purpose-mesh)
- [Distances, areas and orientation](#purpose-measures)
- [Files, spatial indexing and grid data](#purpose-support)

<a id="purpose-projection"></a>
## Coordinates and map projections

Coordinate conversion, navigation-message parsing and grid-cell selection take different inputs. For repeated geodesic calculations, initialize an ellipsoid before solving direct or inverse problems.

| Arguments | Meaning and use |
| --- | --- |
| `g`, `l`, `p` | Ellipsoid description, prepared geodesic line or accumulating polygon. |
| `lat1`, `lon1`, `lat2`, `lon2`, `azi1` | geodesic latitudes, longitudes and azimuths use degrees. H3 `LatLng` stores radians. |
| `s12`, `s12_a12`, `flags`, `caps` | Distance in meters; with the appropriate flag, `s12_a12` is an arc in degrees. `caps` selects the line’s available calculations. |
| `plat2`, `plon2`, `pazi2`, `ps12`, `pm12`, `pM12`, `pM21`, `pS12` | Output coordinates/azimuth, distance and reduced length in meters, geodesic scales and area in m². |
| `pA`, `pP` | Output area in m² and perimeter in meters. |

- [`geo\radsToDegs`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1710)
- [`geo\degsToRads`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L992)
- [`geo\cellToLatLng`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L851)
- [`geo\geod_direct`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L198) — Solve the direct geodesic problem.
- [`geo\geod_directline`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L217) — Initialize a geod_geodesicline object in terms of the direct geodesic problem.
- [`geo\geod_gendirect`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L235) — The general direct geodesic problem.
- [`geo\geod_gendirectline`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L260) — Initialize a geod_geodesicline object in terms of the direct geodesic problem specified in terms of either distance or arc length.
- [`geo\geod_geninverse`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L279) — The general inverse geodesic calculation.
- [`geo\geod_genposition`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L302) — The general position function.
- [`geo\geod_gensetdistance`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L324) — Specify position of point 3 in terms of either distance or arc length.
- [`geo\geod_init`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L338) — Initialize a geod_geodesic object.
- [`geo\geod_inverse`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L352) — Solve the inverse geodesic problem.
- [`geo\geod_inverseline`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L371) — Initialize a geod_geodesicline object in terms of the inverse geodesic problem.
- [`geo\geod_lineinit`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L389) — Initialize a geod_geodesicline object.
- [`geo\geod_polygon_addedge`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L406) — Add an edge to the polygon or polyline.
- [`geo\geod_polygon_addpoint`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L421) — Add a point to the polygon or polyline.
- [`geo\geod_polygon_clear`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L436) — Clear the polygon, allowing a new polygon to be started.
- [`geo\geod_polygon_compute`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L448)
- [`geo\geod_polygon_init`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L465) — Initialize a geod_polygon object.
- [`geo\geod_polygon_testedge`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L478)
- [`geo\geod_polygon_testpoint`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L497)
- [`geo\geod_polygonarea`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L516) — A simple interface for computing the area of a geodesic polygon.
- [`geo\geod_position`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L533) — Compute the position along a geod_geodesicline.
- [`geo\geod_setdistance`](../../docs/core_catalog/bindings/geospatial_geodesic.lm3#L549) — Specify position of point 3 in terms of distance.
- [`geo\latLngToCell`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1557)
- [`geo\minmea_tocoord`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L445) — Convert a raw coordinate to a floating point DD.DDD... value.
- [`geo\vertexToLatLng`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1790)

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

[LMX example](../../docs/core_catalog/bindings/geospatial_h3.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/geospatial_h3.help.lmx#L61)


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

[LMX example](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx#L87) · [LMX test](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx#L114)


<a id="purpose-intersection"></a>
## Intersections and collisions

An R-tree selects objects by intersection of their bounding rectangles. Application data remains associated with inserted items while the tree stores the spatial index.

| Arguments | Meaning and use |
| --- | --- |
| `hTree`, `hDiskTree`, `hSBN`, `tr` | Spatial search tree in memory or on disk. |
| `padfBoundsMin`, `padfBoundsMax`, `min`, `max` | Minimum/maximum query-box coordinates along each axis. |
| `pnShapeCount` | Destination for the number of matching shapes. |
| `iter`, `udata` | Callback processing matching R-tree items and user data. |

- [`geo\SHPTreeFindLikelyShapes`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1647)
- [`geo\SHPSearchDiskTreeEx`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1606)
- [`geo\SHPSearchDiskTree`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1591)
- [`geo\SBNSearchDiskTreeInteger`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1283)
- [`geo\SBNSearchDiskTree`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1268)
- [`geo\rtree_search`](../../docs/core_catalog/bindings/geospatial_rtree.lm3#L282) — rtree_search searches the rtree and iterates over each item that intersect the provided rectangle.
- [`geo\SHPCheckBoundsOverlap`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1312)

<a id="purpose-shapes"></a>
## Shapes and bounds

Grid operations use cell indexes and boundaries; shapefile operations use geometry objects and open files. Geometry objects and file handles have separate release operations.

| Arguments | Meaning and use |
| --- | --- |
| `h3`, `origin`, `destination`, `edge` | H3 cell indices or a directed edge between cells. |
| `polygon`, `geoPolygon`, `gp`, `res` | Polygon with coordinates in radians and H3 resolution from 0 to 15. |
| `out`, `gb`, `originDestination`, `edges`, `size` | Destinations for boundaries, cell pairs, edges or required element count. |
| `h3Set`, `numHexes` | Cell array and element count when reconstructing the set’s boundary. |

- [`geo\cellToBoundary`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L782)
- [`geo\cellsToDirectedEdge`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L920)
- [`geo\cellsToLinkedMultiPolygon`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L934)
- [`geo\destroyLinkedMultiPolygon`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1016)
- [`geo\directedEdgeToBoundary`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1028)
- [`geo\directedEdgeToCells`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1041)
- [`geo\getDirectedEdgeDestination`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1119)
- [`geo\getDirectedEdgeOrigin`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1132)
- [`geo\greatCircleDistanceKm`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1274)
- [`geo\greatCircleDistanceM`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1287)
- [`geo\greatCircleDistanceRads`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1300)
- [`geo\isValidDirectedEdge`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1521)
- [`geo\maxPolygonToCellsSize`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1625)
- [`geo\maxPolygonToCellsSizeExperimental`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1640)
- [`geo\originToDirectedEdges`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1655)
- [`geo\polygonToCells`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1679)
- [`geo\polygonToCellsExperimental`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1694)
- [`geo\reverseDirectedEdge`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1733)
- [`geo\rtree_rect`](../../docs/core_catalog/bindings/geospatial_rtree.lm3#L254) — rtree_rect returns the MBR.

<a id="purpose-mesh"></a>
## Grid-cell vertices

| Arguments | Meaning and use |
| --- | --- |
| `origin`, `vertexNum` | H3 cell index and its local vertex number. |
| `vertex`, `edge`, `v1`, `v2` | Vertex/edge index or vertex numbers when converting representations. |
| `out`, `vertexes` | Destination for one vertex index or a cell’s vertex array. |

- [`geo\cellToVertex`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L893)
- [`geo\cellToVertexes`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L907)
- [`geo\edgeToVertexes`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1093)
- [`geo\isValidVertex`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1545)

<a id="purpose-measures"></a>
## Distances, areas and orientation

Area, length and distance use the units of the selected representation. Ellipsoid parameters define the Earth's shape for geodesic calculations.

| Arguments | Meaning and use |
| --- | --- |
| `h`, `h3`, `edge`, `origin` | H3 cell, edge or origin cell whose metric is computed. |
| `res` | H3 resolution 0–15 for average area/length. |
| `k` | Neighborhood radius in grid steps rather than physical units. |
| `out`, `length`, `distance`, `distances` | Result destinations; Km/M/Rads suffixes specify units, areas use their squares, and grid distance counts steps. |

- [`geo\getHexagonEdgeLengthAvgM`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1184)
- [`geo\getHexagonEdgeLengthAvgKm`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1171)
- [`geo\edgeLengthRads`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1080)
- [`geo\edgeLengthM`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1067)
- [`geo\edgeLengthKm`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1054)
- [`geo\cellAreaKm2`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L743)
- [`geo\cellAreaM2`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L756)
- [`geo\cellAreaRads2`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L769)
- [`geo\getHexagonAreaAvgKm2`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1145)
- [`geo\getHexagonAreaAvgM2`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1158)
- [`geo\gridDiskDistances`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1327)
- [`geo\gridDiskDistancesSafe`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1342)
- [`geo\gridDiskDistancesUnsafe`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1357)
- [`geo\gridDistance`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1401)

<a id="purpose-support"></a>
## Files, spatial indexing and grid data


<a id="family-index"></a>
### Spatial index

| Arguments | Meaning and use |
| --- | --- |
| `tr` | Mutable R-tree. |
| `min`, `max` | Per-axis object bounds; coordinate count matches tree dimension. |
| `data` | Item user data associated with its bounds. |
| `iter`, `compare`, `clone`, `free`, `udata` | Traversal, comparison, cloning and item-release callbacks with user data. |

- [`geo\rtree_clone`](../../docs/core_catalog/bindings/geospatial_rtree.lm3#L135) — Clone the R-tree using copy-on-write for modified nodes.
- [`geo\rtree_count`](../../docs/core_catalog/bindings/geospatial_rtree.lm3#L147) — rtree_count returns the number of items in the rtree.
- [`geo\rtree_delete`](../../docs/core_catalog/bindings/geospatial_rtree.lm3#L159) — rtree_delete deletes an item from the rtree.
- [`geo\rtree_delete_with_comparator`](../../docs/core_catalog/bindings/geospatial_rtree.lm3#L174) — rtree_delete_with_comparator deletes an item from the rtree.
- [`geo\rtree_free`](../../docs/core_catalog/bindings/geospatial_rtree.lm3#L191) — rtree_free frees an rtree
- [`geo\rtree_insert`](../../docs/core_catalog/bindings/geospatial_rtree.lm3#L203) — rtree_insert inserts an item into the rtree.
- [`geo\rtree_new`](../../docs/core_catalog/bindings/geospatial_rtree.lm3#L218) — rtree_new returns a new rtree
- [`geo\rtree_new_with_allocator`](../../docs/core_catalog/bindings/geospatial_rtree.lm3#L229)
- [`geo\rtree_opt_relaxed_atomics`](../../docs/core_catalog/bindings/geospatial_rtree.lm3#L242)
- [`geo\rtree_scan`](../../docs/core_catalog/bindings/geospatial_rtree.lm3#L268) — rtree_scan iterates over every item in the rtree.
- [`geo\rtree_set_item_callbacks`](../../docs/core_catalog/bindings/geospatial_rtree.lm3#L298) — rtree_set_item_callbacks sets the item clone and free callbacks that will be called internally by the rtree when items are inserted and removed.
- [`geo\rtree_set_udata`](../../docs/core_catalog/bindings/geospatial_rtree.lm3#L312) — rtree_set_udata sets the user-defined data.

<a id="example-capi_d9aef1298360f406"></a>
#### Example: `geo\rtree_count`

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

[LMX example](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx#L62)


<a id="family-attributes"></a>
### Attribute tables

| Arguments | Meaning and use |
| --- | --- |
| `hDBF`, `psDBF` | Open DBF attribute table. |
| `iShape`, `hEntity`, `iField` | Zero-based record and field indices. |
| `pszFieldName`, `eType`, `chType`, `nWidth`, `nDecimals` | Field name/type, storage width and decimal places. |
| `pValue`, `bIsDeleted`, `panMap` | Field value, deleted-record flag and field permutation. |
| `pszDBFFile`, `pszFilename`, `pszAccess`, `pszCodePage`, `psHooks` | File, access mode, code page and file-I/O callbacks. |

- [`geo\DBFWriteAttributeDirectly`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1101)
- [`geo\DBFCloneEmpty`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L742)
- [`geo\DBFAddField`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L693)
- [`geo\DBFAddNativeFieldType`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L709)
- [`geo\DBFAlterFieldDefn`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L725)
- [`geo\DBFClose`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L755)
- [`geo\DBFCreate`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L767)
- [`geo\DBFCreateEx`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L779)
- [`geo\DBFCreateLL`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L792)
- [`geo\DBFDeleteField`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L806)
- [`geo\DBFGetCodePage`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L819)
- [`geo\DBFGetFieldCount`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L831)
- [`geo\DBFGetFieldIndex`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L843)
- [`geo\DBFGetFieldInfo`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L856)
- [`geo\DBFGetNativeFieldType`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L872)
- [`geo\DBFGetRecordCount`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L885)
- [`geo\DBFIsAttributeNULL`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L897)
- [`geo\DBFIsRecordDeleted`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L911)
- [`geo\DBFMarkRecordDeleted`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L924)
- [`geo\DBFOpen`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L938)
- [`geo\DBFOpenLL`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L951)
- [`geo\DBFReadDateAttribute`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L965)
- [`geo\DBFReadDoubleAttribute`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L979)
- [`geo\DBFReadIntegerAttribute`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L993)
- [`geo\DBFReadLogicalAttribute`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1007)
- [`geo\DBFReadStringAttribute`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1021)
- [`geo\DBFReadTuple`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1035)
- [`geo\DBFReorderFields`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1048)
- [`geo\DBFSetLastModifiedDate`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1061)
- [`geo\DBFSetWriteEndOfFileChar`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1076)
- [`geo\DBFUpdateHeader`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1089)
- [`geo\DBFWriteDateAttribute`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1116)
- [`geo\DBFWriteDoubleAttribute`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1131)
- [`geo\DBFWriteIntegerAttribute`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1146)
- [`geo\DBFWriteLogicalAttribute`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1161)
- [`geo\DBFWriteNULLAttribute`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1176)
- [`geo\DBFWriteStringAttribute`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1190)
- [`geo\DBFWriteTuple`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1205)

<a id="example-capi_cf7b23ed3f7790a9"></a>
#### Example: `geo\DBFGetFieldCount`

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

[LMX example](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx#L61)


<a id="family-geometry-files"></a>
### Geometry files and spatial trees

| Arguments | Meaning and use |
| --- | --- |
| `hSHP`, `psObject`, `hTree`, `hSBN`, `hDiskTree` | Open SHP, shape object and spatial index. |
| `nVertices`, `padfX`, `padfY`, `padfZ` | Vertex count and equally sized coordinate arrays. |
| `nParts`, `panPartStart`, `panPartType` | Shape-part count, part start indices and part types. |
| `nShapeType`, `nSHPType`, `iShape`, `nShapeId`, `panShapeId` | Shape type and IDs of objects to read/write. |
| `pszShapeFile`, `pszFilename`, `pszSBNFilename`, `pszAccess`, `psHooks` | Path, access mode and file-I/O callbacks. |

- [`geo\SASetupDefaultHooks`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1219)
- [`geo\SASetupUtf8Hooks`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1231)
- [`geo\SBNCloseDiskTree`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1243)
- [`geo\SBNOpenDiskTree`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1255)
- [`geo\SBNSearchFreeIds`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1300)
- [`geo\SHPClose`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1328)
- [`geo\SHPCloseDiskTree`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1340)
- [`geo\SHPComputeExtents`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1352)
- [`geo\SHPCreate`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1364)
- [`geo\SHPCreateLL`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1377)
- [`geo\SHPCreateObject`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1391)
- [`geo\SHPCreateSimpleObject`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1412)
- [`geo\SHPCreateTree`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1428)
- [`geo\SHPDestroyObject`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1444)
- [`geo\SHPDestroyTree`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1456)
- [`geo\SHPGetInfo`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1468)
- [`geo\SHPOpen`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1484)
- [`geo\SHPOpenDiskTree`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1497)
- [`geo\SHPOpenLL`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1510)
- [`geo\SHPOpenLLEx`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1524)
- [`geo\SHPPartTypeName`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1539)
- [`geo\SHPReadObject`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1551)
- [`geo\SHPRestoreSHX`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1564)
- [`geo\SHPRewindObject`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1578)
- [`geo\SHPSetFastModeReadObject`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1621)
- [`geo\SHPTreeAddShapeId`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1634)
- [`geo\SHPTreeTrimExtraNodes`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1662)
- [`geo\SHPTypeName`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1674)
- [`geo\SHPWriteHeader`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1686)
- [`geo\SHPWriteObject`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1698)
- [`geo\SHPWriteTree`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1712)
- [`geo\SHPWriteTreeLL`](../../docs/core_catalog/bindings/geospatial_shapelib.lm3#L1725)


<a id="family-grid"></a>
### Geographic grid cells

| Arguments | Meaning and use |
| --- | --- |
| `h`, `h3`, `origin`, `start`, `end`, `destination`, `parent`, `child` | H3 cell indices for neighbors, paths and hierarchy. |
| `res`, `parentRes`, `childRes` | H3 resolution 0–15: lower for a parent, higher for a child. |
| `k` | Search radius in grid steps. |
| `h3Set`, `numHexes`, `compactedSet`, `numCompacted`, `children`, `out` | Input/output cell sets and counts; query the required result-array size with the corresponding size operation first. |
| `str`, `childPos` | Text H3 index or a child’s ordinal position in the hierarchy. |

- [`geo\areNeighborCells`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L729)
- [`geo\cellToCenterChild`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L795)
- [`geo\cellToChildPos`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L809)
- [`geo\cellToChildren`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L823)
- [`geo\cellToChildrenSize`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L837)
- [`geo\cellToLocalIj`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L864)
- [`geo\cellToParent`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L879)
- [`geo\childPosToCell`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L948)
- [`geo\compactCells`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L963)
- [`geo\constructCell`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L977)
- [`geo\describeH3Error`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1004)
- [`geo\getBaseCellNumber`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1107)
- [`geo\getIcosahedronFaces`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1197)
- [`geo\getIndexDigit`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1210)
- [`geo\getNumCells`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1224)
- [`geo\getPentagons`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1237)
- [`geo\getRes0Cells`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1250)
- [`geo\getResolution`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1262)
- [`geo\gridDisk`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1313)
- [`geo\gridDiskUnsafe`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1372)
- [`geo\gridDisksUnsafe`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1386)
- [`geo\gridPathCells`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1415)
- [`geo\gridPathCellsSize`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1429)
- [`geo\gridRing`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1443)
- [`geo\gridRingUnsafe`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1457)
- [`geo\h3ToString`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1471)
- [`geo\isPentagon`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1485)
- [`geo\isResClassIII`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1497)
- [`geo\isValidCell`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1509)
- [`geo\isValidIndex`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1533)
- [`geo\localIjToCell`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1571)
- [`geo\maxFaceCount`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1586)
- [`geo\maxGridDiskSize`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1599)
- [`geo\maxGridRingSize`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1612)
- [`geo\pentagonCount`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1668)
- [`geo\res0CellCount`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1722)
- [`geo\stringToH3`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1746)
- [`geo\uncompactCells`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1759)
- [`geo\uncompactCellsSize`](../../docs/core_catalog/bindings/geospatial_h3.lm3#L1775)


<a id="family-navigation"></a>
### NMEA navigation messages

| Arguments | Meaning and use |
| --- | --- |
| `sentence`, `frame` | Input NMEA sentence and structure for the parsed fields of the selected message type. |
| `strict` | Enables strict format/checksum validation. |
| `date`, `time_`, `tm`, `ts` | Parsed date/time and destination for calendar time or a timestamp. |
| `f`, `new_scale` | minmea value/scale number and a new scale for rescaling. |
| `format`, `varargs`, `talker`, `id` | Parsing format with output arguments or sender/message-type identifiers. |

- [`geo\minmea_check`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L198) — Check sentence validity and checksum.
- [`geo\minmea_checksum`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L211) — Calculate raw sentence checksum.
- [`geo\minmea_getdatetime`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L223) — Convert GPS UTC date/time representation to a UNIX calendar time.
- [`geo\minmea_gettime`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L237) — Convert GPS UTC date/time representation to a UNIX timestamp.
- [`geo\minmea_isfield`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L251) — Check whether a character belongs to the set of characters allowed in a sentence data field.
- [`geo\minmea_parse_gbs`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L263)
- [`geo\minmea_parse_gga`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L276)
- [`geo\minmea_parse_gll`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L289)
- [`geo\minmea_parse_gsa`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L302)
- [`geo\minmea_parse_gst`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L315)
- [`geo\minmea_parse_gsv`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L328)
- [`geo\minmea_parse_rmc`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L341)
- [`geo\minmea_parse_vtg`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L354)
- [`geo\minmea_parse_zda`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L367)
- [`geo\minmea_rescale`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L380) — Rescale a fixed-point value to a different scale.
- [`geo\minmea_scan`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L393) — Scanf-like processor for NMEA sentences.
- [`geo\minmea_sentence`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L407) — Get sentence id as string.
- [`geo\minmea_sentence_id`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L419)
- [`geo\minmea_talker_id`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L432)
- [`geo\minmea_tofloat`](../../docs/core_catalog/bindings/geospatial_minmea.lm3#L457) — Convert a fixed-point value to a floating-point value.

<a id="example-capi_5c12e8e371fabc52"></a>
#### Example: `geo\minmea_tofloat`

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

[LMX example](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx#L60)


[All operator groups](../operators.en.md)
