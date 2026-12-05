# Geometry and coordinates

Geometry and coordinates — the GeographicLib C, H3, minmea, rtree.c and Shapelib libraries.

[All operator groups](../operators.en.md)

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

- `geo\radsToDegs`
- `geo\degsToRads`
- `geo\cellToLatLng`
- `geo\geod_direct` — Solve the direct geodesic problem.
- `geo\geod_directline` — Initialize a geod_geodesicline object in terms of the direct geodesic problem.
- `geo\geod_gendirect` — The general direct geodesic problem.
- `geo\geod_gendirectline` — Initialize a geod_geodesicline object in terms of the direct geodesic problem specified in terms of either distance or arc length.
- `geo\geod_geninverse` — The general inverse geodesic calculation.
- `geo\geod_genposition` — The general position function.
- `geo\geod_gensetdistance` — Specify position of point 3 in terms of either distance or arc length.
- `geo\geod_init` — Initialize a geod_geodesic object.
- `geo\geod_inverse` — Solve the inverse geodesic problem.
- `geo\geod_inverseline` — Initialize a geod_geodesicline object in terms of the inverse geodesic problem.
- `geo\geod_lineinit` — Initialize a geod_geodesicline object.
- `geo\geod_polygon_addedge` — Add an edge to the polygon or polyline.
- `geo\geod_polygon_addpoint` — Add a point to the polygon or polyline.
- `geo\geod_polygon_clear` — Clear the polygon, allowing a new polygon to be started.
- `geo\geod_polygon_compute`
- `geo\geod_polygon_init` — Initialize a geod_polygon object.
- `geo\geod_polygon_testedge`
- `geo\geod_polygon_testpoint`
- `geo\geod_polygonarea` — A simple interface for computing the area of a geodesic polygon.
- `geo\geod_position` — Compute the position along a geod_geodesicline.
- `geo\geod_setdistance` — Specify position of point 3 in terms of distance.
- `geo\latLngToCell`
- `geo\minmea_tocoord` — Convert a raw coordinate to a floating point DD.DDD... value.
- `geo\vertexToLatLng`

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

- `geo\SHPTreeFindLikelyShapes`
- `geo\SHPSearchDiskTreeEx`
- `geo\SHPSearchDiskTree`
- `geo\SBNSearchDiskTreeInteger`
- `geo\SBNSearchDiskTree`
- `geo\rtree_search` — rtree_search searches the rtree and iterates over each item that intersect the provided rectangle.
- `geo\SHPCheckBoundsOverlap`

<a id="purpose-shapes"></a>
## Shapes and bounds

Grid operations use cell indexes and boundaries; shapefile operations use geometry objects and open files. Geometry objects and file handles have separate release operations.

- `geo\cellToBoundary`
- `geo\cellsToDirectedEdge`
- `geo\cellsToLinkedMultiPolygon`
- `geo\destroyLinkedMultiPolygon`
- `geo\directedEdgeToBoundary`
- `geo\directedEdgeToCells`
- `geo\getDirectedEdgeDestination`
- `geo\getDirectedEdgeOrigin`
- `geo\greatCircleDistanceKm`
- `geo\greatCircleDistanceM`
- `geo\greatCircleDistanceRads`
- `geo\isValidDirectedEdge`
- `geo\maxPolygonToCellsSize`
- `geo\maxPolygonToCellsSizeExperimental`
- `geo\originToDirectedEdges`
- `geo\polygonToCells`
- `geo\polygonToCellsExperimental`
- `geo\reverseDirectedEdge`
- `geo\rtree_rect` — rtree_rect returns the MBR.

<a id="purpose-mesh"></a>
## Grid-cell vertices

- `geo\cellToVertex`
- `geo\cellToVertexes`
- `geo\edgeToVertexes`
- `geo\isValidVertex`

<a id="purpose-measures"></a>
## Distances, areas and orientation

Area, length and distance use the units of the selected representation. Ellipsoid parameters define the Earth's shape for geodesic calculations.

- `geo\getHexagonEdgeLengthAvgM`
- `geo\getHexagonEdgeLengthAvgKm`
- `geo\edgeLengthRads`
- `geo\edgeLengthM`
- `geo\edgeLengthKm`
- `geo\cellAreaKm2`
- `geo\cellAreaM2`
- `geo\cellAreaRads2`
- `geo\getHexagonAreaAvgKm2`
- `geo\getHexagonAreaAvgM2`
- `geo\gridDiskDistances`
- `geo\gridDiskDistancesSafe`
- `geo\gridDiskDistancesUnsafe`
- `geo\gridDistance`

<a id="purpose-support"></a>
## Files, spatial indexing and grid data


<a id="family-index"></a>
### Spatial index

- `geo\rtree_clone` — Clone the R-tree using copy-on-write for modified nodes.
- `geo\rtree_count` — rtree_count returns the number of items in the rtree.
- `geo\rtree_delete` — rtree_delete deletes an item from the rtree.
- `geo\rtree_delete_with_comparator` — rtree_delete_with_comparator deletes an item from the rtree.
- `geo\rtree_free` — rtree_free frees an rtree
- `geo\rtree_insert` — rtree_insert inserts an item into the rtree.
- `geo\rtree_new` — rtree_new returns a new rtree
- `geo\rtree_new_with_allocator`
- `geo\rtree_opt_relaxed_atomics`
- `geo\rtree_scan` — rtree_scan iterates over every item in the rtree.
- `geo\rtree_set_item_callbacks` — rtree_set_item_callbacks sets the item clone and free callbacks that will be called internally by the rtree when items are inserted and removed.
- `geo\rtree_set_udata` — rtree_set_udata sets the user-defined data.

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

