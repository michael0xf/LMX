# Geometry and coordinates

Geometry and coordinates — the GeographicLib C, H3, minmea, rtree.c and Shapelib libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `geo`.

Choose the representation that fits the task: geographic coordinates, grid cells, indexed rectangles or file geometry. H3 accepts angles in radians; ellipsoidal geodesic operations use degrees and distances in meters.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| GeographicLib C | [Help](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L2404) | Solve direct and inverse geodesic problems on an initialized ellipsoid; distances are meters and angular inputs are degrees. |
| H3 | [Help](../../docs/core_catalog/bindings/geospatial_h3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L2979) | H3 indexes locations on a hierarchical hexagonal grid; its coordinate API uses radians. |
| minmea | [Help](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L4602) | Parse NMEA navigation messages and convert the parser fixed-point values to native floating point. |
| rtree.c | [Help](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L5005) | Index axis-aligned rectangles and query their intersections; tree ownership is separate from application item ownership. |
| Shapelib | [Help](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L5306) | Read and write shapefiles and their DBF attribute tables through explicit handles. |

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

- [`geo\radsToDegs`](../../docs/core_catalog/bindings/geo.lm2#L7379)
- [`geo\degsToRads`](../../docs/core_catalog/bindings/geo.lm2#L7283)
- [`geo\cellToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L7273)
- [`geo\geod_direct`](../../docs/core_catalog/bindings/geo.lm2#L7292) — Solve the direct geodesic problem.
- [`geo\geod_directline`](../../docs/core_catalog/bindings/geo.lm2#L7293) — Initialize a geod_geodesicline object in terms of the direct geodesic problem.
- [`geo\geod_gendirect`](../../docs/core_catalog/bindings/geo.lm2#L7294) — The general direct geodesic problem.
- [`geo\geod_gendirectline`](../../docs/core_catalog/bindings/geo.lm2#L7295) — Initialize a geod_geodesicline object in terms of the direct geodesic problem specified in terms of either distance or arc length.
- [`geo\geod_geninverse`](../../docs/core_catalog/bindings/geo.lm2#L7296) — The general inverse geodesic calculation.
- [`geo\geod_genposition`](../../docs/core_catalog/bindings/geo.lm2#L7297) — The general position function.
- [`geo\geod_gensetdistance`](../../docs/core_catalog/bindings/geo.lm2#L7298) — Specify position of point 3 in terms of either distance or arc length.
- [`geo\geod_init`](../../docs/core_catalog/bindings/geo.lm2#L7299) — Initialize a geod_geodesic object.
- [`geo\geod_inverse`](../../docs/core_catalog/bindings/geo.lm2#L7300) — Solve the inverse geodesic problem.
- [`geo\geod_inverseline`](../../docs/core_catalog/bindings/geo.lm2#L7301) — Initialize a geod_geodesicline object in terms of the inverse geodesic problem.
- [`geo\geod_lineinit`](../../docs/core_catalog/bindings/geo.lm2#L7302) — Initialize a geod_geodesicline object.
- [`geo\geod_polygon_addedge`](../../docs/core_catalog/bindings/geo.lm2#L7303) — Add an edge to the polygon or polyline.
- [`geo\geod_polygon_addpoint`](../../docs/core_catalog/bindings/geo.lm2#L7304) — Add a point to the polygon or polyline.
- [`geo\geod_polygon_clear`](../../docs/core_catalog/bindings/geo.lm2#L7305) — Clear the polygon, allowing a new polygon to be started.
- [`geo\geod_polygon_compute`](../../docs/core_catalog/bindings/geo.lm2#L7306)
- [`geo\geod_polygon_init`](../../docs/core_catalog/bindings/geo.lm2#L7307) — Initialize a geod_polygon object.
- [`geo\geod_polygon_testedge`](../../docs/core_catalog/bindings/geo.lm2#L7308)
- [`geo\geod_polygon_testpoint`](../../docs/core_catalog/bindings/geo.lm2#L7309)
- [`geo\geod_polygonarea`](../../docs/core_catalog/bindings/geo.lm2#L7310) — A simple interface for computing the area of a geodesic polygon.
- [`geo\geod_position`](../../docs/core_catalog/bindings/geo.lm2#L7311) — Compute the position along a geod_geodesicline.
- [`geo\geod_setdistance`](../../docs/core_catalog/bindings/geo.lm2#L7312) — Specify position of point 3 in terms of distance.
- [`geo\latLngToCell`](../../docs/core_catalog/bindings/geo.lm2#L7347)
- [`geo\minmea_tocoord`](../../docs/core_catalog/bindings/geo.lm2#L7373) — Convert a raw coordinate to a floating point DD.DDD... value.
- [`geo\vertexToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L7399)

<a id="example-capi_3932e2695b69a859"></a>
### Example: `geo\degsToRads`

Convert zero degrees to exactly zero radians.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: geo\h3\prepared\degsToRads(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `degrees` | `0.0` — Angle in degrees. |

The example check expects: `0.0`.

[LMX example](../../docs/core_catalog/bindings/geospatial_h3.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/geospatial_h3.help.lmx#L62)


<a id="example-capi_526003efb9fc7595"></a>
### Example: `geo\geod_geninverse`

The inverse arc and distance between identical equatorial coordinates are zero.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: geo\geodesic\prepared\geod_geninverse(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx#L89) · [LMX test](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx#L115)


<a id="purpose-intersection"></a>
## Intersections and collisions

An R-tree selects objects by intersection of their bounding rectangles. Application data remains associated with inserted items while the tree stores the spatial index.

| Arguments | Meaning and use |
| --- | --- |
| `hTree`, `hDiskTree`, `hSBN`, `tr` | Spatial search tree in memory or on disk. |
| `padfBoundsMin`, `padfBoundsMax`, `min`, `max` | Minimum/maximum query-box coordinates along each axis. |
| `pnShapeCount` | Destination for the number of matching shapes. |
| `iter`, `udata` | Callback processing matching R-tree items and user data. |

- [`geo\SHPTreeFindLikelyShapes`](../../docs/core_catalog/bindings/geo.lm2#L7257)
- [`geo\SHPSearchDiskTreeEx`](../../docs/core_catalog/bindings/geo.lm2#L7254)
- [`geo\SHPSearchDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L7253)
- [`geo\SBNSearchDiskTreeInteger`](../../docs/core_catalog/bindings/geo.lm2#L7231)
- [`geo\SBNSearchDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L7230)
- [`geo\rtree_search`](../../docs/core_catalog/bindings/geo.lm2#L7393) — rtree_search searches the rtree and iterates over each item that intersect the provided rectangle.
- [`geo\SHPCheckBoundsOverlap`](../../docs/core_catalog/bindings/geo.lm2#L7233)

<a id="purpose-shapes"></a>
## Shapes and bounds

Grid operations use cell indexes and boundaries; shapefile operations use geometry objects and open files. Geometry objects and file handles have separate release operations.

| Arguments | Meaning and use |
| --- | --- |
| `h3`, `origin`, `destination`, `edge` | H3 cell indices or a directed edge between cells. |
| `polygon`, `geoPolygon`, `gp`, `res` | Polygon with coordinates in radians and H3 resolution from 0 to 15. |
| `out`, `gb`, `originDestination`, `edges`, `size` | Destinations for boundaries, cell pairs, edges or required element count. |
| `h3Set`, `numHexes` | Cell array and element count when reconstructing the set’s boundary. |

- [`geo\cellToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L7268)
- [`geo\cellsToDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L7278)
- [`geo\cellsToLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L7279)
- [`geo\destroyLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L7285)
- [`geo\directedEdgeToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L7286)
- [`geo\directedEdgeToCells`](../../docs/core_catalog/bindings/geo.lm2#L7287)
- [`geo\getDirectedEdgeDestination`](../../docs/core_catalog/bindings/geo.lm2#L7314)
- [`geo\getDirectedEdgeOrigin`](../../docs/core_catalog/bindings/geo.lm2#L7315)
- [`geo\greatCircleDistanceKm`](../../docs/core_catalog/bindings/geo.lm2#L7326)
- [`geo\greatCircleDistanceM`](../../docs/core_catalog/bindings/geo.lm2#L7327)
- [`geo\greatCircleDistanceRads`](../../docs/core_catalog/bindings/geo.lm2#L7328)
- [`geo\isValidDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L7344)
- [`geo\maxPolygonToCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L7352)
- [`geo\maxPolygonToCellsSizeExperimental`](../../docs/core_catalog/bindings/geo.lm2#L7353)
- [`geo\originToDirectedEdges`](../../docs/core_catalog/bindings/geo.lm2#L7375)
- [`geo\polygonToCells`](../../docs/core_catalog/bindings/geo.lm2#L7377)
- [`geo\polygonToCellsExperimental`](../../docs/core_catalog/bindings/geo.lm2#L7378)
- [`geo\reverseDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L7381)
- [`geo\rtree_rect`](../../docs/core_catalog/bindings/geo.lm2#L7391) — rtree_rect returns the MBR.

<a id="purpose-mesh"></a>
## Grid-cell vertices

| Arguments | Meaning and use |
| --- | --- |
| `origin`, `vertexNum` | H3 cell index and its local vertex number. |
| `vertex`, `edge`, `v1`, `v2` | Vertex/edge index or vertex numbers when converting representations. |
| `out`, `vertexes` | Destination for one vertex index or a cell’s vertex array. |

- [`geo\cellToVertex`](../../docs/core_catalog/bindings/geo.lm2#L7276)
- [`geo\cellToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L7277)
- [`geo\edgeToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L7291)
- [`geo\isValidVertex`](../../docs/core_catalog/bindings/geo.lm2#L7346)

<a id="purpose-measures"></a>
## Distances, areas and orientation

Area, length and distance use the units of the selected representation. Ellipsoid parameters define the Earth's shape for geodesic calculations.

| Arguments | Meaning and use |
| --- | --- |
| `h`, `h3`, `edge`, `origin` | H3 cell, edge or origin cell whose metric is computed. |
| `res` | H3 resolution 0–15 for average area/length. |
| `k` | Neighborhood radius in grid steps rather than physical units. |
| `out`, `length`, `distance`, `distances` | Result destinations; Km/M/Rads suffixes specify units, areas use their squares, and grid distance counts steps. |

- [`geo\getHexagonEdgeLengthAvgM`](../../docs/core_catalog/bindings/geo.lm2#L7319)
- [`geo\getHexagonEdgeLengthAvgKm`](../../docs/core_catalog/bindings/geo.lm2#L7318)
- [`geo\edgeLengthRads`](../../docs/core_catalog/bindings/geo.lm2#L7290)
- [`geo\edgeLengthM`](../../docs/core_catalog/bindings/geo.lm2#L7289)
- [`geo\edgeLengthKm`](../../docs/core_catalog/bindings/geo.lm2#L7288)
- [`geo\cellAreaKm2`](../../docs/core_catalog/bindings/geo.lm2#L7265)
- [`geo\cellAreaM2`](../../docs/core_catalog/bindings/geo.lm2#L7266)
- [`geo\cellAreaRads2`](../../docs/core_catalog/bindings/geo.lm2#L7267)
- [`geo\getHexagonAreaAvgKm2`](../../docs/core_catalog/bindings/geo.lm2#L7316)
- [`geo\getHexagonAreaAvgM2`](../../docs/core_catalog/bindings/geo.lm2#L7317)
- [`geo\gridDiskDistances`](../../docs/core_catalog/bindings/geo.lm2#L7330)
- [`geo\gridDiskDistancesSafe`](../../docs/core_catalog/bindings/geo.lm2#L7331)
- [`geo\gridDiskDistancesUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L7332)
- [`geo\gridDistance`](../../docs/core_catalog/bindings/geo.lm2#L7335)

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

- [`geo\rtree_clone`](../../docs/core_catalog/bindings/geo.lm2#L7382) — Clone the R-tree using copy-on-write for modified nodes.
- [`geo\rtree_count`](../../docs/core_catalog/bindings/geo.lm2#L7383) — rtree_count returns the number of items in the rtree.
- [`geo\rtree_delete`](../../docs/core_catalog/bindings/geo.lm2#L7384) — rtree_delete deletes an item from the rtree.
- [`geo\rtree_delete_with_comparator`](../../docs/core_catalog/bindings/geo.lm2#L7385) — rtree_delete_with_comparator deletes an item from the rtree.
- [`geo\rtree_free`](../../docs/core_catalog/bindings/geo.lm2#L7386) — rtree_free frees an rtree
- [`geo\rtree_insert`](../../docs/core_catalog/bindings/geo.lm2#L7387) — rtree_insert inserts an item into the rtree.
- [`geo\rtree_new`](../../docs/core_catalog/bindings/geo.lm2#L7388) — rtree_new returns a new rtree
- [`geo\rtree_new_with_allocator`](../../docs/core_catalog/bindings/geo.lm2#L7389)
- [`geo\rtree_opt_relaxed_atomics`](../../docs/core_catalog/bindings/geo.lm2#L7390)
- [`geo\rtree_scan`](../../docs/core_catalog/bindings/geo.lm2#L7392) — rtree_scan iterates over every item in the rtree.
- [`geo\rtree_set_item_callbacks`](../../docs/core_catalog/bindings/geo.lm2#L7394) — rtree_set_item_callbacks sets the item clone and free callbacks that will be called internally by the rtree when items are inserted and removed.
- [`geo\rtree_set_udata`](../../docs/core_catalog/bindings/geo.lm2#L7395) — rtree_set_udata sets the user-defined data.

<a id="example-capi_d9aef1298360f406"></a>
#### Example: `geo\rtree_count`

Count two successfully inserted disjoint rectangles.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: geo\rtree\prepared\rtree_count(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `tr` | Live default-dimensional rtree after successful insertion of two distinct rectangles, [0,0]-[1,1] and [2,2]-[3,3], with two live item handles. |

Conditions of this example:

- Require the retained two-dimensional DIMS configuration (RTREE_DIMS=2 when overridden) for the stated coordinate fixture; adapt all coordinates if a different dimension is selected.
- Check both insertion results; destroy the tree and release separately owned item resources after the call.

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx#L63)


<a id="family-attributes"></a>
### Attribute tables

| Arguments | Meaning and use |
| --- | --- |
| `hDBF`, `psDBF` | Open DBF attribute table. |
| `iShape`, `hEntity`, `iField` | Zero-based record and field indices. |
| `pszFieldName`, `eType`, `chType`, `nWidth`, `nDecimals` | Field name/type, storage width and decimal places. |
| `pValue`, `bIsDeleted`, `panMap` | Field value, deleted-record flag and field permutation. |
| `pszDBFFile`, `pszFilename`, `pszAccess`, `pszCodePage`, `psHooks` | File, access mode, code page and file-I/O callbacks. |

- [`geo\DBFWriteAttributeDirectly`](../../docs/core_catalog/bindings/geo.lm2#L7218)
- [`geo\DBFCloneEmpty`](../../docs/core_catalog/bindings/geo.lm2#L7191)
- [`geo\DBFAddField`](../../docs/core_catalog/bindings/geo.lm2#L7188)
- [`geo\DBFAddNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L7189)
- [`geo\DBFAlterFieldDefn`](../../docs/core_catalog/bindings/geo.lm2#L7190)
- [`geo\DBFClose`](../../docs/core_catalog/bindings/geo.lm2#L7192)
- [`geo\DBFCreate`](../../docs/core_catalog/bindings/geo.lm2#L7193)
- [`geo\DBFCreateEx`](../../docs/core_catalog/bindings/geo.lm2#L7194)
- [`geo\DBFCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L7195)
- [`geo\DBFDeleteField`](../../docs/core_catalog/bindings/geo.lm2#L7196)
- [`geo\DBFGetCodePage`](../../docs/core_catalog/bindings/geo.lm2#L7197)
- [`geo\DBFGetFieldCount`](../../docs/core_catalog/bindings/geo.lm2#L7198)
- [`geo\DBFGetFieldIndex`](../../docs/core_catalog/bindings/geo.lm2#L7199)
- [`geo\DBFGetFieldInfo`](../../docs/core_catalog/bindings/geo.lm2#L7200)
- [`geo\DBFGetNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L7201)
- [`geo\DBFGetRecordCount`](../../docs/core_catalog/bindings/geo.lm2#L7202)
- [`geo\DBFIsAttributeNULL`](../../docs/core_catalog/bindings/geo.lm2#L7203)
- [`geo\DBFIsRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L7204)
- [`geo\DBFMarkRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L7205)
- [`geo\DBFOpen`](../../docs/core_catalog/bindings/geo.lm2#L7206)
- [`geo\DBFOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L7207)
- [`geo\DBFReadDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7208)
- [`geo\DBFReadDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7209)
- [`geo\DBFReadIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7210)
- [`geo\DBFReadLogicalAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7211)
- [`geo\DBFReadStringAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7212)
- [`geo\DBFReadTuple`](../../docs/core_catalog/bindings/geo.lm2#L7213)
- [`geo\DBFReorderFields`](../../docs/core_catalog/bindings/geo.lm2#L7214)
- [`geo\DBFSetLastModifiedDate`](../../docs/core_catalog/bindings/geo.lm2#L7215)
- [`geo\DBFSetWriteEndOfFileChar`](../../docs/core_catalog/bindings/geo.lm2#L7216)
- [`geo\DBFUpdateHeader`](../../docs/core_catalog/bindings/geo.lm2#L7217)
- [`geo\DBFWriteDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7219)
- [`geo\DBFWriteDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7220)
- [`geo\DBFWriteIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7221)
- [`geo\DBFWriteLogicalAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7222)
- [`geo\DBFWriteNULLAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7223)
- [`geo\DBFWriteStringAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7224)
- [`geo\DBFWriteTuple`](../../docs/core_catalog/bindings/geo.lm2#L7225)

<a id="example-capi_cf7b23ed3f7790a9"></a>
#### Example: `geo\DBFGetFieldCount`

Inspect a DBF fixture whose schema has exactly two fields.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: geo\shapelib\prepared\DBFGetFieldCount(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `psDBF` | Live DBFHandle opened read-only on an isolated fixture with fields NAME (character) and VALUE (numeric), and no other fields. |

Conditions of this example:

- Keep the DBF handle open through the call and close it afterwards; this test does not alter the file.

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx#L62)


<a id="family-geometry-files"></a>
### Geometry files and spatial trees

| Arguments | Meaning and use |
| --- | --- |
| `hSHP`, `psObject`, `hTree`, `hSBN`, `hDiskTree` | Open SHP, shape object and spatial index. |
| `nVertices`, `padfX`, `padfY`, `padfZ` | Vertex count and equally sized coordinate arrays. |
| `nParts`, `panPartStart`, `panPartType` | Shape-part count, part start indices and part types. |
| `nShapeType`, `nSHPType`, `iShape`, `nShapeId`, `panShapeId` | Shape type and IDs of objects to read/write. |
| `pszShapeFile`, `pszFilename`, `pszSBNFilename`, `pszAccess`, `psHooks` | Path, access mode and file-I/O callbacks. |

- [`geo\SASetupDefaultHooks`](../../docs/core_catalog/bindings/geo.lm2#L7226)
- [`geo\SASetupUtf8Hooks`](../../docs/core_catalog/bindings/geo.lm2#L7227)
- [`geo\SBNCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L7228)
- [`geo\SBNOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L7229)
- [`geo\SBNSearchFreeIds`](../../docs/core_catalog/bindings/geo.lm2#L7232)
- [`geo\SHPClose`](../../docs/core_catalog/bindings/geo.lm2#L7234)
- [`geo\SHPCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L7235)
- [`geo\SHPComputeExtents`](../../docs/core_catalog/bindings/geo.lm2#L7236)
- [`geo\SHPCreate`](../../docs/core_catalog/bindings/geo.lm2#L7237)
- [`geo\SHPCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L7238)
- [`geo\SHPCreateObject`](../../docs/core_catalog/bindings/geo.lm2#L7239)
- [`geo\SHPCreateSimpleObject`](../../docs/core_catalog/bindings/geo.lm2#L7240)
- [`geo\SHPCreateTree`](../../docs/core_catalog/bindings/geo.lm2#L7241)
- [`geo\SHPDestroyObject`](../../docs/core_catalog/bindings/geo.lm2#L7242)
- [`geo\SHPDestroyTree`](../../docs/core_catalog/bindings/geo.lm2#L7243)
- [`geo\SHPGetInfo`](../../docs/core_catalog/bindings/geo.lm2#L7244)
- [`geo\SHPOpen`](../../docs/core_catalog/bindings/geo.lm2#L7245)
- [`geo\SHPOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L7246)
- [`geo\SHPOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L7247)
- [`geo\SHPOpenLLEx`](../../docs/core_catalog/bindings/geo.lm2#L7248)
- [`geo\SHPPartTypeName`](../../docs/core_catalog/bindings/geo.lm2#L7249)
- [`geo\SHPReadObject`](../../docs/core_catalog/bindings/geo.lm2#L7250)
- [`geo\SHPRestoreSHX`](../../docs/core_catalog/bindings/geo.lm2#L7251)
- [`geo\SHPRewindObject`](../../docs/core_catalog/bindings/geo.lm2#L7252)
- [`geo\SHPSetFastModeReadObject`](../../docs/core_catalog/bindings/geo.lm2#L7255)
- [`geo\SHPTreeAddShapeId`](../../docs/core_catalog/bindings/geo.lm2#L7256)
- [`geo\SHPTreeTrimExtraNodes`](../../docs/core_catalog/bindings/geo.lm2#L7258)
- [`geo\SHPTypeName`](../../docs/core_catalog/bindings/geo.lm2#L7259)
- [`geo\SHPWriteHeader`](../../docs/core_catalog/bindings/geo.lm2#L7260)
- [`geo\SHPWriteObject`](../../docs/core_catalog/bindings/geo.lm2#L7261)
- [`geo\SHPWriteTree`](../../docs/core_catalog/bindings/geo.lm2#L7262)
- [`geo\SHPWriteTreeLL`](../../docs/core_catalog/bindings/geo.lm2#L7263)


<a id="family-grid"></a>
### Geographic grid cells

| Arguments | Meaning and use |
| --- | --- |
| `h`, `h3`, `origin`, `start`, `end`, `destination`, `parent`, `child` | H3 cell indices for neighbors, paths and hierarchy. |
| `res`, `parentRes`, `childRes` | H3 resolution 0–15: lower for a parent, higher for a child. |
| `k` | Search radius in grid steps. |
| `h3Set`, `numHexes`, `compactedSet`, `numCompacted`, `children`, `out` | Input/output cell sets and counts; query the required result-array size with the corresponding size operation first. |
| `str`, `childPos` | Text H3 index or a child’s ordinal position in the hierarchy. |

- [`geo\areNeighborCells`](../../docs/core_catalog/bindings/geo.lm2#L7264)
- [`geo\cellToCenterChild`](../../docs/core_catalog/bindings/geo.lm2#L7269)
- [`geo\cellToChildPos`](../../docs/core_catalog/bindings/geo.lm2#L7270)
- [`geo\cellToChildren`](../../docs/core_catalog/bindings/geo.lm2#L7271)
- [`geo\cellToChildrenSize`](../../docs/core_catalog/bindings/geo.lm2#L7272)
- [`geo\cellToLocalIj`](../../docs/core_catalog/bindings/geo.lm2#L7274)
- [`geo\cellToParent`](../../docs/core_catalog/bindings/geo.lm2#L7275)
- [`geo\childPosToCell`](../../docs/core_catalog/bindings/geo.lm2#L7280)
- [`geo\compactCells`](../../docs/core_catalog/bindings/geo.lm2#L7281)
- [`geo\constructCell`](../../docs/core_catalog/bindings/geo.lm2#L7282)
- [`geo\describeH3Error`](../../docs/core_catalog/bindings/geo.lm2#L7284)
- [`geo\getBaseCellNumber`](../../docs/core_catalog/bindings/geo.lm2#L7313)
- [`geo\getIcosahedronFaces`](../../docs/core_catalog/bindings/geo.lm2#L7320)
- [`geo\getIndexDigit`](../../docs/core_catalog/bindings/geo.lm2#L7321)
- [`geo\getNumCells`](../../docs/core_catalog/bindings/geo.lm2#L7322)
- [`geo\getPentagons`](../../docs/core_catalog/bindings/geo.lm2#L7323)
- [`geo\getRes0Cells`](../../docs/core_catalog/bindings/geo.lm2#L7324)
- [`geo\getResolution`](../../docs/core_catalog/bindings/geo.lm2#L7325)
- [`geo\gridDisk`](../../docs/core_catalog/bindings/geo.lm2#L7329)
- [`geo\gridDiskUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L7333)
- [`geo\gridDisksUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L7334)
- [`geo\gridPathCells`](../../docs/core_catalog/bindings/geo.lm2#L7336)
- [`geo\gridPathCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L7337)
- [`geo\gridRing`](../../docs/core_catalog/bindings/geo.lm2#L7338)
- [`geo\gridRingUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L7339)
- [`geo\h3ToString`](../../docs/core_catalog/bindings/geo.lm2#L7340)
- [`geo\isPentagon`](../../docs/core_catalog/bindings/geo.lm2#L7341)
- [`geo\isResClassIII`](../../docs/core_catalog/bindings/geo.lm2#L7342)
- [`geo\isValidCell`](../../docs/core_catalog/bindings/geo.lm2#L7343)
- [`geo\isValidIndex`](../../docs/core_catalog/bindings/geo.lm2#L7345)
- [`geo\localIjToCell`](../../docs/core_catalog/bindings/geo.lm2#L7348)
- [`geo\maxFaceCount`](../../docs/core_catalog/bindings/geo.lm2#L7349)
- [`geo\maxGridDiskSize`](../../docs/core_catalog/bindings/geo.lm2#L7350)
- [`geo\maxGridRingSize`](../../docs/core_catalog/bindings/geo.lm2#L7351)
- [`geo\pentagonCount`](../../docs/core_catalog/bindings/geo.lm2#L7376)
- [`geo\res0CellCount`](../../docs/core_catalog/bindings/geo.lm2#L7380)
- [`geo\stringToH3`](../../docs/core_catalog/bindings/geo.lm2#L7396)
- [`geo\uncompactCells`](../../docs/core_catalog/bindings/geo.lm2#L7397)
- [`geo\uncompactCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L7398)


<a id="family-navigation"></a>
### NMEA navigation messages

| Arguments | Meaning and use |
| --- | --- |
| `sentence`, `frame` | Input NMEA sentence and structure for the parsed fields of the selected message type. |
| `strict` | Enables strict format/checksum validation. |
| `date`, `time_`, `tm`, `ts` | Parsed date/time and destination for calendar time or a timestamp. |
| `f`, `new_scale` | minmea value/scale number and a new scale for rescaling. |
| `format`, `varargs`, `talker`, `id` | Parsing format with output arguments or sender/message-type identifiers. |

- [`geo\minmea_check`](../../docs/core_catalog/bindings/geo.lm2#L7354) — Check sentence validity and checksum.
- [`geo\minmea_checksum`](../../docs/core_catalog/bindings/geo.lm2#L7355) — Calculate raw sentence checksum.
- [`geo\minmea_getdatetime`](../../docs/core_catalog/bindings/geo.lm2#L7356) — Convert GPS UTC date/time representation to a UNIX calendar time.
- [`geo\minmea_gettime`](../../docs/core_catalog/bindings/geo.lm2#L7357) — Convert GPS UTC date/time representation to a UNIX timestamp.
- [`geo\minmea_isfield`](../../docs/core_catalog/bindings/geo.lm2#L7358) — Check whether a character belongs to the set of characters allowed in a sentence data field.
- [`geo\minmea_parse_gbs`](../../docs/core_catalog/bindings/geo.lm2#L7359)
- [`geo\minmea_parse_gga`](../../docs/core_catalog/bindings/geo.lm2#L7360)
- [`geo\minmea_parse_gll`](../../docs/core_catalog/bindings/geo.lm2#L7361)
- [`geo\minmea_parse_gsa`](../../docs/core_catalog/bindings/geo.lm2#L7362)
- [`geo\minmea_parse_gst`](../../docs/core_catalog/bindings/geo.lm2#L7363)
- [`geo\minmea_parse_gsv`](../../docs/core_catalog/bindings/geo.lm2#L7364)
- [`geo\minmea_parse_rmc`](../../docs/core_catalog/bindings/geo.lm2#L7365)
- [`geo\minmea_parse_vtg`](../../docs/core_catalog/bindings/geo.lm2#L7366)
- [`geo\minmea_parse_zda`](../../docs/core_catalog/bindings/geo.lm2#L7367)
- [`geo\minmea_rescale`](../../docs/core_catalog/bindings/geo.lm2#L7368) — Rescale a fixed-point value to a different scale.
- [`geo\minmea_scan`](../../docs/core_catalog/bindings/geo.lm2#L7369) — Scanf-like processor for NMEA sentences.
- [`geo\minmea_sentence`](../../docs/core_catalog/bindings/geo.lm2#L7370) — Get sentence id as string.
- [`geo\minmea_sentence_id`](../../docs/core_catalog/bindings/geo.lm2#L7371)
- [`geo\minmea_talker_id`](../../docs/core_catalog/bindings/geo.lm2#L7372)
- [`geo\minmea_tofloat`](../../docs/core_catalog/bindings/geo.lm2#L7374) — Convert a fixed-point value to a floating-point value.

<a id="example-capi_5c12e8e371fabc52"></a>
#### Example: `geo\minmea_tofloat`

Convert value 25 with scale 10 to 2.5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: geo\minmea\prepared\minmea_tofloat(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `f` | Live minmea_float with value=25 and scale=10. |

The example check expects: `2.5`.

[LMX example](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx#L61)


[All operator groups](../operators.en.md)