- `geo\DBFWriteAttributeDirectly`
- `geo\DBFCloneEmpty`
- `geo\DBFAddField`
- `geo\DBFAddNativeFieldType`
- `geo\DBFAlterFieldDefn`
- `geo\DBFClose`
- `geo\DBFCreate`
- `geo\DBFCreateEx`
- `geo\DBFCreateLL`
- `geo\DBFDeleteField`
- `geo\DBFGetCodePage`
- `geo\DBFGetFieldCount`
- `geo\DBFGetFieldIndex`
- `geo\DBFGetFieldInfo`
- `geo\DBFGetNativeFieldType`
- `geo\DBFGetRecordCount`
- `geo\DBFIsAttributeNULL`
- `geo\DBFIsRecordDeleted`
- `geo\DBFMarkRecordDeleted`
- `geo\DBFOpen`
- `geo\DBFOpenLL`
- `geo\DBFReadDateAttribute`
- `geo\DBFReadDoubleAttribute`
- `geo\DBFReadIntegerAttribute`
- `geo\DBFReadLogicalAttribute`
- `geo\DBFReadStringAttribute`
- `geo\DBFReadTuple`
- `geo\DBFReorderFields`
- `geo\DBFSetLastModifiedDate`
- `geo\DBFSetWriteEndOfFileChar`
- `geo\DBFUpdateHeader`
- `geo\DBFWriteDateAttribute`
- `geo\DBFWriteDoubleAttribute`
- `geo\DBFWriteIntegerAttribute`
- `geo\DBFWriteLogicalAttribute`
- `geo\DBFWriteNULLAttribute`
- `geo\DBFWriteStringAttribute`
- `geo\DBFWriteTuple`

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

- `geo\SASetupDefaultHooks`
- `geo\SASetupUtf8Hooks`
- `geo\SBNCloseDiskTree`
- `geo\SBNOpenDiskTree`
- `geo\SBNSearchFreeIds`
- `geo\SHPClose`
- `geo\SHPCloseDiskTree`
- `geo\SHPComputeExtents`
- `geo\SHPCreate`
- `geo\SHPCreateLL`
- `geo\SHPCreateObject`
- `geo\SHPCreateSimpleObject`
- `geo\SHPCreateTree`
- `geo\SHPDestroyObject`
- `geo\SHPDestroyTree`
- `geo\SHPGetInfo`
- `geo\SHPOpen`
- `geo\SHPOpenDiskTree`
- `geo\SHPOpenLL`
- `geo\SHPOpenLLEx`
- `geo\SHPPartTypeName`
- `geo\SHPReadObject`
- `geo\SHPRestoreSHX`
- `geo\SHPRewindObject`
- `geo\SHPSetFastModeReadObject`
- `geo\SHPTreeAddShapeId`
- `geo\SHPTreeTrimExtraNodes`
- `geo\SHPTypeName`
- `geo\SHPWriteHeader`
- `geo\SHPWriteObject`
- `geo\SHPWriteTree`
- `geo\SHPWriteTreeLL`


<a id="family-grid"></a>
### Geographic grid cells

- `geo\areNeighborCells`
- `geo\cellToCenterChild`
- `geo\cellToChildPos`
- `geo\cellToChildren`
- `geo\cellToChildrenSize`
- `geo\cellToLocalIj`
- `geo\cellToParent`
- `geo\childPosToCell`
- `geo\compactCells`
- `geo\constructCell`
- `geo\describeH3Error`
- `geo\getBaseCellNumber`
- `geo\getIcosahedronFaces`
- `geo\getIndexDigit`
- `geo\getNumCells`
- `geo\getPentagons`
- `geo\getRes0Cells`
- `geo\getResolution`
- `geo\gridDisk`
- `geo\gridDiskUnsafe`
- `geo\gridDisksUnsafe`
- `geo\gridPathCells`
- `geo\gridPathCellsSize`
- `geo\gridRing`
- `geo\gridRingUnsafe`
- `geo\h3ToString`
- `geo\isPentagon`
- `geo\isResClassIII`
- `geo\isValidCell`
- `geo\isValidIndex`
- `geo\localIjToCell`
- `geo\maxFaceCount`
- `geo\maxGridDiskSize`
- `geo\maxGridRingSize`
- `geo\pentagonCount`
- `geo\res0CellCount`
- `geo\stringToH3`
- `geo\uncompactCells`
- `geo\uncompactCellsSize`


<a id="family-navigation"></a>
### NMEA navigation messages

- `geo\minmea_check` — Check sentence validity and checksum.
- `geo\minmea_checksum` — Calculate raw sentence checksum.
- `geo\minmea_getdatetime` — Convert GPS UTC date/time representation to a UNIX calendar time.
- `geo\minmea_gettime` — Convert GPS UTC date/time representation to a UNIX timestamp.
- `geo\minmea_isfield` — Check whether a character belongs to the set of characters allowed in a sentence data field.
- `geo\minmea_parse_gbs`
- `geo\minmea_parse_gga`
- `geo\minmea_parse_gll`
- `geo\minmea_parse_gsa`
- `geo\minmea_parse_gst`
- `geo\minmea_parse_gsv`
- `geo\minmea_parse_rmc`
- `geo\minmea_parse_vtg`
- `geo\minmea_parse_zda`
- `geo\minmea_rescale` — Rescale a fixed-point value to a different scale.
- `geo\minmea_scan` — Scanf-like processor for NMEA sentences.
- `geo\minmea_sentence` — Get sentence id as string.
- `geo\minmea_sentence_id`
- `geo\minmea_talker_id`
- `geo\minmea_tofloat` — Convert a fixed-point value to a floating-point value.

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
